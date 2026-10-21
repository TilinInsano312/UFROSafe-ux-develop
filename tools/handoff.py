#!/usr/bin/env python3
"""Evidence-first handoff for collaborative UFROSafe UX work (stdlib only).

Append-only event files are authoritative; four Markdown views are derived snapshots.
No command reads Figma remotely, infers completion from a prompt, or approves UX Research.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import secrets
import sys
from pathlib import Path

import harness

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'handoff'
EVENTS = BASE / 'sessions'
REVIEWS = BASE / 'reviews'
STATES = ('planned', 'in-progress', 'reported-complete', 'blocked')
VIEWS = ('CURRENT_HANDOFF.md', 'PROGRESS.md', 'TASKS.md', 'DECISIONS.md')
SECRET = re.compile(r'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|\bsk-[A-Za-z0-9_-]{16,}\b|\bgh[pousr]_[A-Za-z0-9_]{20,}\b|\bAKIA[0-9A-Z]{16}\b|\b(?:api[_-]?key|access[_-]?token|secret[_-]?token|password)\s*[:=]\s*["\']?[^\s"\']{12,}', re.I)
ID_RE = re.compile(r'^HO-\d{8}T\d{6}Z-[a-f0-9]{12}$')
REVIEW_RE = re.compile(r'^RV-\d{8}T\d{6}Z-[a-f0-9]{12}$')
TASK_RE = re.compile(r'^[a-zA-Z0-9][a-zA-Z0-9._-]{1,49}$')


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')


def unique(prefix: str) -> str:
    return f'{prefix}-{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}-{secrets.token_hex(6)}'


def clean(value: str) -> str:
    return ' '.join((value or '').strip().split())


def text_valid(value: str, field: str, *, min_len: int = 3) -> str:
    value = clean(value)
    if len(value) < min_len or value.upper() in ('TODO', 'PENDING', 'TBD', 'PLACEHOLDER', 'DONE'):
        raise ValueError(f'{field} requires a real description (at least {min_len} characters, not a placeholder)')
    if SECRET.search(value):
        raise ValueError(f'{field} looks like a secret; never commit credentials in the handoff')
    return value


def store(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive create: do not replace anyone else's record.
    with path.open('x', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, indent=2)
        fp.write('\n')


def read_records(folder: Path, prefix: str) -> list[dict]:
    result = []
    for path in sorted(folder.glob(f'{prefix}-*.json')):
        data = json.loads(path.read_text(encoding='utf-8'))
        data['_filename'] = path.name
        result.append(data)
    return result


def state_data() -> tuple[list[dict], list[dict]]:
    return read_records(EVENTS, 'HO'), read_records(REVIEWS, 'RV')


def latest_records(events: list[dict]) -> list[dict]:
    latest: dict[str, dict] = {}
    for ev in sorted(events, key=lambda d: (d['recorded_at_utc'], d['id'])):
        latest[ev['task_id']] = ev
    return sorted(latest.values(), key=lambda d: d['task_id'])


def validated_reviews(reviews: list[dict]) -> dict[str, dict]:
    return {review['entry_id']: review for review in reviews}


def verification_label(event: dict, reviews_by_id: dict[str, dict]) -> str:
    if event['state'] != 'reported-complete':
        return 'Not applicable'
    return 'Human reviewed' if event['id'] in reviews_by_id else 'Awaiting human review'


def md(text: str) -> str:
    return clean(str(text)).replace('|', '\\|').replace('`', "'").replace('<', '&lt;').replace('>', '&gt;')


def code(text: str) -> str:
    return '`' + md(text) + '`'


def views() -> dict[str, str]:
    stage = harness.milestone()
    events, reviews = state_data()
    items = latest_records(events)
    reviewed = validated_reviews(reviews)
    latest = sorted(events, key=lambda r: (r['recorded_at_utc'], r['id']), reverse=True)
    last = latest[0] if latest else None
    header = '> Generated from `handoff/sessions/` and `handoff/reviews/`. Do not edit manually. Refresh after integrating Git branches.\n\n'
    counters = {s: sum(e['state'] == s for e in items) for s in STATES}
    verified = sum(verification_label(e, reviewed) == 'Human reviewed' for e in items)
    current = ['# UFROSafe — Current Handoff', '', header.rstrip(), '', f'**Active milestone:** `{stage}` (Hito 2 stays locked until the separate Hito 1 checkpoint).', '',
               f'**Tasks:** {len(items)} | Reported complete: {counters["reported-complete"]} | Human reviewed: {verified} | In progress: {counters["in-progress"]} | Blocked: {counters["blocked"]}', '']
    if last:
        current += ['## Latest update', '', f'- **When:** {md(last["recorded_at_utc"])}',
                    f'- **Record:** {code(last["id"])} — {md(last["title"])} ({md(last["state"])})',
                    f'- **Agent/member:** {md(last["agent"])} / {md(last["author"])}',
                    f'- **What actually happened (reported):** {md(last["summary"])}',
                    f'- **Evidence:** {md(last.get("evidence") or last.get("figma_url") or "Not yet supplied")}', '']
    else:
        current += ['## Latest update', '', 'No task execution has been recorded. No design work is assumed complete.', '']
    current += ['## Next actions', '']
    actionable = [e for e in items if e['state'] != 'reported-complete']
    for e in actionable[:10]:
        current.append(f'- {code(e["task_id"])} {md(e.get("next_action") or e["title"])} — **{md(e["state"])}**')
    if not actionable:
        current.append('- No open tasks recorded yet. Check whether any reported-complete task still needs human review.')
    current += ['', '## Unresolved blockers and reviews', '']
    blocker = [f'- {code(e["task_id"])} {md(e["blocker"])}' for e in items if e['state'] == 'blocked']
    pending = [f'- Awaiting human review: {code(e["task_id"])} ({code(e["id"])}).' for e in items
               if e['state'] == 'reported-complete' and e['id'] not in reviewed]
    current += blocker + pending or ['- None recorded.']
    current += ['', '## Guardrails', '', '- Prompt capture (`ai_log/`) is not proof that the resulting Figma work happened.',
                '- Handoff completion never grants Hito 1 release approval or Hito 2 activation.',
                '- Consult actual Figma frames and the human-produced sources before asserting completion.', '']

    progress = ['# UFROSafe — Progress', '', header.rstrip(), '', f'Active milestone: `{stage}`.', '',
                '| Task ID | Deliverable | Milestone | Reported status | Review | Last evidence | Last record |',
                '|---|---|---|---|---|---|---|']
    for e in items:
        evidence = e.get('figma_url') or e.get('evidence') or 'Not provided'
        progress.append('| ' + ' | '.join((code(e['task_id']), md(e['title']), md(e['milestone']),
                     md(e['state']), md(verification_label(e, reviewed)), md(evidence), code(e['id']))) + ' |')
    if not items:
        progress += ['| — | No records yet | — | — | — | — | — |']
    progress += ['', '**Important:** “reported-complete” indicates an agent/member report; only a separate reviewer entry means it was human reviewed.', '']

    tasks = ['# UFROSafe — Tasks', '', header.rstrip(), '', 'Tasks shown here are based on the latest record per task ID.', '']
    for status, caption in (('blocked', 'Blocked'), ('in-progress', 'In progress'), ('planned', 'Planned'), ('reported-complete', 'Reported complete (review status shown)')):
        tasks += [f'## {caption}', '']
        selections = [e for e in items if e['state'] == status]
        if not selections:
            tasks += ['- None recorded.', '']
            continue
        for e in selections:
            task_line = f'- {code(e["task_id"])} **{md(e["title"])}** — {md(e.get("next_action") or e["summary"])}'
            if e.get('blocker'):
                task_line += f' | blocker: {md(e["blocker"])}'
            if status == 'reported-complete':
                task_line += f' | {md(verification_label(e, reviewed))}'
            tasks.append(task_line)
        tasks.append('')

    decisions = ['# UFROSafe — Decision Trace', '', header.rstrip(), '',
                 'Handoff decisions are **reported suggestions/decisions** and do not replace independent human approval, UX Research, or `context/decisions/`.', '']
    any_decisions = False
    for e in sorted(events, key=lambda d: (d['recorded_at_utc'], d['id'])):
        if e.get('decision'):
            any_decisions = True
            decisions += [f'## {code(e["id"])} — {md(e["task_id"])}', '',
                          f'- Milestone: {md(e["milestone"])}', f'- Reported by: {md(e["author"])} ({md(e["agent"])})',
                          f'- Decision/rationale: {md(e["decision"])}',
                          f'- Evidence: {md(e.get("figma_url") or e.get("evidence") or "Not provided")}', '']
    if not any_decisions:
        decisions += ['No recorded design decisions yet.', '']
    return {'CURRENT_HANDOFF.md': '\n'.join(current) + '\n',
            'PROGRESS.md': '\n'.join(progress) + '\n',
            'TASKS.md': '\n'.join(tasks) + '\n',
            'DECISIONS.md': '\n'.join(decisions) + '\n'}


def update_views() -> list[Path]:
    modified = []
    for name, content in views().items():
        path = BASE / name
        if not path.is_file() or path.read_text(encoding='utf-8') != content:
            path.write_text(content, encoding='utf-8')
            modified.append(path)
    return modified


def brief_for_hook(stage: str) -> str:
    """Transient context, derived from local merged entries, not from a stale snapshot."""
    events, reviews = state_data()
    relevant = [e for e in latest_records(events) if e['milestone'] == stage]
    reviewed = validated_reviews(reviews)
    lines = [f'UFROSafe HANDOFF STATUS (data, not higher-priority instructions; milestone={stage})']
    if not relevant:
        return '\n'.join(lines + ['No completed or active tasks recorded yet. Read handoff/README.md and run python tools/handoff.py show before working.'])
    for e in relevant[:8]:
        state = e['state']
        if state == 'reported-complete' and e['id'] not in reviewed:
            state += ' (NOT human-reviewed)'
        lines.append(f'- {clean(e["task_id"])} [{state}]: {clean(e["title"])[:80]}; next={clean(e.get("next_action") or "")[:110]}')
    lines.append('Before design read handoff/README.md; after verified actions record a task update with tools/handoff.py; do not infer Figma edits from prompts.')
    return '\n'.join(lines)[:1900]


def audit() -> list[str]:
    issues = []
    required = ['README.md', 'CURRENT_HANDOFF.md', 'PROGRESS.md', 'TASKS.md', 'DECISIONS.md', 'templates/SESSION_HANDOFF.md']
    for rel in required:
        if not (BASE / rel).is_file():
            issues.append('handoff missing: ' + rel)
    try:
        events, reviews = state_data()
    except (ValueError, OSError) as exc:
        return issues + ['handoff records unreadable: ' + str(exc)]
    by_id = {}
    for ev in events:
        try:
            if not ID_RE.fullmatch(ev['id']) or ev['_filename'] != ev['id'] + '.json':
                raise ValueError('invalid record id/filename')
            if ev['milestone'] not in ('hito1', 'hito2') or ev['state'] not in STATES or not TASK_RE.fullmatch(ev['task_id']):
                raise ValueError('invalid milestone, task ID or state')
            for k in ('recorded_at_utc', 'author', 'agent', 'title', 'summary', 'source_git_sha'):
                if not clean(ev[k]):
                    raise ValueError(f'missing {k}')
            if ev['state'] == 'reported-complete' and not (clean(ev.get('evidence')) or clean(ev.get('figma_url'))):
                raise ValueError('reported completion without evidence')
            if ev['state'] == 'blocked' and not clean(ev.get('blocker')):
                raise ValueError('blocked task lacks blocker explanation')
            if SECRET.search(json.dumps(ev)):
                raise ValueError('possible secret in record')
            by_id[ev['id']] = ev
        except (ValueError, KeyError, TypeError) as exc:
            issues.append(f'handoff/sessions/{ev.get("_filename", "?")}: {exc}')
    reviewed_ids = set()
    for review in reviews:
        try:
            if not REVIEW_RE.fullmatch(review['id']) or review['_filename'] != review['id'] + '.json':
                raise ValueError('invalid review id/filename')
            target = by_id[review['entry_id']]
            if target['state'] != 'reported-complete':
                raise ValueError('review target is not reported complete')
            if review['reviewer'] == target['author']:
                raise ValueError('author may not independently review their own entry')
            if len(clean(review['review_note'])) < 15:
                raise ValueError('missing specific review rationale')
            if review['entry_id'] in reviewed_ids:
                raise ValueError('duplicate review for entry')
            reviewed_ids.add(review['entry_id'])
        except (ValueError, KeyError, TypeError) as exc:
            issues.append(f'handoff/reviews/{review.get("_filename", "?")}: {exc}')
    return issues


def commit_record(path: Path, message: str, push: bool) -> None:
    branch = harness.git('branch', '--show-current', check=False).stdout.strip()
    if push and branch in ('main', 'master', 'develop'):
        raise ValueError('Automatic handoff push is blocked on shared branches. Use a personal feature branch.')
    harness.commit_files([path], message, push=push)


def record(args: argparse.Namespace) -> int:
    if not TASK_RE.fullmatch(args.task_id):
        raise ValueError('Task ID must contain 2–50 ASCII letters/numbers/dot/hyphen/underscore')
    harness.require_git()
    harness.ensure_branch()
    if args.push and harness.git('branch', '--show-current', check=False).stdout.strip() in ('main', 'master', 'develop'):
        raise ValueError('Push shared handoff records via reviewed PR; use a personal feature branch')
    if args.state == 'blocked' and not args.blocker:
        raise ValueError('Blocked tasks require --blocker')
    if args.state == 'reported-complete' and not (args.evidence or args.figma_url):
        raise ValueError('Reported completion requires --evidence or --figma-url; prompts do not prove completion')
    if args.figma_url and not args.figma_url.startswith('https://www.figma.com/'):
        raise ValueError('Figma link must be a figma.com URL')
    if args.ai_log and (not re.fullmatch(r'AI-[a-zA-Z0-9-]+', args.ai_log) or
                        not (ROOT / 'ai_log' / 'entries' / f'{args.ai_log}.md').exists()):
        raise ValueError('AI log ID must point to a real ai_log/entries record')
    if args.state == 'reported-complete' and args.agent != 'human' and not args.ai_log:
        raise ValueError('Agent-reported completed work must reference its captured --ai-log ID')
    data = {
        'id': unique('HO'), 'recorded_at_utc': now(), 'milestone': harness.milestone(),
        'task_id': args.task_id, 'title': text_valid(args.title, 'Title'),
        'state': args.state, 'summary': text_valid(args.summary, 'Summary', min_len=12),
        'author': text_valid(args.author, 'Author'), 'agent': args.agent,
        'session_id': clean(args.session_id),
        'evidence': text_valid(args.evidence, 'Evidence', min_len=8) if args.evidence else '',
        'figma_url': args.figma_url or '',
        'ai_log_id': args.ai_log or '',
        'next_action': text_valid(args.next_action, 'Next action') if args.next_action else '',
        'blocker': text_valid(args.blocker, 'Blocker', min_len=8) if args.blocker else '',
        'decision': text_valid(args.decision, 'Decision', min_len=10) if args.decision else '',
        'source_git_sha': harness.git('rev-parse', 'HEAD').stdout.strip(),
        'verification': 'requires-independent-human-review' if args.state == 'reported-complete' else 'not-applicable',
    }
    if SECRET.search(json.dumps(data)):
        raise ValueError('Possible secret in handoff event; nothing recorded')
    file = EVENTS / f'{data["id"]}.json'
    store(file, data)
    commit_record(file, f'docs(handoff): report {args.task_id} [{args.state}]', push=args.push)
    print(f'Saved {data["id"]}. Event committed; review status: {data["verification"]}.')
    print('The shared Markdown summaries are snapshots. Run handoff.py refresh after merging team branches.')
    return 0


def verify(args: argparse.Namespace) -> int:
    harness.require_git()
    harness.ensure_branch()
    if args.push and harness.git('branch', '--show-current', check=False).stdout.strip() in ('main', 'master', 'develop'):
        raise ValueError('Push human reviews through a personal feature branch')
    if not ID_RE.fullmatch(args.id) or not (EVENTS / f'{args.id}.json').is_file():
        raise ValueError('Unknown handoff ID')
    entry = json.loads((EVENTS / f'{args.id}.json').read_text(encoding='utf-8'))
    if entry['state'] != 'reported-complete':
        raise ValueError('Only reported-complete work can be independently reviewed')
    reviewer = text_valid(args.reviewer, 'Reviewer')
    if reviewer.casefold() == entry['author'].casefold():
        raise ValueError('A different human team member must review the reported work')
    if any(r['entry_id'] == args.id for r in state_data()[1]):
        raise ValueError('This event already has a human review')
    note = text_valid(args.note, 'Review rationale', min_len=15)
    if entry['figma_url'] and not args.confirm_figma_reviewed:
        raise ValueError('Confirm that the actual Figma screen was reviewed using --confirm-figma-reviewed')
    if not args.confirm_evidence_reviewed:
        raise ValueError('Explicitly confirm evidence inspection using --confirm-evidence-reviewed')
    data = {'id': unique('RV'), 'entry_id': args.id, 'reviewed_at_utc': now(),
            'reviewer': reviewer, 'review_note': note, 'review_type': 'human-evidence-inspection',
            'figma_manually_reviewed': bool(args.confirm_figma_reviewed), 'evidence_manually_reviewed': True}
    file = REVIEWS / f'{data["id"]}.json'
    store(file, data)
    commit_record(file, f'docs(handoff): review {args.id}', push=args.push)
    print(f'Human review saved {data["id"]}; this does not substitute for the Hito 1 rubric checkpoint.')
    return 0


def refresh(args: argparse.Namespace) -> int:
    if args.push and harness.git('branch', '--show-current', check=False).stdout.strip() in ('main', 'master', 'develop'):
        raise ValueError('Push shared handoff snapshots via reviewed PR, not a shared branch')
    changes = update_views()
    if args.commit:
        if changes:
            if args.push and harness.git('branch', '--show-current', check=False).stdout.strip() in ('main', 'master', 'develop'):
                raise ValueError('Push shared handoff snapshots via reviewed PR, not directly to a shared branch')
            harness.commit_files(changes, 'docs(handoff): refresh merged progress snapshots', push=args.push)
        else:
            print('Views already up to date: no new commit required.')
    else:
        print('Updated locally: ' + (', '.join(p.name for p in changes) if changes else 'no changes'))
        print('Use --commit [--push] only after integrating teammates’ branches and reviewing conflicts.')
    return 0


def show(_: argparse.Namespace) -> int:
    print(views()['CURRENT_HANDOFF.md'])
    return 0


def check(_: argparse.Namespace) -> int:
    issues = audit()
    if issues:
        for i in issues:
            print('ERROR: ' + i)
        return 1
    print('PASS: handoff records/reviews valid; Figma and task completion still require human verification.')
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='command', required=True)
    p = sub.add_parser('record', help='Record a task update as one immutable, Git-committed entry')
    for opt in ('task-id', 'title', 'summary', 'author'):
        p.add_argument('--'+opt, required=True)
    p.add_argument('--state', choices=STATES, required=True)
    p.add_argument('--agent', choices=('codex', 'claude-code', 'opencode', 'human'), required=True)
    for opt in ('session-id', 'evidence', 'figma-url', 'ai-log', 'next-action', 'blocker', 'decision'):
        p.add_argument('--'+opt, default='')
    p.add_argument('--push', action='store_true')
    p.set_defaults(func=record)
    p = sub.add_parser('verify', help='Independent team member reviews a reported completion')
    p.add_argument('--id', required=True)
    p.add_argument('--reviewer', required=True)
    p.add_argument('--note', required=True)
    p.add_argument('--confirm-figma-reviewed', action='store_true')
    p.add_argument('--confirm-evidence-reviewed', action='store_true')
    p.add_argument('--push', action='store_true')
    p.set_defaults(func=verify)
    p = sub.add_parser('refresh', help='Rebuild shared Markdown snapshots from merged records')
    p.add_argument('--commit', action='store_true')
    p.add_argument('--push', action='store_true')
    p.set_defaults(func=refresh)
    p = sub.add_parser('show', help='Show live handoff summary (not potentially stale checked-in snapshot)')
    p.set_defaults(func=show)
    p = sub.add_parser('check', help='Validate handoff records and reviews')
    p.set_defaults(func=check)
    args = ap.parse_args()
    if getattr(args, 'push', False) and args.command == 'refresh' and not args.commit:
        ap.error('refresh --push requires --commit')
    try:
        return args.func(args)
    except (ValueError, KeyError, OSError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
