"""Build reproducible integration-test repositories without copying team activity.

The actual Git repository contains an evolving UX history: AI prompts, error
lessons, checkpoints and milestone state. Those are real project records, not
unit-test fixtures. Integration tests need a clean baseline in a temporary
folder; NEVER delete or reset records in the developer's repository.
"""
from __future__ import annotations

import fnmatch
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def copy_isolated_harness(source: Path, destination: Path) -> None:
    source = source.resolve()

    def exclusions(directory: str, names: list[str]) -> set[str]:
        rel = Path(directory).resolve().relative_to(source).as_posix()
        excluded = {name for name in names if name in ('.git', '__pycache__', '.generated')}
        if rel == 'ai_log/entries':
            excluded.update(name for name in names if fnmatch.fnmatch(name, 'AI-*.md'))
        elif rel == 'learning/entries':
            excluded.update(name for name in names if fnmatch.fnmatch(name, 'ERR-*.json'))
        elif rel == 'handoff/sessions':
            excluded.update(name for name in names if fnmatch.fnmatch(name, 'HO-*.json'))
        elif rel == 'handoff/reviews':
            excluded.update(name for name in names if fnmatch.fnmatch(name, 'RV-*.json'))
        elif rel == 'milestones/hito1':
            excluded.add('checkpoint.json')
        return excluded

    shutil.copytree(source, destination, ignore=exclusions)

    # A test's prerequisites cannot depend on whether the real project has
    # already advanced to Hito 2. Tests explicitly exercise that transition.
    state_file = destination / 'current/milestone.json'
    state = json.loads(state_file.read_text(encoding='utf-8'))
    state['active_milestone'] = 'hito1'
    state['hito1_checkpoint_path'] = None
    state['hito2_activated_at_utc'] = None
    state.pop('hito1_checkpoint_git_commit', None)
    state_file.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    config_file = destination / 'harness.yaml'
    config = config_file.read_text(encoding='utf-8')
    config, count = re.subn(r'(?m)^active_milestone:\s*hito[12]\s*$', 'active_milestone: hito1', config)
    if count != 1:
        raise AssertionError('Test baseline requires one active_milestone setting in harness.yaml')
    config_file.write_text(config, encoding='utf-8')

    # Regenerate the derived instructions from the (now empty) test lesson
    # directory. This avoids a false "out of sync" error if team members have
    # approved new lessons in the real project.
    subprocess.run(
        [sys.executable, '-c', "import sys; sys.path.insert(0, 'tools'); import learning; learning.ensure_synced()"],
        cwd=destination, check=True, capture_output=True, text=True,
    )

    # Live team handoffs, like AI prompts, are not test fixtures. Regenerate the
    # human-readable snapshots from the now-empty test event store.
    subprocess.run(
        [sys.executable, 'tools/handoff.py', 'refresh'],
        cwd=destination, check=True, capture_output=True, text=True,
    )
