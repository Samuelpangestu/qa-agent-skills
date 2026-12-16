"""Persist a live, read-only audit batch for the currently bound scheduled run."""
import hashlib
import json
import os
import pathlib
import re
import sqlite3
import subprocess
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

HOME = pathlib.Path.home()
ROOT = pathlib.Path(os.environ.get('V156_MONITOR_ROOT', HOME / 'qa-agent-skills')).resolve()
TASK = 'scheduled-task:f406bd99-6826-40b7-8bcd-b5a26bb81291'
SHA = '88d67076cf1d167d5e3e045f6e97f9415c18d620'
HEARTBEAT = HOME / '.hermes/watchdog/v151-audit-heartbeat.json'
SINCE = '2026-12-16T11:27:00Z'
PINS = {501: '2026-12-16T06:20:18.201Z', 281: '2026-12-16T06:20:19.978Z'}


def now():
    return datetime.now(timezone.utc).isoformat()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(data, indent=2) + '\n')
    temp.replace(path)


def identity(conn):
    conn.row_factory = sqlite3.Row
    task = dict(conn.execute('SELECT task_id,thread_id,enabled,next_run_at FROM scheduled_tasks WHERE task_id=?', (TASK,)).fetchone())
    row = conn.execute("SELECT run_id,status,requested_at FROM orchestration_v2_projection_runs WHERE thread_id=? AND status='running' ORDER BY ordinal DESC LIMIT 1", (task['thread_id'],)).fetchone()
    if not task['enabled'] or not row or row['status'] != 'running':
        raise RuntimeError('bound run is not running')
    return task, dict(row)


def api(path):
    result = subprocess.run(['glab', 'api', path, '--hostname', 'git.inadigital.co.id'], capture_output=True, text=True, timeout=90)
    if result.returncode:
        raise RuntimeError('live GET failed: ' + path.split('?')[0])
    return json.loads(result.stdout)


def pages(path):
    result = []
    for page in range(1, 101):
        batch = api(path + ('&' if '?' in path else '?') + f'per_page=100&page={page}')
        if not isinstance(batch, list):
            raise RuntimeError('expected paginated list')
        result.extend(batch)
        if len(batch) < 100:
            return result
    raise RuntimeError('pagination limit reached')


def controlled(mr):
    return (mr['source_branch'].startswith(('dummy/', 'chore/pin-qa-rules-'))
            or '[TEST]' in mr['title'] or 'DO NOT MERGE' in mr['title'])


def reviews_from(notes):
    reviews = []
    for note in notes.values():
        body = note.get('body', '')
        ref = re.search(r'QA rules:\s*qa-agent-skills@([^\s(]+)', body)
        sha = re.search(r'ai-review-sha:([0-9a-f]{40})(?![0-9a-fA-F])', body)
        if ref and sha:
            reviews.append(dict(note_id=note['id'], rules_ref=ref[1], reviewed_sha=sha[1],
                                created_at=note['created_at'], available='UNAVAILABLE' not in body,
                                body_sha256=hashlib.sha256(body.encode()).hexdigest()))
    return reviews


def collect():
    rows, excluded, discovery = [], [], []
    for pid, pin in PINS.items():
        opened = pages(f'projects/{pid}/merge_requests?state=opened&scope=all')
        updated = pages(f'projects/{pid}/merge_requests?state=all&scope=all&updated_after={pin}')
        discovery.append(dict(project=pid, open_count=len(opened), updated_after=pin,
                              updated_count=len(updated), recovery_since=SINCE,
                              changed_since_recovery=[m['iid'] for m in updated if m['updated_at'] >= SINCE]))
        candidates = {m['iid']: m for m in opened + updated}
        for iid, mr in candidates.items():
            if (pid, iid) == (281, 466):
                excluded.append(dict(project=pid, iid=iid, reason='protected; no individual requests'))
                continue
            if controlled(mr):
                excluded.append(dict(project=pid, iid=iid, reason='controlled/pin'))
                continue
            base = f'projects/{pid}/merge_requests/{iid}'
            before = api(base)
            notes, discussions = pages(base + '/notes'), pages(base + '/discussions')
            events = pages(base + '/resource_state_events')
            after = api(base)
            allnotes = {n['id']: n for n in notes}
            for discussion in discussions:
                allnotes.update({n['id']: n for n in discussion['notes']})
            reviews = reviews_from(allnotes)
            stable = before['sha'] == after['sha'] and before['state'] == after['state']
            matches = [r for r in reviews if stable and r['rules_ref'] == 'v1.5.6'
                       and r['reviewed_sha'] == after['sha'] and r['available'] and r['created_at'] >= pin]
            historical = [r['note_id'] for r in reviews if r['rules_ref'] == 'v1.5.5'
                          and r['reviewed_sha'] == after['sha'] and r['available']]
            reason = ('head/state moved; stale' if not stable else 'eligible; adjudication required' if matches
                      else 'no available exact-ref/full-current-head post-pin v1.5.6 review')
            rows.append(dict(project=pid, iid=iid, live_head=after['sha'], before_head=before['sha'],
                             state=after['state'], updated_at=after['updated_at'], notes_count=len(notes),
                             discussions_count=len(discussions), lifecycle_events=events, rules_reviews=reviews,
                             eligible=bool(matches), matching_note_ids=[r['note_id'] for r in matches],
                             v155_exact_head_notes=historical, head_recheck_equal=stable, reason=reason,
                             source='live paginated GET MR/notes/discussions/state events/head recheck', observed_at=now()))
    return dict(rows=rows, excluded=excluded, discovery=discovery,
                total_open_developer_mrs=sum(r['state'] == 'opened' for r in rows),
                matching_v156=sum(r['eligible'] for r in rows))


def main():
    started = now()
    stamp = datetime.now(ZoneInfo('Asia/Jakarta')).strftime('%H%M%S')
    report = ROOT / 'docs/outbox' / f'SCORECARD-V156-MONITOR-16DEC2026-{stamp}.md'
    inventory = ROOT / 'docs/reports' / f'v156-monitor-{stamp}.json'
    hb = dict(started_at=started, status='running', thread_id=None, scheduled_task_id=TASK,
              rules_ref='v1.5.6', sha=SHA, batch_complete=False, audit_complete=False)
    data = {}
    try:
        with sqlite3.connect(f'file:{HOME}/.t3/userdata/statev2.sqlite?mode=ro', uri=True) as conn:
            conn.row_factory = sqlite3.Row
            binding = conn.execute('SELECT thread_id FROM scheduled_tasks WHERE task_id=?', (TASK,)).fetchone()
            if binding:
                hb['thread_id'] = binding['thread_id']
            task, run = identity(conn)
            message = conn.execute("SELECT payload_json FROM orchestration_v2_projection_messages WHERE run_id=? AND role='user' ORDER BY created_at LIMIT 1", (run['run_id'],)).fetchone()
            scheduled = json.loads(message['payload_json']) if message else {}
            if scheduled.get('scheduledTaskId') == TASK:
                stamp = datetime.fromisoformat(run['requested_at'].replace('Z', '+00:00')).astimezone(ZoneInfo('Asia/Jakarta')).strftime('%H%M%S')
                report = ROOT / 'docs/outbox' / f'SCORECARD-V156-MONITOR-16DEC2026-{stamp}.md'
                inventory = ROOT / 'docs/reports' / f'v156-monitor-{stamp}.json'
                hb['scheduled_message_id'] = scheduled['id']
        hb.update(thread_id=task['thread_id'], run_id=run['run_id'])
        if datetime.fromisoformat(started) < datetime.fromisoformat(run['requested_at'].replace('Z', '+00:00')):
            raise RuntimeError('start precedes actual run request')
        write_json(HEARTBEAT, hb)
        data.update(task=task, run=run, **collect())
        hb['adjudication_required'] = data['matching_v156'] > 0
        hb['status'] = 'blocked' if any(not r['head_recheck_equal'] for r in data['rows']) else 'completed'
    except Exception as exc:
        hb.update(status='failed', error_type=type(exc).__name__)
        # Never copy provider or CLI payloads containing connection information.
    hb['completed_at'] = now()
    data.update(started_at=started, completed_at=hb['completed_at'], rules_ref='v1.5.6', sha=SHA)
    try:
        write_json(inventory, data)
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text('# v1.5.6 monitoring recovery batch\n\n'
                          + json.dumps(hb, indent=2) + '\n\nInventory: ' + str(inventory)
                          + '\n\n|MR|Current full head|State|Notes/discussions|v1.5.6 eligibility|Reason|\n|---|---|---|---|---|---|\n'
                          + ''.join(f"|{r['project']} !{r['iid']}|{r['live_head']}|{r['state']}|{r['notes_count']}/{r['discussions_count']}|{r['eligible']}|{r['reason']}|\n" for r in data.get('rows', []))
                          + '\nGate scorecard: 0/7 final quality gates proven (0%); precision, detection, severity, missed blockers, coverage and composite unmeasured; availability requires live eligibility. NO-GO. No controlled sample inference.\n'
                          + 'All developer operations GET-only; HB freeze; protected 281!466 skipped. Historical failed automatic runs remain failed.\n')
        hb.update(batch_complete=True, report_path=str(report), report_sha256=hashlib.sha256(report.read_bytes()).hexdigest(), inventory_path=str(inventory))
    except Exception as exc:
        hb.update(status='failed', batch_complete=False, error_type=type(exc).__name__)
    write_json(HEARTBEAT, hb)
    receipt = HOME / '.hermes/orchestrator/mailbox/outbox' / f'v156-monitor-recovery-{stamp}.json'
    write_json(receipt, dict(hb, recipient='Pingu', gates_proven=0, gates_total=7, percent=0,
                             finished='rebind and live inventory batch' if hb['status'] != 'failed' else 'rebind; batch failed',
                             todo='eligible adjudication and final gates', blocker='NO-GO; quality gates unproven'))
    print(json.dumps(dict(hb, receipt=str(receipt))))
    return 0 if hb['status'] == 'completed' else 1


if __name__ == '__main__':
    raise SystemExit(main())
