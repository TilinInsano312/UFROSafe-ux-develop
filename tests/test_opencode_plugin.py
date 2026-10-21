"""OpenCode plugin bridge integration: tests actual JS event -> Python -> Git commit/push."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NODE = shutil.which('node')

@unittest.skipUnless(NODE, 'Node.js needed for simulated OpenCode plugin test; live OpenCode smoke test is still required')
class OpenCodePluginTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / 'UFROSafe_UX_Harness'
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns('.git', '__pycache__', '.generated'))
        self.git('init', '-q')
        self.git('config', 'user.name', 'OpenCode Member')
        self.git('config', 'user.email', 'opencode@example.test')
        self.git('add', '.')
        self.git('commit', '-qm', 'Initial harness')
        self.git('switch', '-qc', 'ux/member-opencode')
        self.remote = Path(self.tmp.name) / 'remote.git'
        subprocess.run(['git', 'init', '--bare', '-q', str(self.remote)], check=True)
        self.git('remote', 'add', 'origin', str(self.remote))
        self.git('push', '-u', 'origin', 'HEAD')

    def git(self, *args):
        proc = subprocess.run(['git', *args], cwd=self.repo, text=True, capture_output=True)
        if proc.returncode:
            raise RuntimeError(proc.stderr)
        return proc.stdout.strip()

    def opencode_message(self, text, message_id='msg-1', expected_ok=True):
        snippet = '''
import {pathToFileURL} from 'node:url';
const module = await import(pathToFileURL(process.argv[1]).href);
const output = { message: {id:process.argv[2]}, parts:[{type:"text",text:process.argv[3]}]};
try {
 await (await module.UFROSafePromptLog())["chat.message"]({sessionID:"session-1",messageID:process.argv[2]}, output);
 process.stdout.write(JSON.stringify({ok:true,parts:output.parts}));
} catch(error) {
 process.stdout.write(JSON.stringify({ok:false,error:String(error)}));
}
'''
        p = subprocess.run([NODE, '--input-type=module', '-e', snippet,
                            str(self.repo / '.opencode/plugins/ufrosafe-auto-log.js'),
                            message_id, text], cwd=self.repo, text=True, capture_output=True,
                           timeout=80, env=dict(os.environ, UX_HARNESS_PYTHON=os.environ.get('PYTHON', 'python3')))
        self.assertEqual(0, p.returncode, p.stdout + '\n' + p.stderr)
        obj=json.loads(p.stdout)
        self.assertEqual(expected_ok, obj['ok'], str(obj))
        return obj

    def entries(self):
        return list((self.repo/'ai_log/entries').glob('AI-*.md'))

    def test_prompt_commit_push_and_original_exact_text(self):
        prompt='Diseña UFROSafe pantalla HD\nSin tarjetas genéricas; explica privacidad.'
        (self.repo/'unrelated.txt').write_text('staged work')
        self.git('add','unrelated.txt')
        result=self.opencode_message(prompt)
        self.assertEqual(2,len(result['parts']))
        self.assertEqual(prompt,result['parts'][0]['text'])
        self.assertIn('push OK', result['parts'][1]['text'])
        self.assertIn('MANDATORY UFROSafe DESIGN CONSTRAINTS', result['parts'][1]['text'])
        entries=self.entries()
        self.assertEqual(1,len(entries))
        source=entries[0].read_text()
        self.assertIn(prompt,source)
        self.assertIn('**Tool/model:** opencode',source)
        self.assertIn('**Design constraints revision:**',source)
        self.assertEqual('unrelated.txt',self.git('diff','--cached','--name-only'))
        self.assertEqual([f'ai_log/entries/{entries[0].name}'], self.git('show','--pretty=format:','--name-only','HEAD').splitlines())
        self.assertEqual(self.git('rev-parse','HEAD'),self.git('rev-parse','origin/ux/member-opencode'))

    def test_repeated_message_id_is_deduplicated(self):
        self.opencode_message('HD pantalla seguimiento')
        obj=self.opencode_message('HD pantalla seguimiento')
        self.assertEqual(1,len(self.entries()))
        self.assertIn('Already recorded',obj['parts'][-1]['text'])

    def test_sensitive_prompt_fails_closed(self):
        obj=self.opencode_message('My key is sk-'+'a'*25, expected_ok=False)
        self.assertIn('credential',obj['error'])
        self.assertEqual(0,len(self.entries()))

    def test_missing_rules_fails_closed(self):
        (self.repo/'design/DESIGN_CONSTRAINTS.md').unlink()
        obj=self.opencode_message('HD ekran', expected_ok=False)
        self.assertIn('design constraints',obj['error'])
        self.assertEqual(0,len(self.entries()))

if __name__=='__main__': unittest.main()
