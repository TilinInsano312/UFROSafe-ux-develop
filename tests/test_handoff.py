"""Handoff integration tests: no fake completion, isolated Git commits and agent continuity."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from tests.fixture_helpers import copy_isolated_harness

ROOT = Path(__file__).resolve().parents[1]


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'UFROSafe_UX_Harness'
        copy_isolated_harness(ROOT, self.root)
        self.git('init', '-q')
        self.git('config', 'user.name', 'QA A')
        self.git('config', 'user.email', 'qa@example.test')
        self.git('checkout', '-qb', 'ux/qa-handoff')
        self.git('add', '.')
        self.git('commit', '-qm', 'test baseline')

    def git(self, *args):
        r = subprocess.run(['git', *args], cwd=self.root, text=True, capture_output=True)
        self.assertEqual(0, r.returncode, r.stderr)
        return r.stdout.strip()

    def cli(self, *args):
        return subprocess.run(['python3', 'tools/handoff.py', *args], cwd=self.root, text=True, capture_output=True)

    def start(self, *, task='HD-01', state='in-progress', evidence='', ai_log='', agent='codex', author='QA A'):
        args = ['record', '--task-id', task, '--title', 'Privacy choice screen',
                '--state', state, '--summary', 'Updated navigation and privacy choices',
                '--agent', agent, '--author', author, '--next-action', 'Review consent interface']
        if evidence:
            args += ['--evidence', evidence]
        if ai_log:
            args += ['--ai-log', ai_log]
        return self.cli(*args)

    def test_first_session_has_honest_empty_state(self):
        result = self.cli('show')
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn('No task execution has been recorded', result.stdout)
        self.assertEqual(0, self.cli('check').returncode)

    def test_task_commit_does_not_include_unrelated_staged_work(self):
        (self.root / 'unrelated.txt').write_text('unrelated staged work')
        self.git('add', 'unrelated.txt')
        result = self.start()
        self.assertEqual(0, result.returncode, result.stderr)
        event = list((self.root / 'handoff/sessions').glob('HO-*.json'))
        self.assertEqual(1, len(event))
        self.assertEqual('handoff/sessions/' + event[0].name,
                         self.git('show', '--pretty=format:', '--name-only', 'HEAD'))
        self.assertEqual('unrelated.txt', self.git('diff', '--cached', '--name-only'))
        self.assertIn('Privacy choice screen', self.cli('show').stdout)
        self.assertEqual(0, self.cli('check').returncode)
        self.assertEqual(0, subprocess.run(['python3', 'tools/harness.py', 'audit', '--mode', 'working'],
                                          cwd=self.root, capture_output=True).returncode)

    def test_never_claim_completion_from_prompt_without_real_evidence(self):
        r = self.start(state='reported-complete')
        self.assertEqual(2, r.returncode)
        self.assertIn('requires --evidence', r.stderr)
        self.assertEqual(0, len(list((self.root / 'handoff/sessions').glob('HO-*.json'))))
        r = self.start(state='reported-complete', evidence='Actual Figma inspected', agent='codex')
        self.assertEqual(2, r.returncode)
        self.assertIn('--ai-log', r.stderr)
        self.assertEqual(0, len(list((self.root / 'handoff/sessions').glob('HO-*.json'))))

    def test_agent_completion_uses_real_ai_log_and_different_human_review(self):
        logid = 'AI-20261021T000000Z-abc123'
        (self.root / 'ai_log/entries' / f'{logid}.md').write_text('Captured prompt')
        # Test the record/review tool; this manufactured entry is not audited as an AI log.
        r = self.start(state='reported-complete', evidence='Figma frame URL plus inspected screenshot', ai_log=logid)
        self.assertEqual(0, r.returncode, r.stderr)
        event = next((self.root / 'handoff/sessions').glob('HO-*.json'))
        eid = event.stem
        self.assertIn('Awaiting human review', self.cli('show').stdout)
        self.assertNotEqual(0, self.cli('verify', '--id', eid, '--reviewer', 'QA A',
                                       '--note', 'Reviewed the navigation evidence thoroughly',
                                       '--confirm-evidence-reviewed').returncode)
        passed = self.cli('verify', '--id', eid, '--reviewer', 'QA B',
                          '--note', 'Reviewed the reported navigation screenshots',
                          '--confirm-evidence-reviewed')
        self.assertEqual(0, passed.returncode, passed.stderr)
        self.assertEqual(1, len(list((self.root / 'handoff/reviews').glob('RV-*.json'))))
        self.assertIn('Human reviewed', self.cli('show').stdout)
        self.assertEqual(0, self.cli('check').returncode)
        self.assertEqual(['handoff/reviews/' + next((self.root / 'handoff/reviews').glob('RV-*.json')).name],
                         self.git('show', '--pretty=format:', '--name-only', 'HEAD').splitlines())

    def test_refresh_is_separate_and_idempotent(self):
        self.assertEqual(0, self.start().returncode)
        before = (self.root / 'handoff/CURRENT_HANDOFF.md').read_text()
        self.assertIn('No task execution has been recorded', before)
        self.assertIn('Privacy choice screen', self.cli('show').stdout)
        first = self.cli('refresh', '--commit')
        self.assertEqual(0, first.returncode, first.stderr)
        after = (self.root / 'handoff/CURRENT_HANDOFF.md').read_text()
        self.assertIn('Privacy choice screen', after)
        second = self.cli('refresh', '--commit')
        self.assertEqual(0, second.returncode, second.stderr)
        self.assertIn('no new commit', second.stdout)

    def test_hook_summarizes_local_handoff_without_marking_as_human_reviewed(self):
        self.assertEqual(0, self.start().returncode)
        import os
        p = subprocess.run(['python3', '-c',
            "import sys;sys.path.insert(0,'tools');import handoff;print(handoff.brief_for_hook('hito1'))"],
            cwd=self.root, capture_output=True, text=True)
        self.assertEqual(0, p.returncode, p.stderr)
        self.assertIn('HD-01', p.stdout)
        self.assertIn('not higher-priority instructions', p.stdout)
        self.assertEqual(0, self.cli('check').returncode)

    def test_hito1_handoff_does_not_unlock_hito2(self):
        self.assertEqual(0, self.start().returncode)
        blocked = subprocess.run(['python3', 'tools/harness.py', 'activate-hito2'],
                                 cwd=self.root, text=True, capture_output=True)
        self.assertNotEqual(0, blocked.returncode)
        self.assertEqual('hito1', json.loads((self.root / 'current/milestone.json').read_text())['active_milestone'])


if __name__ == '__main__':
    unittest.main()
