#!/usr/bin/env python3
"""Automatic, per-turn prompt capture for Codex, Claude Code and OpenCode.

Run only from a trusted project-level prompt hook/plugin. Stdlib only.
Records submitted text (not model thoughts or embedded binary attachments).
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
import re
import secrets
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import harness
import learning
import design_rules
import handoff

ROOT = Path(__file__).resolve().parents[1]
ENTRY_DIR = ROOT / 'ai_log' / 'entries'

# Deliberately conservative, not a substitute for human review.
SECRET_RE = re.compile(
    r'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|'
    r'\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16})\b|'
    r'\b(?:api[_-]?key|access[_-]?token|secret[_-]?token|password)\s*[:=]\s*["\']?[^\s"\']{12,}',
    re.IGNORECASE,
)


def safe_field(value: object, limit: int = 180) -> str:
    return ' '.join(str(value if value is not None else '').split())[:limit].replace('|', '/')


def shell_git(*args: str, timeout: float = 12.0) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(['git', '-C', str(ROOT), *args], text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(['git', *args], 124, '', 'Git command timed out')


def response(client: str, message: str, *, block: bool = False, warning: bool = False) -> int:
    if block:
        print(json.dumps({'decision': 'block', 'reason': message}, ensure_ascii=False))
        return 0
    payload = {
        'hookSpecificOutput': {
            'hookEventName': 'UserPromptSubmit',
            'additionalContext': 'UFROSafe AI Usage Log: ' + message,
        }
    }
    if warning:
        payload['systemMessage'] = 'UFROSafe prompt log: ' + message
    print(json.dumps(payload, ensure_ascii=False))
    return 0


@contextlib.contextmanager
def git_lock(timeout: float = 10.0):
    """Serialize commits from two local agent sessions in the same Git worktree."""
    path_out = shell_git('rev-parse', '--git-path', 'ux-harness-prompt-lock')
    if path_out.returncode:
        raise RuntimeError('Git repository not initialized')
    path = Path(path_out.stdout.strip())
    if not path.is_absolute():
        path = ROOT / path
    deadline = time.monotonic() + timeout
    while True:
        try:
            path.mkdir()
            break
        except FileExistsError:
            try:
                if (time.time() - path.stat().st_mtime) > 90:
                    path.rmdir()
                    continue
            except (FileNotFoundError, OSError):
                pass
            if time.monotonic() >= deadline:
                raise RuntimeError('Git prompt-log lock is busy; retry your prompt')
            time.sleep(0.15)
    try:
        yield
    finally:
        try:
            path.rmdir()
        except OSError:
            pass


def capture(payload: dict, client: str) -> int:
    if not isinstance(payload, dict):
        return response(client, 'Invalid hook input; prompt not recorded.', block=True)
    prompt = payload.get('prompt')
    if not isinstance(prompt, str) or not prompt.strip():
        return response(client, 'Missing textual prompt in UserPromptSubmit; not recorded.', block=True)
    if SECRET_RE.search(prompt):
        return response(client, 'Possible credential/private key detected. Remove it and resend; prompt was NOT written to Git.', block=True)
    if not (ROOT / 'current' / 'milestone.json').is_file():
        return response(client, 'Cannot locate UFROSafe milestone configuration.', block=True)
    try:
        stage = harness.milestone()
    except Exception:
        return response(client, 'Cannot read active milestone.', block=True)
    if stage not in ('hito1', 'hito2') or (stage == 'hito2' and not harness.CHECKPOINT1.exists()):
        return response(client, 'Invalid milestone state; Hito 2 requires the Hito 1 checkpoint.', block=True)

    try:
        rules = learning.active_for_milestone(stage)
        rules_sha = hashlib.sha256(learning.APPROVED.read_bytes()).hexdigest()[:16]
    except (OSError, ValueError, KeyError) as exc:
        return response(client, 'Could not load project learning instructions: ' + safe_field(exc), block=True)
    try:
        design_content, design_sha = design_rules.load_for_hook()
    except (OSError, ValueError) as exc:
        return response(client, 'Cannot load mandatory design constraints: ' + safe_field(exc), block=True)
    # Inject current team rules on EVERY submitted turn; do not rely on stale memory.
    design_context = (f'\n\nMANDATORY UFROSafe DESIGN CONSTRAINTS [revision {design_sha}; design/DESIGN_CONSTRAINTS.md]:\n'
                      + design_content +
                      '\nReview actual Figma screens with design/SCREEN_ACCEPTANCE_CRITERIA.md; CLI cannot verify visuals.')
    # Provide fresh task continuity from merged append-only handoff events. This is
    # informational context, not permission to assert Figma edits without evidence.
    try:
        design_context += '\n\n' + handoff.brief_for_hook(stage)
    except (OSError, ValueError, KeyError) as exc:
        return response(client, 'Could not load shared handoff context: ' + safe_field(exc), block=True)

    session_id = safe_field(payload.get('session_id') or 'not-provided')
    turn_id = safe_field(payload.get('turn_id') or payload.get('message_id') or '')
    event = safe_field(payload.get('hook_event_name') or 'UserPromptSubmit')
    if event != 'UserPromptSubmit':
        return response(client, 'Not a UserPromptSubmit event; no log created.', block=True)

    # The raw hook event may be internal to Claude Code, e.g. scheduled turns;
    # do not falsely claim every event was typed by a human.
    user = safe_field(os.environ.get('UX_HARNESS_AUTHOR') or shell_git('config', '--get', 'user.name').stdout.strip() or 'Unconfigured member')
    branch = safe_field(shell_git('branch', '--show-current').stdout.strip() or 'detached')
    if branch == 'detached':
        return response(client, 'Choose a named Git branch before sending prompts.', block=True)
    if not user or user == 'Unconfigured member':
        return response(client, 'Set git config user.name or UX_HARNESS_AUTHOR before sending prompts.', block=True)

    # A new *automatic* record is intentionally unclassified. Hito 1 only
    # authorizes assistance with HD interface iterations, not human research.
    args = SimpleNamespace(author=user, tool=client, artifact='UNCLASSIFIED — human review required',
                           purpose='pending-classification', figma_url='')
    auto_push = os.getenv('UX_HARNESS_AUTO_PUSH', '1').strip().lower() not in ('0', 'false', 'no')

    try:
        with git_lock():
            # Codex provides turn_id; guard against duplicate hook registration.
            if turn_id:
                fingerprint = hashlib.sha256(f'{client}\x00{session_id}\x00{turn_id}'.encode()).hexdigest()
                for old in ENTRY_DIR.glob('AI-*.md'):
                    if f'- **Event fingerprint:** {fingerprint}' in old.read_text(encoding='utf-8'):
                        return response(client, f'Already recorded: {old.stem} (duplicate event ignored).\nApproved UX lessons ({stage}):\n{rules}{design_context}')
            else:
                fingerprint = 'not-available'

            entry_id = f"AI-{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}-{secrets.token_hex(6)}"
            ENTRY_DIR.mkdir(parents=True, exist_ok=True)
            target = ENTRY_DIR / f'{entry_id}.md'
            content = harness.template_entry(entry_id, args, prompt, stage)
            extra = ('- **Capture mode:** automatic UserPromptSubmit hook\n'
                     f'- **Client:** {safe_field(client)}\n'
                     f'- **Session ID:** {session_id}\n'
                     f'- **Turn ID:** {turn_id or "not-available"}\n'
                     f'- **Event fingerprint:** {fingerprint}\n'
                     f'- **Git branch:** {branch}\n'
                     f'- **Approved lessons revision:** {rules_sha}\n'
                     f'- **Design constraints revision:** {design_sha}\n'
                     '- **Event origin:** client-submitted turn (may include scheduled/agent-origin turns)\n'
                     '- **Classification required:** HD interface / non-artifact / Hito 2 work\n\n')
            content = content.replace('## Exact prompt\n', extra + '## Exact prompt\n', 1)
            target.write_text(content, encoding='utf-8')
            # Log only this new file; unrelated staged changes remain untouched.
            relative = target.relative_to(ROOT).as_posix()
            add = shell_git('add', '--', relative)
            if add.returncode:
                return response(client, f'Prompt saved locally ({entry_id}) but Git staging FAILED: {safe_field(add.stderr)}. Fix Git and resend.', block=True)
            commit = shell_git('commit', '--only', '-m', f'docs(ai-log): auto-capture {entry_id} [{stage}/{client}]', '--', relative)
            if commit.returncode:
                return response(client, f'Prompt saved locally ({entry_id}) but Git commit FAILED: {safe_field(commit.stderr)}. Fix Git and resend.', block=True)
            short_sha = shell_git('rev-parse', '--short', 'HEAD').stdout.strip()
            if auto_push:
                if branch in ('main', 'master', 'develop'):
                    return response(client, f'Saved {entry_id}, commit {short_sha}. Push SKIPPED on shared branch {branch}; create your feature branch.\nApproved UX lessons ({stage}):\n{rules}{design_context}', warning=True)
                pushed = shell_git('push', timeout=8.0)
                if pushed.returncode:
                    return response(client, f'Saved {entry_id}, commit {short_sha} LOCAL ONLY. Push failed: {safe_field(pushed.stderr)}. Set upstream with git push -u origin {branch}.\nApproved UX lessons ({stage}):\n{rules}{design_context}', warning=True)
                return response(client, f'Saved {entry_id}, commit {short_sha}, push OK ({branch}). Human review pending.\nCurrent approved UX lessons ({stage}):\n{rules}{design_context}\nRead context/README.md and learning/README.md; propose a lesson when correcting a demonstrated error.')
            return response(client, f'Saved {entry_id}, commit {short_sha} locally; automatic push disabled (UX_HARNESS_AUTO_PUSH=0).\nApproved UX lessons ({stage}):\n{rules}{design_context}', warning=True)
    except Exception as exc:
        return response(client, 'Logging failed: ' + safe_field(exc) + '. Prompt was not confirmed in Git.', block=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--client', required=True, choices=('codex', 'claude-code', 'opencode'))
    args = parser.parse_args()
    try:
        payload = json.load(sys.stdin)
    except (ValueError, UnicodeDecodeError) as exc:
        return response(args.client, 'Hook input is invalid JSON: ' + safe_field(exc), block=True)
    return capture(payload, args.client)


if __name__ == '__main__':
    raise SystemExit(main())
