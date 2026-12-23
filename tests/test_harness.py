"""Test the committed prompt workflow in an isolated temporary Git repository."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from tests.fixture_helpers import copy_isolated_harness

ROOT = Path(__file__).resolve().parents[1]


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'UFROSafe_UX_Harness'
        copy_isolated_harness(ROOT, self.root)
        self.git('init', '-q')
        self.git('config', 'user.name', 'QA Tester')
        self.git('config', 'user.email', 'qa@example.test')
        self.git('add', '.')
        self.git('commit', '-qm', 'test initial harness')

    def git(self, *args):
        return subprocess.run(['git', *args], cwd=self.root, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout.strip()

    def cli(self, *args):
        return subprocess.run(['python3', 'tools/harness.py', *args], cwd=self.root,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def record(self, prompt='Make an HD privacy-choice screen for the UFROSafe app.'):
        f = Path(self.tmp.name) / 'prompt.txt'
        f.write_text(prompt, encoding='utf-8')
        return self.cli('prompt', '--artifact', 'A01 / Privacy', '--tool', 'Agent',
                        '--author', 'QA Tester', '--prompt-file', str(f))

    def test_initial_state_and_audit(self):
        r = self.cli('audit', '--mode', 'working')
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertIn('hito1', self.cli('status').stdout)
        self.assertNotIn('checkpoint.json', self.git('ls-files', 'milestones/hito1/checkpoint.json'))

    def test_design_constraints_require_sections_and_agent_links(self):
        design = self.root / 'design/DESIGN_CONSTRAINTS.md'
        original = design.read_text(encoding='utf-8')
        self.assertEqual(0, self.cli('audit', '--mode', 'working').returncode)
        design.write_text(original.replace('## Prohibited patterns', '## Missing prohibited section'), encoding='utf-8')
        result = self.cli('audit', '--mode', 'working')
        self.assertNotEqual(0, result.returncode)
        self.assertIn('Missing design constraints section', result.stdout)
        design.write_text(original, encoding='utf-8')
        agents = self.root / 'CLAUDE.md'
        agents.write_text(agents.read_text().replace('design/DESIGN_CONSTRAINTS.md', 'unlinked-rule-file.md'))
        result = self.cli('audit', '--mode', 'working')
        self.assertNotEqual(0, result.returncode)
        self.assertIn('CLAUDE.md must explicitly require reading', result.stdout)

    def test_prompt_is_one_commit_and_keeps_other_staged_changes(self):
        (self.root / 'notes.txt').write_text('Unrelated staged change')
        self.git('add', 'notes.txt')
        r = self.record()
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        log_files = list((self.root / 'ai_log/entries').glob('AI-*.md'))
        self.assertEqual(1, len(log_files))
        self.assertIn('Draft', log_files[0].read_text())
        self.assertEqual([f'ai_log/entries/{log_files[0].name}'],
                         [x for x in self.git('show', '--pretty=format:', '--name-only', 'HEAD').splitlines() if x])
        self.assertEqual('notes.txt', self.git('diff', '--cached', '--name-only'))
        self.assertEqual(0, self.cli('audit', '--mode', 'working').returncode)
        self.assertNotEqual(0, self.cli('audit', '--mode', 'release').returncode)

    def test_review_requires_human_decisions_then_commits(self):
        self.assertEqual(0, self.record('Use TODO labels in sample screenshot mock text.').returncode)
        entry = next((self.root / 'ai_log/entries').glob('AI-*.md'))
        failed = self.cli('review-log', '--id', entry.stem)
        self.assertNotEqual(0, failed.returncode)
        self.assertIn('Draft', entry.read_text())
        text = entry.read_text().replace('TODO', 'Reviewed rationale').replace('PENDING', 'Accepted')
        # In this test the original exact prompt is preserved even when its text includes TODO.
        text = text.replace('Use Reviewed rationale labels in sample', 'Use TODO labels in sample')
        text = text.replace('- [ ]', '- [x]')
        entry.write_text(text)
        reviewed = self.cli('review-log', '--id', entry.stem)
        self.assertEqual(0, reviewed.returncode, reviewed.stdout + reviewed.stderr)
        self.assertIn('**Review state:** Reviewed', entry.read_text())
        self.assertIn('docs(ai-log): review', self.git('log', '-1', '--format=%s'))
        self.assertEqual(0, self.cli('audit', '--mode', 'working').returncode)

    def test_hito2_activates_without_checkpoint(self):
        active = self.cli('activate-hito2')
        self.assertEqual(0, active.returncode, active.stdout + active.stderr)
        self.assertEqual('hito2', json.loads((self.root / 'current/milestone.json').read_text())['active_milestone'])
        self.assertEqual(0, self.cli('audit', '--mode', 'working').returncode)

    def test_human_checkpoint_enables_hito2(self):
        gate_path = self.root / 'rubric/HITO1_GATE.json'
        gate = json.loads(gate_path.read_text())
        for k in gate['checks']:
            gate['checks'][k]['status'] = 'reviewed'
            gate['checks'][k]['evidence'] = 'Human inspected this in actual source Figma/repository.'
        gate_path.write_text(json.dumps(gate))
        self.git('add', 'rubric/HITO1_GATE.json')
        self.git('commit', '-qm', 'test evidence input')
        self.assertEqual(0, self.cli('audit', '--mode', 'release').returncode)
        cp = self.cli('checkpoint-hito1', '--reviewer', 'Reviewer',
                      '--figma-url', 'https://www.figma.com/design/TESTCASE',
                      '--confirm-figma-reviewed', '--confirm-rubric-reviewed')
        self.assertEqual(0, cp.returncode, cp.stdout + cp.stderr)
        self.assertTrue((self.root / 'milestones/hito1/checkpoint.json').exists())
        active = self.cli('activate-hito2')
        self.assertEqual(0, active.returncode, active.stdout + active.stderr)
        self.assertEqual('hito2', json.loads((self.root / 'current/milestone.json').read_text())['active_milestone'])
        file = Path(self.tmp.name) / 'ai.txt'
        file.write_text('Iterate on AI uncertainty UI')
        r = self.cli('prompt', '--artifact', 'H2 / AI suggestion', '--tool', 'Agent',
                     '--author', 'QA', '--purpose', 'hito2-ai-feature-design', '--prompt-file', str(file))
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertEqual(0, self.cli('audit', '--mode', 'working').returncode)

    def test_hito1_rejects_ai_purpose_outside_hd_interface(self):
        file = Path(self.tmp.name) / 'p.txt'
        file.write_text('Create a UX Persona')
        r = self.cli('prompt', '--artifact', 'Persona', '--tool', 'Agent',
                     '--author', 'QA', '--purpose', 'hito2-ai-feature-design', '--prompt-file', str(file))
        self.assertNotEqual(0, r.returncode)
        self.assertFalse(list((self.root / 'ai_log/entries').glob('AI-*.md')))


if __name__ == '__main__':
    unittest.main()
