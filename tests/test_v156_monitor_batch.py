import importlib.util
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('monitor_batch', Path(__file__).parents[1] / 'scripts/v156_monitor_batch.py')
monitor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(monitor)


class MonitorBatchTest(unittest.TestCase):
    def test_rebound_identity_uses_actual_task_thread(self):
        c = sqlite3.connect(':memory:')
        c.executescript('CREATE TABLE scheduled_tasks(task_id,thread_id,enabled,next_run_at); CREATE TABLE orchestration_v2_projection_runs(thread_id,run_id,status,requested_at,ordinal);')
        c.execute('INSERT INTO scheduled_tasks VALUES(?,?,1,NULL)', (monitor.TASK, 'replacement'))
        c.execute("INSERT INTO orchestration_v2_projection_runs VALUES('replacement','actual','running','2026-12-16T14:00:00Z',1)")
        c.execute("INSERT INTO orchestration_v2_projection_runs VALUES('replacement','future','queued','2026-12-16T15:00:00Z',2)")
        task, run = monitor.identity(c)
        self.assertEqual((task['thread_id'], run['run_id']), ('replacement', 'actual'))
        c.execute("UPDATE orchestration_v2_projection_runs SET status='completed'")
        with self.assertRaises(RuntimeError):
            monitor.identity(c)

    def test_full_sha_and_exact_ref_are_preserved(self):
        notes = {1: dict(id=1, created_at='2026-12-16T14:00:00Z', body='QA rules: qa-agent-skills@v1.5.6\nai-review-sha:' + 'a'*41)}
        self.assertEqual(monitor.reviews_from(notes), [])
        notes[1]['body'] = notes[1]['body'][:-1]
        self.assertEqual(monitor.reviews_from(notes)[0]['reviewed_sha'], 'a'*40)

    def test_eligible_inventory_completes_batch_without_certifying_audit(self):
        import json
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            task = {'thread_id': 'replacement'}
            run = {'run_id': 'actual', 'requested_at': '2026-12-01T00:00:00Z'}
            with patch.object(monitor, 'ROOT', root), patch.object(monitor, 'HOME', root), patch.object(monitor, 'HEARTBEAT', root/'heartbeat.json'), patch.object(monitor, 'identity', return_value=(task, run)), patch.object(monitor, 'collect', return_value={'rows': [], 'matching_v156': 1}), patch.object(monitor.sqlite3, 'connect') as connection:
                connection.return_value.__enter__.return_value.execute.return_value.fetchone.return_value = {'thread_id': 'replacement', 'payload_json': '{}'}
                self.assertEqual(monitor.main(), 0)
            hb = json.loads((root/'heartbeat.json').read_text())
            self.assertEqual(hb['status'], 'completed')
            self.assertTrue(hb['batch_complete'])
            self.assertTrue(hb['adjudication_required'])
            self.assertFalse(hb['audit_complete'])

    def test_scheduled_report_uses_actual_request_timestamp(self):
        import json
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            task = {'thread_id': 'replacement'}
            run = {'run_id': 'scheduled-run', 'requested_at': '2026-12-01T15:26:39.088Z'}
            message = {'id': 'scheduled-message', 'scheduledTaskId': monitor.TASK}
            with patch.object(monitor, 'ROOT', root), patch.object(monitor, 'HOME', root), patch.object(monitor, 'HEARTBEAT', root/'heartbeat.json'), patch.object(monitor, 'identity', return_value=(task, run)), patch.object(monitor, 'collect', return_value={'rows': [], 'matching_v156': 0}), patch.object(monitor.sqlite3, 'connect') as connection:
                connection.return_value.__enter__.return_value.execute.return_value.fetchone.side_effect = [{'thread_id': 'replacement'}, {'payload_json': json.dumps(message)}]
                self.assertEqual(monitor.main(), 0)
            hb = json.loads((root/'heartbeat.json').read_text())
            self.assertTrue(hb['report_path'].endswith('-222639.md'))
            self.assertEqual(hb['scheduled_message_id'], 'scheduled-message')

    def test_failure_persists_terminal_report_and_heartbeat(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with patch.object(monitor, 'ROOT', root), patch.object(monitor, 'HOME', root), patch.object(monitor, 'HEARTBEAT', root/'heartbeat.json'), patch.object(monitor, 'identity', side_effect=RuntimeError('private payload')), patch.object(monitor.sqlite3, 'connect') as connection:
                connection.return_value.__enter__.return_value.execute.return_value.fetchone.return_value = {'thread_id': 'replacement'}
                self.assertEqual(monitor.main(), 1)
            import json
            hb = json.loads((root/'heartbeat.json').read_text())
            self.assertEqual(hb['status'], 'failed')
            self.assertEqual(hb['thread_id'], 'replacement')
            self.assertTrue(hb['batch_complete'])
            self.assertFalse(hb['audit_complete'])
            self.assertTrue(Path(hb['report_path']).is_file())
            self.assertNotIn('private payload', (root/'heartbeat.json').read_text())


if __name__ == '__main__':
    unittest.main()
