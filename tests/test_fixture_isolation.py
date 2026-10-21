"""Regression: genuine team AI logs must not pollute automated test repos."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.fixture_helpers import copy_isolated_harness

ROOT = Path(__file__).resolve().parents[1]


class FixtureIsolationTests(unittest.TestCase):
    def test_project_activity_is_preserved_but_not_imported_into_test_repo(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            live = base / 'live-team-repo'
            # This represents a real team checkout after several AI messages.
            shutil.copytree(ROOT, live, ignore=shutil.ignore_patterns('.git', '__pycache__', '.generated'))
            log = live / 'ai_log/entries/AI-20261021T021919Z-21523f346dc9.md'
            log.write_text('A real team prompt — must never be deleted by tests.\n', encoding='utf-8')
            lesson = live / 'learning/entries/ERR-20261021T021919Z-21523f346d.json'
            lesson.write_text('team review data — must stay in the live checkout\n', encoding='utf-8')
            task_record = live / 'handoff/sessions/HO-20261021T000000Z-aabbccddeeff.json'
            task_record.write_text('real team handoff should stay in team clone', encoding='utf-8')
            review_record = live / 'handoff/reviews/RV-20261021T000001Z-aabbccddeeff.json'
            review_record.write_text('real team review should stay in team clone', encoding='utf-8')
            checkpoint = live / 'milestones/hito1/checkpoint.json'
            checkpoint.parent.mkdir(parents=True, exist_ok=True)
            checkpoint.write_text('{"state":"human-reviewed-baseline"}', encoding='utf-8')
            state_path = live / 'current/milestone.json'
            state = json.loads(state_path.read_text(encoding='utf-8'))
            state['active_milestone'] = 'hito2'
            state_path.write_text(json.dumps(state), encoding='utf-8')
            config_path = live / 'harness.yaml'
            config_path.write_text(config_path.read_text(encoding='utf-8').replace(
                'active_milestone: hito1', 'active_milestone: hito2'), encoding='utf-8')

            fixture = base / 'test-fixture'
            copy_isolated_harness(live, fixture)
            self.assertTrue(log.is_file(), 'The real AI log is immutable to the fixture builder')
            self.assertTrue(lesson.is_file(), 'The real learning lesson must remain unchanged')
            self.assertTrue(checkpoint.is_file(), 'The real milestone checkpoint must remain')
            self.assertTrue(task_record.is_file(), 'The real team handoff must remain')
            self.assertTrue(review_record.is_file(), 'The real independent review must remain')
            self.assertFalse((fixture / 'ai_log/entries' / log.name).exists())
            self.assertFalse((fixture / 'learning/entries' / lesson.name).exists())
            self.assertFalse((fixture / 'milestones/hito1/checkpoint.json').exists())
            self.assertFalse((fixture / 'handoff/sessions' / task_record.name).exists())
            self.assertFalse((fixture / 'handoff/reviews' / review_record.name).exists())
            self.assertIn('No task execution has been recorded', (fixture / 'handoff/CURRENT_HANDOFF.md').read_text())
            self.assertEqual('hito1', json.loads((fixture / 'current/milestone.json').read_text())['active_milestone'])
            self.assertIn('active_milestone: hito1', (fixture / 'harness.yaml').read_text())
            self.assertIn('No lessons have been approved yet',
                          (fixture / 'learning/APPROVED_RULES.md').read_text())


if __name__ == '__main__':
    unittest.main()
