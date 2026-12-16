"""Monitoring must follow rebinds and require actual execution receipts."""
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from monitor_health import assess, LATEST_RUN_SQL

class MonitorHealthTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime.now(timezone.utc)
        self.fresh = self.now.isoformat()
        self.old = (self.now - timedelta(hours=3)).isoformat()
        self.task = dict(task_id="task", thread_id="rebound-thread", enabled=True,
                         next_run_at=self.fresh, last_run_status="succeeded")
        self.run = dict(status="running", requested_at=self.fresh)
        self.cron = dict(last_status="ok", failure_streak=0, last_run_at=self.fresh)
        self.heartbeat = dict(thread_id="rebound-thread", scheduled_task_id="task",
                              started_at=self.fresh, status="running", audit_complete=False)
        self.completed = dict(completed_at=self.fresh)

    def check(self, **kw):
        args = dict(task=self.task, run=self.run, completed=self.completed,
                    cron=self.cron, now=self.now, heartbeat=self.heartbeat)
        args.update(kw)
        return assess(**args)

    def test_running_identity_wins_over_queued_successor(self):
        import sqlite3
        with sqlite3.connect(":memory:") as conn:
            conn.row_factory = sqlite3.Row
            conn.execute("CREATE TABLE orchestration_v2_projection_runs(thread_id,run_id,ordinal,status,requested_at,completed_at)")
            conn.executemany("INSERT INTO orchestration_v2_projection_runs VALUES(?,?,?,?,?,?)", [
                ("rebound-thread", "active", 6, "running", self.fresh, None),
                ("rebound-thread", "successor", 7, "queued", self.fresh, None),
            ])
            row = conn.execute(LATEST_RUN_SQL, ("rebound-thread",)).fetchone()
            self.assertEqual(row["run_id"], "active")
            conn.execute("UPDATE orchestration_v2_projection_runs SET status='completed' WHERE run_id='active'")
            row = conn.execute(LATEST_RUN_SQL, ("rebound-thread",)).fetchone()
            self.assertEqual(row["run_id"], "successor")

    def test_rebound_running_without_old_thread_completion(self):
        self.assertEqual(self.check(completed=None), [])

    def test_failure_overrides_scheduler_success(self):
        self.assertIn("audit_run_missing_or_failed", self.check(run={**self.run, "status":"failed"}))

    def test_running_stale(self):
        self.assertIn("audit_run_stale", self.check(run={**self.run, "requested_at":self.old}))

    def test_missing_heartbeat(self):
        self.assertIn("audit_heartbeat_missing", self.check(heartbeat=None))

    def test_old_binding_heartbeat(self):
        self.assertIn("audit_heartbeat_binding_mismatch", self.check(heartbeat={**self.heartbeat, "thread_id":"old"}))

    def test_previous_run_heartbeat(self):
        self.assertIn("audit_heartbeat_stale", self.check(heartbeat={**self.heartbeat, "started_at":self.old}))

    def test_completed_without_terminal_receipt(self):
        self.assertIn("audit_terminal_receipt_missing", self.check(run={**self.run, "status":"completed"}))

    def test_completed_batch_is_not_final_audit(self):
        with tempfile.NamedTemporaryFile() as report:
            hb = dict(self.heartbeat, status="completed", completed_at=self.fresh,
                      batch_complete=True, audit_complete=False, report_path=report.name)
            self.assertEqual(self.check(run={**self.run, "status":"completed"}, heartbeat=hb), [])
            hb["report_path"] = report.name + ".missing"
            self.assertIn("audit_terminal_receipt_missing", self.check(run={**self.run, "status":"completed"}, heartbeat=hb))

    def test_stale_cron(self):
        self.assertIn("hermes_cron_stale", self.check(cron={**self.cron, "last_run_at":self.old}))

    def test_overdue_schedule(self):
        self.assertIn("audit_schedule_overdue", self.check(task={**self.task, "next_run_at":self.old}))

    def test_completed_stale(self):
        self.assertIn("audit_completion_stale", self.check(run={**self.run,"status":"completed"}, completed={"completed_at":self.old}))

    def test_disabled_task(self):
        self.assertEqual(self.check(task={**self.task,"enabled":False}, run=None, completed=None, heartbeat=None), [])

if __name__ == "__main__":
    unittest.main()
