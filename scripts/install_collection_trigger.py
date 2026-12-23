#!/usr/bin/env python3
"""Install validated snapshot and trigger atomically; never edit a running cron script."""
from datetime import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from collection_trigger import atomic_json, load

def main():
    home = Path('/Users/qainadigital')
    root = Path(__file__).resolve().parents[1]
    trigger = home / 'qa_skills_trigger.sh'
    state_path = home / 'qa_skills_trigger_state.json'
    with open(str(state_path) + '.lock', 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        processes = subprocess.check_output(['/bin/ps', '-axo', 'pid=,command='], text=True)
        if any(line.strip().split(None, 1)[-1].startswith(('/bin/bash ' + str(trigger), 'bash ' + str(trigger), '/usr/bin/python3 ' + str(home / 'qa_skills_collection_trigger.py'))) for line in processes.splitlines()):
            raise RuntimeError('cron running; installation refused without changing files')
        state = load(state_path, dict)
        dash = load(root / 'dashboard/data/mr_data.json', list)
        inventory = load(root / 'docs/reports/collection-batch2-24dec2026/inventory.json', list)
        assert inventory and len({(r['repo'], r['mr_number']) for r in dash}) == len(dash)
        backup = home / ('qa_skills_trigger_backup_' + datetime.now().strftime('%Y%m%dT%H%M%S'))
        backup.mkdir(mode=0o700)
        metadata = {}
        for path in (trigger, state_path, home / 'qa-agent-skills/dashboard/data/mr_data.json'):
            shutil.copy2(path, backup / path.name)
            stat = path.stat()
            metadata[str(path)] = {'bytes': stat.st_size, 'mode': oct(stat.st_mode & 0o777),
                'mtime_ns': stat.st_mtime_ns, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
        atomic_json(backup / 'metadata.json', metadata)
        for row in inventory:
            state[f"{row['repo'].split('/')[-1]}!{row['mr_number']}"] = {
                'status': 'collected', 'batch': row['batch'], 'review_url': row['review_url']}
        # All content is staged before replacement; the wrapper is replaced last.
        staged = []
        for source, target, mode in (
            (root / 'scripts/collection_trigger.py', home / 'qa_skills_collection_trigger.py', 0o700),
            (root / 'scripts/qa_skills_trigger.sh', trigger, 0o755)):
            fd, name = tempfile.mkstemp(prefix=target.name + '.', dir=home)
            with os.fdopen(fd, 'wb') as stream:
                stream.write(source.read_bytes())
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(name, mode)
            staged.append((name, target))
        atomic_json(home / 'qa_skills_collection_dashboard.json', dash)
        atomic_json(state_path, state)
        for name, target in staged:
            os.replace(name, target)
        print(json.dumps({'backup': str(backup), 'dashboard_rows': len(dash), 'state_keys': len(state),
            'cron_unchanged': True, 'dirty_checkout_untouched': True}))

if __name__ == '__main__':
    main()
