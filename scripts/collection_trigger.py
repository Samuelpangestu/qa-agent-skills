#!/usr/bin/env python3
"""Cron-safe discovery; dry-run never sends or changes state."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from urllib.parse import urlencode

PROJECTS = {501: 'inadigital-web-test-automation-playwright', 281: 'api-test-automation'}

def load(path, kind):
    try:
        value = json.loads(Path(path).read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f'invalid JSON {path}: {exc}') from exc
    if not isinstance(value, kind):
        raise ValueError(f'invalid schema {path}: expected {kind.__name__}')
    return value

def atomic_json(path, value):
    path = Path(path)
    fd, tmp = tempfile.mkstemp(prefix=path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as stream:
            json.dump(value, stream, indent=2, ensure_ascii=False)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def api(endpoint):
    result = subprocess.run(['/opt/homebrew/bin/glab', 'api', endpoint],
        capture_output=True, text=True, timeout=90,
        env=dict(os.environ, HOME='/Users/qainadigital', GITLAB_HOST='git.inadigital.co.id'))
    if result.returncode:
        raise ValueError(f'API failed ({result.returncode}): {endpoint}')
    try:
        return json.loads(result.stdout)
    except ValueError as exc:
        raise ValueError(f'API returned invalid JSON: {endpoint}') from exc

def pages(endpoint):
    result = []
    for page in range(1, 1001):
        data = api(endpoint + ('&' if '?' in endpoint else '?') + f'per_page=100&page={page}')
        if not isinstance(data, list) or any(not isinstance(x, dict) for x in data):
            raise ValueError(f'API returned invalid list: {endpoint}')
        result.extend(data)
        if len(data) < 100:
            return result
    raise ValueError('pagination limit exceeded')

def exclusion(mr):
    if mr['project_id'] == 281 and mr['iid'] == 466:
        return 'protected 281!466'
    title = mr['title'].lower()
    if re.match(r'(fix|chore|feat)\(ci\):', title):
        return 'infra/pin'
    if re.search(r'do not merge|\btest:|\[test\]|deep test|test\(deep-review\)|test\(ai-review\)|dummy|lab acceptance|matrix [abc]', title):
        return 'synthetic test'
    if re.search(r'qa[_-]rules|qa-agent-skills|pin qa|bump qa|qa review rules', title):
        return 'infra/pin'
    return None

def discover(dash, state):
    if not dash:
        raise ValueError('dashboard is empty; refusing to invent watermark')
    collected = set()
    for row in dash:
        key = (row['repo'].split('/')[-1], int(row['mr_number']))
        if key in collected:
            raise ValueError(f'duplicate dashboard entry: {key}')
        collected.add(key)
        datetime.fromisoformat(row['created_at'].replace('Z', '+00:00'))
    if any(not isinstance(k, str) or not isinstance(v, (str, dict)) for k, v in state.items()):
        raise ValueError('invalid state schema')
    watermark = max(row['created_at'] for row in dash)
    new, excluded, seen = [], [], set()
    for pid, name in PROJECTS.items():
        endpoint = f'projects/{pid}/merge_requests?' + urlencode(dict(state='all', created_after=watermark, order_by='created_at', sort='asc'))
        for mr in pages(endpoint):
            key = (name, int(mr['iid']))
            if key in seen:
                continue
            seen.add(key)
            reason = exclusion(mr)
            if reason:
                excluded.append({'pid': pid, 'iid': mr['iid'], 'reason': reason})
            elif key not in collected and f'{name}!{mr["iid"]}' not in state:
                new.append(mr)
    return {'watermark': watermark, 'new': new, 'excluded': excluded,
            'counts': {str(pid): sum(m['project_id'] == pid for m in new) for pid in PROJECTS}}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dashboard', default='/Users/qainadigital/qa-agent-skills/dashboard/data/mr_data.json')
    parser.add_argument('--state', default='/Users/qainadigital/qa_skills_trigger_state.json')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    try:
        with open(args.state + '.lock', 'a') as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                print('WARN trigger already running', file=sys.stderr)
                return 75
            state = load(args.state, dict)
            result = discover(load(args.dashboard, list), state)
            if args.dry_run:
                print(json.dumps(result, ensure_ascii=False))
                return 0
            if not result['new']:
                print(f"tidak ada MR baru (watermark {result['watermark']})")
                return 0
            lines = ['Koleksi putaran 2: MR developer baru (HB freeze; 281!466 dikecualikan).']
            lines += [f"- {m['project_id']}!{m['iid']} {m['title']} {m['web_url']}" for m in result['new']]
            lines += ['Baca AI review dan kutip audit verbatim; Group A hanya dengan bukti output review --self + exit code developer. Append dashboard, branch+PR, commit/push fork; outbox+handoff+inbox. Jangan ubah MR developer atau klaim PASS final.']
            send = subprocess.run(['/Users/qainadigital/.t3/bin/t3', 'thread', 'send', 'mcp:f53ac94d-b64a-4e54-b264-34abd076a8ab', '-'], input='\n'.join(lines), text=True, timeout=90)
            if send.returncode:
                raise ValueError(f'T3 send failed ({send.returncode}); state unchanged')
            for mr in result['new']:
                state[f"{PROJECTS[mr['project_id']]}!{mr['iid']}"] = mr['created_at']
            atomic_json(args.state, state)
            print(f"dispatched {len(result['new'])} MR; counts={result['counts']}")
            return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f'WARN collection trigger failed: {exc}', file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())
