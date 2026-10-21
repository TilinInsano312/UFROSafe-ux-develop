"""Exercise real hook stdin/stdout JSON and Git commits with local fake remote."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PromptHookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)
        self.repo = self.path / 'UFROSafe_UX_Harness'
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns('.git', '__pycache__', '.generated'))
        self.git('init', '-q')
        self.git('config', 'user.name', 'Test Team Member')
        self.git('config', 'user.email', 'test@example.test')
        self.git('add', '.')
        self.git('commit', '-qm', 'Initial harness')
        self.git('switch', '-qc', 'ux/test-member')
        self.remote = self.path / 'remote.git'
        subprocess.run(['git', 'init', '--bare', '-q', str(self.remote)], check=True)
        self.git('remote', 'add', 'origin', str(self.remote))
        self.git('push', '-u', 'origin', 'HEAD')

    def git(self, *args):
        c = subprocess.run(['git', *args], cwd=self.repo, text=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if c.returncode:
            raise RuntimeError(c.stderr)
        return c.stdout.strip()

    def hook(self, client='codex', prompt='Make UFROSafe HD privacy choice.', turn='turn-1', env=None):
        payload = dict(session_id='session-1', cwd=str(self.repo), hook_event_name='UserPromptSubmit',
                       prompt=prompt)
        if client == 'codex':
            payload['turn_id'] = turn
        merged = os.environ.copy()
        if env:
            merged.update(env)
        cp = subprocess.run([sys.executable, 'tools/prompt_hook.py', '--client', client],
                            cwd=self.repo, text=True, input=json.dumps(payload),
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=merged)
        self.assertEqual(0, cp.returncode, cp.stderr)
        return json.loads(cp.stdout)

    def entries(self):
        return list((self.repo / 'ai_log' / 'entries').glob('AI-*.md'))

    def test_codex_hook_creates_exact_log_commit_and_push(self):
        prompt = 'Diseña HD de UFROSafe\n- botón principal: "Reportar casi accidente"\n- no agregar login\n'
        (self.repo / 'other.txt').write_text('must remain staged')
        self.git('add', 'other.txt')
        output = self.hook(prompt=prompt)
        self.assertIn('push OK', output['hookSpecificOutput']['additionalContext'])
        files = self.entries()
        self.assertEqual(1, len(files))
        self.assertIn(prompt.rstrip('\n'), files[0].read_text())
        self.assertIn('**Tool/model:** codex', files[0].read_text())
        self.assertIn('**Purpose:** pending-classification', files[0].read_text())
        commit_files = [x for x in self.git('show', '--pretty=format:', '--name-only', 'HEAD').splitlines() if x]
        self.assertEqual([f'ai_log/entries/{files[0].name}'], commit_files)
        self.assertEqual('other.txt', self.git('diff', '--cached', '--name-only'))
        self.assertEqual(self.git('rev-parse', 'HEAD'), self.git('rev-parse', 'origin/ux/test-member'))
        audit = subprocess.run([sys.executable, 'tools/harness.py', 'audit', '--mode', 'working'],
                               cwd=self.repo, text=True, capture_output=True)
        self.assertEqual(0, audit.returncode, audit.stdout + audit.stderr)

    def test_codex_duplicate_turn_is_not_logged_twice(self):
        first = self.hook()
        second = self.hook()
        self.assertEqual(1, len(self.entries()))
        self.assertIn('Already recorded', second['hookSpecificOutput']['additionalContext'])

    def test_claude_code_prompt_events_create_individual_entries(self):
        a = self.hook(client='claude-code', prompt='Design HD confirmation state')
        b = self.hook(client='claude-code', prompt='Revise contrast in HD confirmation state')
        self.assertEqual(2, len(self.entries()))
        self.assertIn('push OK', a['hookSpecificOutput']['additionalContext'])
        self.assertIn('push OK', b['hookSpecificOutput']['additionalContext'])
        self.assertTrue(all('**Tool/model:** claude-code' in p.read_text() for p in self.entries()))

    def test_hook_injects_current_design_constraints_and_records_revision(self):
        import hashlib
        rules_file = self.repo / 'design/DESIGN_CONSTRAINTS.md'
        first_revision = hashlib.sha256(rules_file.read_bytes()).hexdigest()[:16]
        out1 = self.hook(prompt='Iterate reporting HD screen')
        context1 = out1['hookSpecificOutput']['additionalContext']
        self.assertIn('MANDATORY UFROSafe DESIGN CONSTRAINTS', context1)
        self.assertIn('## Prohibited patterns', context1)
        self.assertIn(first_revision, context1)
        rules = rules_file.read_text(encoding='utf-8')
        rules_file.write_text(rules.replace('## Prohibited patterns',
            '## Prohibited patterns\n\n- For the privacy choice, never use unlabeled controls.'))
        self.git('add', 'design/DESIGN_CONSTRAINTS.md')
        self.git('commit', '-qm', 'Approve updated team UX rules')
        second_revision = hashlib.sha256(rules_file.read_bytes()).hexdigest()[:16]
        out2 = self.hook(client='claude-code', prompt='Iterate privacy HD screen with updated rule')
        context2 = out2['hookSpecificOutput']['additionalContext']
        self.assertNotEqual(first_revision, second_revision)
        self.assertIn('never use unlabeled controls', context2)
        self.assertIn(second_revision, context2)
        entries = sorted(self.entries())
        self.assertEqual(2, len(entries))
        self.assertIn(f'**Design constraints revision:** {first_revision}', entries[0].read_text())
        self.assertIn(f'**Design constraints revision:** {second_revision}', entries[1].read_text())

    def test_missing_design_rules_blocks_agent_before_log(self):
        (self.repo / 'design/DESIGN_CONSTRAINTS.md').unlink()
        result = self.hook()
        self.assertEqual('block', result['decision'])
        self.assertIn('mandatory design constraints', result['reason'])
        self.assertEqual([], self.entries())

    def test_sensitive_prompt_is_blocked_without_logging(self):
        output = self.hook(prompt='My token sk-' + 'x' * 25)
        self.assertEqual('block', output['decision'])
        self.assertEqual(0, len(self.entries()))

    def test_failed_push_is_not_claimed_successful(self):
        self.git('remote', 'remove', 'origin')
        output = self.hook()
        self.assertIn('LOCAL ONLY', output['hookSpecificOutput']['additionalContext'])
        self.assertEqual(1, len(self.entries()))

    def test_human_triage_avoids_fake_ux_decisions(self):
        self.hook(prompt='What Git branch is active?')
        entry = self.entries()[0]
        cp = subprocess.run([sys.executable, 'tools/harness.py', 'triage-nonartifact',
                             '--id', entry.stem, '--reason',
                             'Only asked for the Git branch; no interface or UX artifact was produced.'],
                            cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(0, cp.returncode, cp.stdout + cp.stderr)
        self.assertIn('**Purpose:** non-artifact-interaction', entry.read_text())
        self.assertIn('**Review state:** Reviewed', entry.read_text())
        working = subprocess.run([sys.executable, 'tools/harness.py', 'audit', '--mode', 'working'],
                                 cwd=self.repo, text=True, capture_output=True)
        self.assertEqual(0, working.returncode, working.stdout + working.stderr)

    def test_release_gate_rejects_unclassified_prompt(self):
        self.hook()
        r = subprocess.run([sys.executable, 'tools/harness.py', 'audit', '--mode', 'release'],
                           cwd=self.repo, text=True, capture_output=True)
        self.assertNotEqual(0, r.returncode)
        self.assertIn('pending-classification', r.stdout)


if __name__ == '__main__':
    unittest.main()
