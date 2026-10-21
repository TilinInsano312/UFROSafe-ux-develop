#!/usr/bin/env python3
"""UFROSafe milestone-gated collaborative UX harness. Stdlib only."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import secrets
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG_DIR = ROOT / 'ai_log' / 'entries'
TEMPLATE = ROOT / 'templates' / 'AI_PROMPT_ENTRY.md'
STATE = ROOT / 'current' / 'milestone.json'
CONFIG = ROOT / 'harness.yaml'
GATE1 = ROOT / 'rubric' / 'HITO1_GATE.json'
EXPECTED_GATE1 = (
    'problem_solution_and_scope', 'ux_elements_traceability', 'benchmark',
    'personas', 'value_canvas', 'navigation_flow', 'customer_journey',
    'low_fi_and_evolution', 'hd_interfaces', 'ai_log',
    'presentation_content', 'presentation_formal_and_repository',
)
CHECKPOINT1 = ROOT / 'milestones' / 'hito1' / 'checkpoint.json'

REQUIRED_FILES = [
    'AGENTS.md', 'HARNESS.md', 'harness.yaml', 'current/milestone.json',
    'references/REFERENCE_BOARD.md', 'references/SOURCE_QUALITY_NOTES.md',
    'scope/HITO1_SCOPE.md', 'scope/FIGMA_INFORMATION_ARCHITECTURE.md',
    'scope/UX_ELEMENT_TRACEABILITY.md', 'design/FIGMA_AGENT_PROMPT.md',
    'design/FIGMA_PAGE_STRUCTURE.md', 'design/UX_LAWS_AND_HEURISTICS.md',
    'design/DESIGN_SYSTEM_RULES.md', 'design/DESIGN_CONSTRAINTS.md', 'design/SCREEN_ACCEPTANCE_CRITERIA.md',
    'rubric/HITO1_RUBRIC_CHECKLIST.md', 'rubric/HITO1_GATE.json',
    'rubric/DEFINITION_OF_DONE.md', 'ai_log/AI_USAGE_LOG.md',
    'templates/AI_PROMPT_ENTRY.md', 'team/GIT_WORKFLOW.md',
    'tools/prompt_hook.py', '.claude/settings.json', '.codex/hooks.json', 'CLAUDE.md',
    'opencode.json', '.opencode/plugins/ufrosafe-auto-log.js',
    'tools/learning.py', 'tools/design_rules.py', 'learning/README.md', 'learning/APPROVED_RULES.md',
    'context/README.md', 'context/PROJECT_BRIEF.md', 'context/OPEN_QUESTIONS.md',
    'learning/ERROR_CHECKLIST.md', 'context/decisions/TEMPLATE.md',
    'tools/handoff.py', 'handoff/README.md', 'handoff/CURRENT_HANDOFF.md',
    'handoff/PROGRESS.md', 'handoff/TASKS.md', 'handoff/DECISIONS.md',
    'handoff/templates/SESSION_HANDOFF.md',
    'hito2/HITO2_RUBRIC_CHECKLIST.md', 'hito2/HAI_AUDIT_TEMPLATE.md',
    'hito2/ERROR_MATRIX_TEMPLATE.md', 'hito2/AUTONOMY_CONTRACT_TEMPLATE.md',
    'hito2/AI_FEATURE_SPEC.md', 'hito2/EVALUATION_PLAN_TEMPLATE.md',
    'hito2/FIGMA_EXTENSION.md', '.github/workflows/harness-audit.yml',
]
REQUIRED_SOURCES = [
    'sources/course/Hito1_Hito2_Course_Rubrics.docx',
    'sources/course/Hito2_HAI_Guidelines_Future.docx',
    'sources/product/UFROSafe_Project_Context.md',
    'sources/visual/UserUX-1.png', 'sources/visual/UserUX-2.png',
    'sources/visual/UserUX-3.png', 'sources/visual/Values_Canvas.png',
    'sources/visual/Navigation_Flow.png', 'sources/visual/Benchmark_Map.png',
]


def die(message: str, status: int = 2) -> None:
    print(f'ERROR: {message}', file=sys.stderr)
    raise SystemExit(status)


def timestamp() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8'))


def save_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def milestone() -> str:
    return load_json(STATE)['active_milestone']


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(['git', '-C', str(ROOT), *args], text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=check)


def require_git() -> Path:
    result = git('rev-parse', '--show-toplevel', check=False)
    if result.returncode != 0:
        die('No Git repository found. Run git init or add this harness to a cloned repository.')
    repo = Path(result.stdout.strip()).resolve()
    if not ROOT.is_relative_to(repo):
        die('Harness must be inside the active Git repository.')
    for field in ('user.name', 'user.email'):
        if not git('config', '--get', field, check=False).stdout.strip():
            die(f'Missing git {field}. Configure it before recording a prompt.')
    return repo


def repo_path(path: Path) -> str:
    return path.relative_to(require_git()).as_posix()


def ensure_branch() -> None:
    branch = git('branch', '--show-current', check=False).stdout.strip()
    if not branch:
        die('Use a named Git branch (not detached HEAD) to track prompt commits.')


def commit_files(files: list[Path], message: str, push: bool = False) -> None:
    require_git()
    ensure_branch()
    rel = [repo_path(p) for p in files]
    added = git('add', '--', *rel, check=False)
    if added.returncode:
        die(f'Could not stage log: {added.stderr.strip()}')
    # Commit --only explicitly selects the requested files, never unrelated staged work.
    result = git('commit', '--only', '-m', message, '--', *rel, check=False)
    if result.returncode:
        die('Git commit failed; files were retained locally. Resolve the problem and '
            f'commit them manually before using the prompt. Git says: {result.stderr.strip()}')
    sha = git('rev-parse', '--short', 'HEAD').stdout.strip()
    print(f'Committed {sha}: {message}')
    if push:
        result = git('push', check=False)
        if result.returncode:
            die('Commit exists LOCALLY but push failed. Do not assume teammates can see it. '
                f'Run git push after fixing the remote/upstream. Git says: {result.stderr.strip()}')
        print('Pushed to the configured upstream branch.')


def template_entry(entry_id: str, args: argparse.Namespace, prompt: str, stage: str) -> str:
    content = TEMPLATE.read_text(encoding='utf-8')
    # Fence stays intact when prompt includes triple backticks.
    fence = '`' * (max(4, max((len(m.group(0)) for m in re.finditer(r'`+', prompt)), default=0) + 1))
    replacements = {
        '{{ID}}': entry_id, '{{DATETIME}}': timestamp(), '{{AUTHOR}}': args.author,
        '{{TOOL}}': args.tool, '{{ARTIFACT}}': args.artifact,
        '{{PROMPT}}': prompt, '{{MILESTONE}}': stage,
        '{{PURPOSE}}': args.purpose, '{{FIGMA_URL}}': args.figma_url or 'PENDING',
        '{{FENCE}}': fence,
    }
    for key, val in replacements.items():
        content = content.replace(key, val)
    return content


def create_entry(args: argparse.Namespace, auto_commit: bool) -> int:
    stage = milestone()
    if stage == 'hito1' and args.purpose != 'hd-interface-iteration':
        die('Hito 1 only permits AI-assisted HD interface iteration; research/Personas/Canvas/CJM/flows/Low-Fi are human work.')
    if stage == 'hito2' and not CHECKPOINT1.exists():
        die('Hito 2 requires an existing Hito 1 baseline checkpoint.')
    if auto_commit:
        require_git()
        ensure_branch()
    prompt_file = Path(args.prompt_file)
    if not prompt_file.exists():
        die(f'Prompt file not found: {prompt_file}')
    prompt = prompt_file.read_text(encoding='utf-8').strip()
    if not prompt:
        die('Prompt file is empty.')
    entry_id = f"AI-{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}-{secrets.token_hex(5)}"
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    out = LOG_DIR / f'{entry_id}.md'
    out.write_text(template_entry(entry_id, args, prompt, stage), encoding='utf-8')
    print(f'Logged prompt: {out.relative_to(ROOT)}')
    if auto_commit:
        commit_files([out], f'docs(ai-log): record {entry_id} [{stage}]', push=args.push)
    print('NEXT: Send exactly this prompt to the AI/Figma tool. Then fill in the actual '
          'output, Figma link and three HUMAN decisions; run review-log to commit the review.')
    print(f'Log ID: {entry_id}')
    if not auto_commit:
        print('WARNING: No automatic commit was made. Do not use this option for team prompting.')
    return 0


def extract_field(text: str, field: str) -> str:
    m = re.search(r'^- \*\*' + re.escape(field) + r':\*\*\s*(.*?)\s*$', text, re.M)
    return m.group(1).strip() if m else ''


def entry_issues(path: Path, complete: bool = False) -> list[str]:
    text = path.read_text(encoding='utf-8')
    issues: list[str] = []
    for heading in ('## Exact prompt', '## Inputs / references', '## Output summary',
                    '## Decision 1', '## Decision 2', '## Decision 3',
                    '## UX / rubric traceability', '## Final status'):
        if heading not in text:
            issues.append(f'missing heading: {heading}')
    for field in ('ID', 'Timestamp', 'Member', 'Tool/model', 'Milestone',
                  'Purpose', 'Artifact / Figma frame', 'Review state', 'Disposition'):
        if not extract_field(text, field):
            issues.append(f'missing field: {field}')
    if path.stem != extract_field(text, 'ID'):
        issues.append('filename and ID mismatch')
    if extract_field(text, 'Milestone') not in ('hito1', 'hito2'):
        issues.append('invalid milestone')
    purpose = extract_field(text, 'Purpose')
    stage = extract_field(text, 'Milestone')
    review_state = extract_field(text, 'Review state')
    if purpose == 'pending-classification' and (complete or review_state == 'Reviewed'):
        issues.append('automatic prompt still pending-classification; human review required before release')
    if stage == 'hito1' and purpose not in ('hd-interface-iteration', 'non-artifact-interaction', 'pending-classification'):
        issues.append('forbidden Hito 1 AI activity')
    if stage == 'hito2' and purpose not in ('hito2-ai-feature-design', 'hito2-evaluation-assistance', 'hd-interface-iteration', 'non-artifact-interaction', 'pending-classification'):
        issues.append('invalid Hito 2 purpose')
    m = re.search(r'## Exact prompt\s*\n(.*?)(?=\n## |\Z)', text, re.S)
    if not m or not re.search(r'\S', m.group(1).replace('`', '')):
        issues.append('empty exact prompt')
    state = extract_field(text, 'Review state')
    if state not in ('Draft', 'Reviewed'):
        issues.append('invalid review state')
    if complete or state == 'Reviewed':
        # A user's exact prompt can legitimately contain the words TODO/PENDING.
        outside_prompt = re.sub(r'## Exact prompt\s*\n.*?(?=\n## |\Z)', '## Exact prompt [verbatim stored]', text, flags=re.S)
        if 'TODO' in outside_prompt or 'PENDING' in outside_prompt:
            issues.append('unresolved TODO/PENDING review content')
        non_artifact = purpose == 'non-artifact-interaction'
        allowed_dispositions = ('Not applicable',) if non_artifact else ('Accepted', 'Modified', 'Rejected')
        if extract_field(text, 'Disposition') not in allowed_dispositions:
            issues.append('disposition not chosen')
        if non_artifact:
            rationale = extract_field(text, 'Non-artifact rationale')
            if len(rationale) < 20 or 'TODO' in rationale.upper() or 'PENDING' in rationale.upper():
                issues.append('non-artifact purpose requires specific human rationale')
        for num in (() if non_artifact else range(1, 4)):
            match = re.search(rf'## Decision {num}\s*\n(.*?)(?=\n## |\Z)', text, re.S)
            if not match or any(s not in match.group(1) for s in ('**AI proposal:**', '**Human decision:**', '**Reason:**')):
                issues.append(f'Decision {num} incomplete')
        final = text.split('## Final status', 1)[-1]
        if not non_artifact and final.count('- [x]') < 4:
            issues.append('final human review checklist not fully checked')
    return issues


def get_entries() -> list[Path]:
    return sorted(LOG_DIR.glob('AI-*.md'))


def cmd_prompt(args: argparse.Namespace) -> int:
    return create_entry(args, auto_commit=True)


def cmd_new_log(args: argparse.Namespace) -> int:
    return create_entry(args, auto_commit=True)


def cmd_review_log(args: argparse.Namespace) -> int:
    path = LOG_DIR / f'{args.id}.md'
    if not path.is_file() or path.stem != args.id:
        die('Invalid or unknown log ID.')
    text = path.read_text(encoding='utf-8')
    new = re.sub(r'(?m)^- \*\*Review state:\*\* Draft$', '- **Review state:** Reviewed', text)
    path.write_text(new, encoding='utf-8')
    problems = entry_issues(path, complete=True)
    if problems:
        if new != text:
            path.write_text(text, encoding='utf-8')
        die('Cannot review this log: ' + '; '.join(problems))
    commit_files([path], f'docs(ai-log): review {args.id}', push=args.push)
    return 0


def cmd_triage_nonartifact(args: argparse.Namespace) -> int:
    """Human asserts a captured message did NOT assist a UX deliverable.

    This does not authorize Hito 1 AI research; only classify housekeeping prompts.
    """
    if len(args.reason.strip()) < 20:
        die('A specific, minimum 20-character human rationale is required.')
    path = LOG_DIR / f'{args.id}.md'
    if path.stem != args.id or not path.is_file():
        die('Unknown AI log ID.')
    text = path.read_text(encoding='utf-8')
    if extract_field(text, 'Review state') != 'Draft':
        die('Only draft prompt logs can be classified as non-artifact.')
    if extract_field(text, 'Purpose') != 'pending-classification':
        die('Only automatically captured unclassified prompts can be triaged this way.')
    replacements = {
        '- **Purpose:** pending-classification': '- **Purpose:** non-artifact-interaction',
        '- **Figma URL:** PENDING': '- **Figma URL:** Not applicable',
        '- **Disposition:** PENDING': '- **Disposition:** Not applicable',
        '- **Review state:** Draft': '- **Review state:** Reviewed',
        '- **Artifact / Figma frame:** UNCLASSIFIED — human review required': '- **Artifact / Figma frame:** None (housekeeping prompt)',
        '- **Non-artifact rationale:** PENDING (human classification only)':
            '- **Non-artifact rationale:** ' + args.reason.strip().replace('\n', ' '),
    }
    for original, replacement in replacements.items():
        if original not in text:
            die('Unexpected log format. Edit and review the entry manually.')
        text = text.replace(original, replacement, 1)
    # Non-artifact entries are not UX artefacts. Retain full verbatim prompt,
    # and explicitly mark the human-review sections as not applicable.
    before, marker, after = text.partition('## Exact prompt')
    if not marker:
        die('Missing exact prompt section.')
    prompt_section, tail_marker, tail = after.partition('## Inputs / references')
    if not tail_marker:
        die('Missing references section.')
    tail = tail.replace('TODO', 'N/A: classified as non-artifact by a human')
    tail = tail.replace('PENDING', 'N/A: classified as non-artifact by a human')
    text = before + marker + prompt_section + tail_marker + tail
    path.write_text(text, encoding='utf-8')
    issues = entry_issues(path, complete=True)
    if issues:
        die('Cannot classify: ' + '; '.join(issues))
    commit_files([path], f'docs(ai-log): classify {args.id} as non-artifact', push=args.push)
    return 0


def cmd_list_logs(args: argparse.Namespace) -> int:
    lines = ['# AI Usage Log — Generated Index', '',
             '> Source of truth: one entry per prompt in `ai_log/entries/`.', '',
             '| ID | Milestone | Member | Artifact | State | Entry |',
             '|---|---|---|---|---|---|']
    for file in get_entries():
        text = file.read_text(encoding='utf-8')
        values = [extract_field(text, f) for f in ('ID', 'Milestone', 'Member',
                                                  'Artifact / Figma frame', 'Review state')]
        values = [v.replace('|', '\\|').replace('\n', ' ') for v in values]
        lines.append('| ' + ' | '.join(values + [f'`entries/{file.name}`']) + ' |')
    contents = '\n'.join(lines) + '\n'
    if args.output:
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(contents, encoding='utf-8')
        print(f'Wrote {target}')
    else:
        print(contents)
    return 0


def config_stage() -> str:
    match = re.search(r'(?m)^active_milestone:\s*(hito[12])\s*$', CONFIG.read_text(encoding='utf-8'))
    return match.group(1) if match else 'INVALID'


def check_gate() -> list[str]:
    problems = []
    data = load_json(GATE1)
    checks = data.get('checks', {})
    for required in EXPECTED_GATE1:
        if required not in checks:
            problems.append(f'Hito 1 gate missing rubric evidence row: {required}')
    for key, value in checks.items():
        if value.get('status') != 'reviewed':
            problems.append(f'Hito 1 rubric row not reviewed: {key}')
        evidence = value.get('evidence', '').strip()
        if len(evidence) < 12 or any(token in evidence.upper() for token in ('PENDING', 'TODO', 'PLACEHOLDER')):
            problems.append(f'Hito 1 rubric row lacks located evidence: {key}')
    return problems


def run_audit(mode: str) -> list[str]:
    issues: list[str] = []
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            issues.append(f'Missing file: {rel}')
    for rel in REQUIRED_SOURCES:
        if not (ROOT / rel).exists():
            issues.append(f'Missing source: {rel}')
    if milestone() != config_stage():
        issues.append('active milestone mismatch between harness.yaml and current/milestone.json')
    if milestone() == 'hito2':
        if not CHECKPOINT1.exists():
            issues.append('Hito 2 active without a Hito 1 checkpoint')
        else:
            cp = load_json(CHECKPOINT1)
            for field in ('baseline_git_commit', 'reviewed_by', 'figma_prototype_url', 'reviewed_at_utc'):
                if not cp.get(field):
                    issues.append(f'Hito 1 checkpoint missing: {field}')
            if not cp.get('figma_manually_reviewed') or not cp.get('rubric_manually_reviewed'):
                issues.append('Hito 1 checkpoint has no explicit human review confirmations')
            if git('rev-parse', '--show-toplevel', check=False).returncode == 0:
                if git('ls-files', '--error-unmatch', repo_path(CHECKPOINT1), check=False).returncode:
                    issues.append('Hito 1 checkpoint is not tracked in Git')
    # Check current design instructions and their mandatory agent entry points.
    try:
        import design_rules
        issues.extend(design_rules.audit_design_rules())
    except (OSError, ValueError) as exc:
        issues.append(f'Design constraints audit error: {exc}')
    # Handoff records are evidence-bearing team updates; snapshots are not proof of execution.
    try:
        import handoff
        issues.extend(handoff.audit())
    except (ValueError, OSError, KeyError) as exc:
        issues.append(f'Handoff audit error: {exc}')
    # Detect tampered/generated instructions and malformed learning records.
    try:
        import learning
        issues.extend(learning.audit_learning(strict=mode == 'release'))
    except (ValueError, OSError) as exc:
        issues.append(f'Learning memory audit error: {exc}')
    for p in get_entries():
        for issue in entry_issues(p, complete=mode == 'release'):
            issues.append(f'{p.relative_to(ROOT)}: {issue}')
    if mode == 'release' and milestone() == 'hito1':
        issues.extend(check_gate())
    return issues


def cmd_audit(args: argparse.Namespace) -> int:
    mode = args.mode
    print(f'UFROSafe audit | {milestone()} | {mode}')
    entries = get_entries()
    print(f'Prompts: {len(entries)} | Reviewed: {sum(extract_field(p.read_text(encoding="utf-8"), "Review state") == "Reviewed" for p in entries)}')
    problems = run_audit(mode)
    if problems:
        print('FAIL')
        for p in problems:
            print(f' - {p}')
        return 1
    print('PASS (repository checks only; Figma and human rubric evidence need human inspection)')
    return 0


def ensure_clean() -> None:
    status = git('status', '--porcelain', check=False).stdout.strip()
    if status:
        die('Working tree must be clean to checkpoint/activate a milestone. Commit or stash your work first.')


def cmd_checkpoint_hito1(args: argparse.Namespace) -> int:
    if milestone() != 'hito1':
        die('Hito 1 checkpoint can only be created while Hito 1 is active.')
    require_git()
    ensure_branch()
    if not (args.confirm_figma_reviewed and args.confirm_rubric_reviewed):
        die('Two explicit human confirmations are required for Figma and rubric review.')
    if not args.figma_url.startswith('https://www.figma.com/'):
        die('Provide the reviewed Figma prototype URL.')
    if not args.reviewer.strip():
        die('A human reviewer name is required.')
    issues = run_audit('release')
    if issues:
        die('Cannot checkpoint Hito 1:\n - ' + '\n - '.join(issues))
    ensure_clean()
    data = {
        'milestone': 'hito1', 'state': 'human-reviewed-baseline',
        'reviewed_at_utc': timestamp(), 'reviewed_by': args.reviewer,
        'figma_prototype_url': args.figma_url,
        'figma_manually_reviewed': True, 'rubric_manually_reviewed': True,
        'baseline_git_commit': git('rev-parse', 'HEAD').stdout.strip(),
        'note': 'Human sign-off; automatic tooling cannot verify Figma or teaching staff approval.',
    }
    save_json(CHECKPOINT1, data)
    commit_files([CHECKPOINT1], 'chore(milestone): checkpoint Hito 1 human-reviewed baseline', push=args.push)
    print('Hito 1 baseline checkpoint created. To begin Hito 2, run activate-hito2 explicitly.')
    return 0


def cmd_activate_hito2(args: argparse.Namespace) -> int:
    if milestone() != 'hito1':
        die('Hito 2 already active.')
    require_git()
    ensure_branch()
    if not CHECKPOINT1.is_file():
        die('No Hito 1 checkpoint. Finish and human-review Hito 1 first.')
    if git('ls-files', '--error-unmatch', repo_path(CHECKPOINT1), check=False).returncode:
        die('Hito 1 checkpoint is not committed in Git.')
    issues = run_audit('release')
    if issues:
        die('Hito 1 is not ready for transition:\n - ' + '\n - '.join(issues))
    ensure_clean()
    state = load_json(STATE)
    state['active_milestone'] = 'hito2'
    state['hito2_activated_at_utc'] = timestamp()
    state['hito1_checkpoint_path'] = 'milestones/hito1/checkpoint.json'
    config = CONFIG.read_text(encoding='utf-8')
    new_config, n = re.subn(r'(?m)^active_milestone:\s*hito1\s*$', 'active_milestone: hito2', config)
    if n != 1:
        die('Expected exactly one active_milestone: hito1 line in harness.yaml.')
    CONFIG.write_text(new_config, encoding='utf-8')
    save_json(STATE, state)
    commit_files([CONFIG, STATE], 'chore(milestone): activate Hito 2 from Hito 1 baseline', push=args.push)
    print('Hito 2 ACTIVE. Hito 1 evidence and Figma baseline remain intact.')
    return 0


def cmd_install_hooks(_: argparse.Namespace) -> int:
    require_git()
    path = (ROOT / '.githooks').resolve()
    for hook in ('pre-commit', 'pre-push'):
        if not (path / hook).is_file():
            die(f'Missing hook script: {path / hook}')
    git('config', '--local', 'core.hooksPath', str(path))
    print(f'Git hooks enabled for this clone: {path}')
    print('Note: each teammate must run this in their own clone. CI is the shared backstop.')
    return 0


def cmd_doctor(_: argparse.Namespace) -> int:
    """Check local prerequisites; cannot verify client trust or live hook delivery."""
    issues = []
    print('UFROSafe agent hook setup check (local diagnostics only)')
    for app, file in (('Claude Code', ROOT / '.claude/settings.json'),
                      ('Codex', ROOT / '.codex/hooks.json')):
        try:
            data = load_json(file)
            group = data['hooks']['UserPromptSubmit'][0]['hooks']
            found = any('tools/prompt_hook.py' in str(h) for h in group)
        except (OSError, ValueError, KeyError, IndexError, TypeError):
            found = False
        print(f'{app} project hook config: ' + ('present' if found else 'MISSING/INVALID'))
        if not found:
            issues.append(f'{app} UserPromptSubmit hook configuration')
    # OpenCode uses a project-local plugin (not UserPromptSubmit). The actual
    # loaded/trusted status must still be verified by sending a real turn.
    plugin_file = ROOT / '.opencode/plugins/ufrosafe-auto-log.js'
    config_file = ROOT / 'opencode.json'
    try:
        oc = load_json(config_file)
        plugin_ok = ('chat.message' in plugin_file.read_text(encoding='utf-8') and
                     'tools/prompt_hook.py' in plugin_file.read_text(encoding='utf-8') and
                     'design/DESIGN_CONSTRAINTS.md' in oc.get('instructions', []) and
                     'learning/APPROVED_RULES.md' in oc.get('instructions', []))
    except (OSError, ValueError, KeyError, TypeError):
        plugin_ok = False
    print('OpenCode project plugin/config: ' + ('present' if plugin_ok else 'MISSING/INVALID'))
    if not plugin_ok:
        issues.append('OpenCode plugin/instructions configuration')
    for field in ('user.name', 'user.email'):
        result = git('config', '--get', field, check=False)
        print(f'Git {field}: ' + ('configured' if result.stdout.strip() else 'MISSING'))
        if not result.stdout.strip():
            issues.append(f'git config {field}')
    branch = git('branch', '--show-current', check=False).stdout.strip()
    upstream = git('rev-parse', '--abbrev-ref', '--symbolic-full-name', '@{u}', check=False)
    print('Branch: ' + (branch or 'MISSING'))
    print('Upstream: ' + (upstream.stdout.strip() or 'MISSING'))
    if not branch:
        issues.append('named local branch')
    if not upstream.stdout.strip():
        issues.append('upstream (git push -u origin HEAD)')
    if branch in ('main', 'master', 'develop'):
        print('WARNING: auto-push is intentionally skipped on shared branches. Create ux/<member>-<scope>.')
        issues.append('personal feature branch')
    try:
        import design_rules
        rules_issues = design_rules.audit_design_rules()
        print('Current design constraints: ' + ('valid and linked' if not rules_issues else 'INVALID'))
        issues.extend(rules_issues)
    except (OSError, ValueError) as exc:
        issues.append('Design constraints could not load: ' + str(exc))
    print('TRUST: confirm Codex/Claude hooks and that OpenCode loads the project .opencode/plugins/ plugin.')
    print('VERIFY: send a harmless prompt and check its entry, git commit and remote push.')
    print('PASS' if not issues else 'SETUP INCOMPLETE: ' + ', '.join(issues))
    return 0 if not issues else 1


def cmd_status(_: argparse.Namespace) -> int:
    stage = milestone()
    entries = get_entries()
    reviewed = sum(extract_field(p.read_text(encoding='utf-8'), 'Review state') == 'Reviewed' for p in entries)
    print('UFROSafe collaborative UX harness')
    print(f'Active: {stage}; AI log entries: {len(entries)}; human-reviewed: {reviewed}; pending: {len(entries)-reviewed}')
    print('Hito 1 checkpoint: ' + ('present' if CHECKPOINT1.exists() else 'not created'))
    try:
        import handoff
        events, reviews = handoff.state_data()
        print(f'Handoff events: {len(events)}; human evidence reviews: {len(reviews)}')
    except (OSError, ValueError) as exc:
        print(f'Handoff: unavailable ({exc})')
    print('Codex and Claude Code: UserPromptSubmit captures prompts once project hooks are trusted/enabled.')
    print('Direct web Figma/ChatGPT prompts are outside these hooks. Push may require upstream/permissions.')
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    def prompt_args(p: argparse.ArgumentParser) -> None:
        p.add_argument('--artifact', required=True)
        p.add_argument('--tool', required=True)
        p.add_argument('--author', required=True)
        p.add_argument('--prompt-file', required=True)
        p.add_argument('--figma-url', default='')
        p.add_argument('--purpose', default='hd-interface-iteration',
                       choices=('hd-interface-iteration', 'hito2-ai-feature-design', 'hito2-evaluation-assistance'))
        p.add_argument('--push', action='store_true', help='Push commit to tracked remote after commit')
    p = commands.add_parser('prompt', help='Record exact prompt and AUTO-COMMIT before AI use')
    prompt_args(p)
    p.set_defaults(func=cmd_prompt)
    p = commands.add_parser('new-log', help='Compatibility alias; commits by default')
    prompt_args(p)
    p.set_defaults(func=cmd_new_log)
    p = commands.add_parser('review-log', help='Validate human decisions and auto-commit reviewed entry')
    p.add_argument('--id', required=True)
    p.add_argument('--push', action='store_true')
    p.set_defaults(func=cmd_review_log)
    p = commands.add_parser('triage-nonartifact', help='Human review: mark an auto-captured prompt as housekeeping, not UX assistance')
    p.add_argument('--id', required=True)
    p.add_argument('--reason', required=True)
    p.add_argument('--push', action='store_true')
    p.set_defaults(func=cmd_triage_nonartifact)
    p = commands.add_parser('list-logs', help='Build a conflict-free index from individual log files')
    p.add_argument('--output', help='Optional path for generated Markdown')
    p.set_defaults(func=cmd_list_logs)
    p = commands.add_parser('audit', help='Check project and AI usage logs')
    p.add_argument('--mode', choices=('working', 'release'), default='working')
    p.set_defaults(func=cmd_audit)
    p = commands.add_parser('checkpoint-hito1', help='Human sign-off / snapshot of Hito 1 before Hito 2')
    p.add_argument('--reviewer', required=True)
    p.add_argument('--figma-url', required=True)
    p.add_argument('--confirm-figma-reviewed', action='store_true')
    p.add_argument('--confirm-rubric-reviewed', action='store_true')
    p.add_argument('--push', action='store_true')
    p.set_defaults(func=cmd_checkpoint_hito1)
    p = commands.add_parser('activate-hito2', help='Activate Hito 2 only with committed Hito 1 checkpoint')
    p.add_argument('--push', action='store_true')
    p.set_defaults(func=cmd_activate_hito2)
    p = commands.add_parser('install-hooks', help='Enable shared Git hooks in this clone')
    p.set_defaults(func=cmd_install_hooks)
    p = commands.add_parser('doctor', help='Check Git identity/upstream and agent hook config (cannot verify trust)')
    p.set_defaults(func=cmd_doctor)
    p = commands.add_parser('status', help='Show active milestone and log state')
    p.set_defaults(func=cmd_status)
    args = parser.parse_args()
    return args.func(args)


if __name__ == '__main__':
    raise SystemExit(main())
