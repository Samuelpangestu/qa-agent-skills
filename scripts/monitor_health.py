"""Record QA audit monitor health without a model, credentials, or dispatch."""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

HOME = Path.home()
TASK = "scheduled-task:f406bd99-6826-40b7-8bcd-b5a26bb81291"
HEARTBEAT = HOME / ".hermes/watchdog/v151-audit-heartbeat.json"
OUT = HOME / ".hermes/watchdog/v151-monitor-health.json"



LATEST_RUN_SQL = """SELECT run_id,ordinal,status,requested_at,completed_at
    FROM orchestration_v2_projection_runs WHERE thread_id=?
    ORDER BY CASE WHEN status='running' THEN 0 ELSE 1 END, ordinal DESC LIMIT 1"""


def age_minutes(value, now):
    return (now - datetime.fromisoformat(value.replace("Z", "+00:00"))).total_seconds() / 60


def assess(task, run, completed, cron, now, heartbeat=None):
    issues = []
    if task["enabled"]:
        if run is None or run["status"] in {"failed", "interrupted", "cancelled"}:
            issues.append("audit_run_missing_or_failed")
        # A live rebound run may have no completion yet; do not read its old thread.
        active = run and run["status"] in {"preparing", "queued", "starting", "running", "waiting"}
        if active and age_minutes(run["requested_at"], now) > 90:
            issues.append("audit_run_stale")
        if not active and (completed is None or age_minutes(completed["completed_at"], now) > 90):
            issues.append("audit_completion_stale")
        if not heartbeat:
            issues.append("audit_heartbeat_missing")
        elif (heartbeat.get("thread_id") != task["thread_id"]
              or heartbeat.get("scheduled_task_id") != task["task_id"]):
            issues.append("audit_heartbeat_binding_mismatch")
        elif run:
            started = heartbeat.get("started_at")
            if not started or age_minutes(started, now) > age_minutes(run["requested_at"], now):
                issues.append("audit_heartbeat_stale")
            elif run["status"] == "completed":
                if (heartbeat.get("status") != "completed"
                        or not heartbeat.get("completed_at")
                        or heartbeat.get("batch_complete") is not True
                        or type(heartbeat.get("audit_complete")) is not bool
                        or not heartbeat.get("report_path")
                        or not Path(heartbeat["report_path"]).is_file()):
                    issues.append("audit_terminal_receipt_missing")
            elif active and heartbeat.get("status") not in {"running", "completed"}:
                issues.append("audit_heartbeat_failed")
        if task["next_run_at"] and age_minutes(task["next_run_at"], now) > 15:
            issues.append("audit_schedule_overdue")
    if cron.get("last_status") != "ok" or cron.get("failure_streak", 0):
        issues.append("hermes_cron_failed")
    if not cron.get("last_run_at") or age_minutes(cron["last_run_at"], now) > 15:
        issues.append("hermes_cron_stale")
    return issues


def main():
    now = datetime.now(timezone.utc)
    report = {"checked_at": now.isoformat(), "task_id": TASK, "thread_id": None,
              "dispatch": False, "database_read_only": True}
    try:
        with sqlite3.connect(f"file:{HOME}/.t3/userdata/statev2.sqlite?mode=ro", uri=True, timeout=5) as conn:
            conn.row_factory = sqlite3.Row
            task = dict(conn.execute("SELECT task_id,enabled,thread_id,next_run_at,last_run_at,last_run_status,run_count FROM scheduled_tasks WHERE task_id=?", (TASK,)).fetchone())
            row = conn.execute(LATEST_RUN_SQL, (task["thread_id"],)).fetchone()
            run = dict(row) if row else None
            row = conn.execute("SELECT run_id,ordinal,completed_at FROM orchestration_v2_projection_runs WHERE thread_id=? AND status='completed' ORDER BY ordinal DESC LIMIT 1", (task["thread_id"],)).fetchone()
            completed = dict(row) if row else None
        heartbeat = json.loads(HEARTBEAT.read_text()) if HEARTBEAT.exists() else None
        jobs = json.loads((HOME / ".hermes/cron/jobs.json").read_text())["jobs"]
        job = next(j for j in jobs if j["id"] == "cb12a2a6502d")
        cron = {k: job.get(k) for k in ("id", "last_status", "last_run_at", "next_run_at", "failure_streak")}
        report.update(thread_id=task["thread_id"], task=task, actual_run=run, last_completed_run=completed, hermes_cron=cron,
                      heartbeat=heartbeat, issues=assess(task, run, completed, cron, now, heartbeat))
    except Exception as exc:
        # Do not copy error payloads that might contain connection information.
        report.update(issues=["health_check_failed"], error_type=type(exc).__name__)
    report["status"] = "degraded" if report["issues"] else "healthy"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text(json.dumps(report, indent=2) + "\n")
    tmp.replace(OUT)
    stamp = now.strftime("%Y-%m-%d_%H%M%SUTC")
    receipt = HOME / f".hermes/orchestrator/mailbox/outbox/{stamp}-v151-monitor-health.md"
    receipt.write_text(f"# QA audit monitoring health\n\nChecked: {now.isoformat()}\nStatus: {report['status']}\nIssues: {', '.join(report['issues']) or 'none'}\nActual run: {report.get('actual_run')}\nState: {OUT}\nNo model, no dispatch, no scorecard adjudication.\n")
    print(f"QA audit monitor: {report['status']}; issues={report['issues']}; state={OUT}; report={receipt}")
    return report


if __name__ == "__main__":
    main()
