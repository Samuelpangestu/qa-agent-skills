#!/usr/bin/env python3
"""Append captured reviews, preserving original rows and verbatim audit lines.

Input is a local snapshot captured via authenticated glab API, not fabricated data.
"""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
from collection_trigger import atomic_json, load

def parse_review(body):
    counts, evidence = {}, {}
    for severity in ('BLOCKER', 'WARNING', 'SUGGESTION'):
        match = re.search(r'^### [^\n]*\b' + severity + r'\b[^\n]*\n(.*?)(?=^### |\Z)', body, re.M | re.S)
        if not match:
            raise ValueError(f'missing severity section: {severity}')
        section = match.group(1)
        details = len(re.findall(r'<summary>', section))
        status = re.search(r'^> \*\*Status:\*\* (.+)', section, re.M)
        if status:
            text = status.group(1)
            if re.search(r'Tidak ada|no (?:blocker|warning|suggestion)', text, re.I):
                count = 0
            else:
                number = re.search(r'\b(\d+)\b', text)
                if not number:
                    raise ValueError(f'unrecognized severity status: {text}')
                count = int(number.group(1))
            if count != details:
                raise ValueError(f'header/detail mismatch {severity}: {count}/{details}')
        elif details:
            count = details
        else:
            raise ValueError(f'no measurable status/details: {severity}')
        counts[severity] = count
        evidence[severity] = {'status_verbatim': status.group(0) if status else None,
            'detail_count': details, 'method': 'header+details' if status else 'details'}
    return counts, evidence

def collect(snapshot):
    mr, notes = snapshot['mr'], snapshot['notes']
    reviews = [n for n in notes if not n['system'] and '<!-- ai-mr-review:' in n['body'] and '## 🤖 AI Code Review' in n['body']]
    if not reviews:
        raise ValueError(f'no AI review: {mr["web_url"]}')
    note = max(reviews, key=lambda n: n['updated_at'])
    body = note['body']
    counts, evidence = parse_review(body)
    audit = next((line for line in body.splitlines() if line.startswith('QA rules: ')), None)
    version = re.search(r'qa-agent-skills@([^\s]+)', audit) if audit else None
    texts = [mr.get('description') or ''] + [n['body'] for n in notes if not n['system'] and n['author']['username'] == mr['author']['username']]
    # Never infer self-review from ordinary execution screenshots / Speed Check.
    mentions = [t for t in texts if re.search(r'review.{0,15}--self', t, re.I)]
    if mentions:
        raise ValueError(f'self-review evidence requires human inspection: {mr["web_url"]}')
    created = datetime.fromisoformat(mr['created_at'].replace('Z', '+00:00'))
    merged = datetime.fromisoformat(mr['merged_at'].replace('Z', '+00:00')) if mr.get('merged_at') else None
    sha = re.search(r'<!-- ai-review-sha:([0-9a-f]+) -->', body)
    return dict(mr_number=mr['iid'], repo='qa/' + mr['references']['full'].split('!')[0].split('/')[-1],
        platform='gitlab', created_at=mr['created_at'], merged_at=mr.get('merged_at'),
        author=mr['author']['username'], blockers=counts['BLOCKER'], warnings=counts['WARNING'],
        suggestions=counts['SUGGESTION'], total_findings=sum(counts.values()),
        time_to_resolve_hours=(merged-created).total_seconds()/3600 if merged else None,
        rules_violated=sorted(set(re.findall(r'\b(?:QA-[A-Z]+-\d+|R\d+(?:-[A-Z]+)?)\b', '\n'.join(re.findall(r'<summary>(.*?)</summary>', body, re.S))))),
        mr_url=mr['web_url'], rules_version=version.group(1) if version else 'unknown',
        rules_available=False if audit and 'UNAVAILABLE' in audit else (True if audit else None),
        review_date=note['updated_at'], review_note_id=note['id'],
        review_url=mr['web_url'] + '#note_' + str(note['id']),
        audit_verbatim=audit, review_body_sha256=hashlib.sha256(body.encode()).hexdigest(),
        reviewed_sha=sha.group(1) if sha else None, captured_head_sha=mr['sha'],
        review_matches_captured_head=(sha.group(1) == mr['sha']) if sha else None,
        group='B', group_evidence='No developer-posted review --self output and exit code in captured MR description/author discussion.',
        batch='2026-12-24-batch2', severity_evidence=evidence,
        metric_scope='Reported AI severity sections; not adjudicated TP/FP; inline duplicates excluded; metadata outside severity sections excluded.')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshots', required=True)
    parser.add_argument('--dashboard', required=True)
    parser.add_argument('--inventory', required=True)
    args = parser.parse_args()
    dash = load(args.dashboard, list)
    keys = {(r['repo'], r['mr_number']) for r in dash}
    if len(keys) != len(dash):
        raise ValueError('existing dashboard duplicates')
    rows = [collect(load(p, dict)) for p in sorted(Path(args.snapshots).glob('*.json'))]
    rows.sort(key=lambda r: (r['created_at'], r['repo'], r['mr_number']))
    rows = [r for r in rows if (r['repo'], r['mr_number']) not in keys]
    if len({(r['repo'], r['mr_number']) for r in rows}) != len(rows):
        raise ValueError('new row duplicates')
    atomic_json(args.inventory, rows)
    atomic_json(args.dashboard, dash + rows)
    print(json.dumps({'before': len(dash), 'appended': len(rows), 'after': len(dash)+len(rows),
        'blockers': sum(r['blockers'] for r in rows), 'warnings': sum(r['warnings'] for r in rows),
        'suggestions': sum(r['suggestions'] for r in rows), 'group_a': 0, 'group_b': len(rows)}))

if __name__ == '__main__':
    main()
