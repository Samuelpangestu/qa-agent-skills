import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('trigger', Path(__file__).parents[1] / 'scripts/collection_trigger.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
spec2 = importlib.util.spec_from_file_location('collector', Path(__file__).parents[1] / 'scripts/collect_batch2.py')
import sys
sys.modules['collection_trigger'] = c
collector = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(collector)

class TriggerTests(unittest.TestCase):
    def test_severity_parser_excludes_metadata_and_rejects_conflicts(self):
        body = '### 🔴 BLOCKER\n> **Status:** 0 code findings\n### 🟡 WARNING\n> **Status:** Tidak ada warning\n### 🟢 SUGGESTION\n<details><summary>Finding</summary></details>\n### MR metadata\n<summary>Metadata only</summary>'
        counts, evidence = collector.parse_review(body)
        self.assertEqual(counts, {'BLOCKER': 0, 'WARNING': 0, 'SUGGESTION': 1})
        self.assertEqual(evidence['SUGGESTION']['method'], 'details')
        with self.assertRaises(ValueError):
            collector.parse_review(body.replace('0 code findings', '1 code findings'))

    def test_paginate_and_fail_closed(self):
        with patch.object(c, 'api', side_effect=[[{}] * 100, [{'iid': 9}]]):
            self.assertEqual(len(c.pages('projects/501/merge_requests')), 101)
        with patch.object(c, 'api', return_value={'message': 'unauthorized'}):
            with self.assertRaises(ValueError):
                c.pages('projects/501/merge_requests')

    def test_dedupe_and_exclusions(self):
        dash = [{'repo': 'qa/' + c.PROJECTS[501], 'mr_number': 1, 'created_at': '2026-12-04T00:00:00Z'}]
        mr = dict(project_id=501, iid=2, title='feat(app): scenario')
        with patch.object(c, 'pages', side_effect=[[mr, mr], []]):
            result = c.discover(dash, {})
            self.assertEqual(result['counts']['501'], 1)
        with patch.object(c, 'pages', side_effect=[[mr], []]):
            self.assertEqual(c.discover(dash, {c.PROJECTS[501] + '!2': 'sent'})['new'], [])
        self.assertEqual(c.exclusion(dict(project_id=281, iid=466, title='developer')), 'protected 281!466')
        self.assertEqual(c.exclusion(dict(project_id=501, iid=717, title='fix(ci): branch')), 'infra/pin')
        with self.assertRaises(ValueError):
            c.discover(dash + dash, {})

    def test_invalid_json_and_send_failure_never_write_state(self):
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory) / 'state.json'
            state.write_text('{}')
            dash = Path(directory) / 'dash.json'
            dash.write_text('')
            args = ['trigger', '--state', str(state), '--dashboard', str(dash)]
            with patch('sys.argv', args), contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(c.main(), 1)
                self.assertIn('WARN', err.getvalue())
            self.assertEqual(state.read_text(), '{}')
            dash.write_text('[]')
            mr = dict(project_id=501, iid=2, title='feat(app): test', web_url='https://example.test', created_at='2026-12-05T00:00:00Z')
            result = {'new': [mr], 'counts': {'501': 1}, 'watermark': '2026-12-04T00:00:00Z'}
            with patch('sys.argv', args), patch.object(c, 'discover', return_value=result), patch.object(c.subprocess, 'run') as run, contextlib.redirect_stderr(io.StringIO()):
                run.return_value.returncode = 1
                self.assertEqual(c.main(), 1)
                self.assertTrue(run.call_args.kwargs['input'])
            self.assertEqual(state.read_text(), '{}')
            c.atomic_json(state, {'a!1': 'sent'})
            self.assertEqual(json.loads(state.read_text()), {'a!1': 'sent'})

if __name__ == '__main__':
    unittest.main()
