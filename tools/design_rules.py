#!/usr/bin/env python3
"""Check and expose UFROSafe team-approved design constraints (stdlib only).

Structural checks cannot determine whether an actual Figma frame is compliant.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONSTRAINTS = ROOT / 'design' / 'DESIGN_CONSTRAINTS.md'
HEADINGS = (
    '## Mandatory visual direction',
    '## Interaction and information hierarchy',
    '## Design patterns and UX laws',
    '## Accessibility and language',
    '## Prohibited patterns',
    '## Evidence and acceptance checks',
)
REFERENCE_FILES = (
    'design/DESIGN_SYSTEM_RULES.md',
    'design/UX_LAWS_AND_HEURISTICS.md',
    'design/SCREEN_ACCEPTANCE_CRITERIA.md',
    'references/REFERENCE_BOARD.md',
)
AGENT_FILES = ('AGENTS.md', 'CLAUDE.md', 'design/FIGMA_AGENT_PROMPT.md')


def audit_design_rules() -> list[str]:
    issues: list[str] = []
    try:
        content = CONSTRAINTS.read_text(encoding='utf-8')
    except OSError as exc:
        return [f'Design constraints unavailable: {exc}']
    if len(content) > 20_000:
        issues.append('Design constraints file exceeds 20,000 characters; keep it focused and split supporting details into linked documents')
    for i, heading in enumerate(HEADINGS):
        if heading not in content:
            issues.append('Missing design constraints section: ' + heading)
            continue
        segment = content.split(heading, 1)[1]
        if i + 1 < len(HEADINGS):
            segment = segment.split('## ', 1)[0]
        if not re.search(r'(?m)^\s*-\s+\S', segment):
            issues.append('No actionable checklist rule in ' + heading)
    for path in REFERENCE_FILES:
        if not (ROOT / path).is_file():
            issues.append('Missing linked UX rule or reference: ' + path)
    for path in AGENT_FILES:
        agent = ROOT / path
        if not agent.is_file():
            issues.append('Missing agent entrypoint: ' + path)
        elif 'design/DESIGN_CONSTRAINTS.md' not in agent.read_text(encoding='utf-8'):
            issues.append(f'{path} must explicitly require reading design/DESIGN_CONSTRAINTS.md')
    return issues


def load_for_hook() -> tuple[str, str]:
    """Fail closed when mandatory rules are unavailable/inconsistent."""
    issues = audit_design_rules()
    if issues:
        raise ValueError('; '.join(issues))
    raw = CONSTRAINTS.read_bytes()
    return raw.decode('utf-8'), hashlib.sha256(raw).hexdigest()[:16]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('check', 'revision', 'show'))
    args = parser.parse_args()
    issues = audit_design_rules()
    if issues:
        for issue in issues:
            print('ERROR: ' + issue)
        return 1
    content, revision = load_for_hook()
    if args.command == 'check':
        print('PASS: design instructions structurally valid; Figma review still required')
    elif args.command == 'revision':
        print(revision)
    else:
        print(content)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
