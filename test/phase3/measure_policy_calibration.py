"""Paired static replay. External audit snapshots are read-only, never copied."""
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
BASE = '7be5a219013ecaa1753c141b1c30e473e7013874'


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def measure(evidence, target, guard_path=None):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        hashes = {}
        for name in ('review', 'severity_table', 'consumer_output'):
            relative = f'scripts/{name}.py'
            source = ((ROOT / relative).read_text() if target == 'working-tree' else
                      subprocess.check_output(['git', 'show', f'{target}:{relative}'], cwd=ROOT, text=True))
            (folder / f'{name}.py').write_text(source)
            hashes[name] = hashlib.sha256(source.encode()).hexdigest()
        sys.path.insert(0, tmp)
        severity = module('severity_table', folder / 'severity_table.py')
        detector = module('review', folder / 'review.py')
        contract = module('consumer_output', folder / 'consumer_output.py')
        guard = SimpleNamespace(strip_ungrounded_recommendations=lambda text, _: (text, []),
                                ungrounded_suggestion_reason=lambda *args: None)
        if guard_path:
            guard = module('replay_core_guard', guard_path)
        ledger = json.loads((ROOT / 'docs/reports/v152-negative-adjudication.json').read_text())
        paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', '471e2c2',
                                         'test/phase2/negative'], cwd=ROOT, text=True).splitlines()
        paths += [f'tests/{name}.spec.ts' for name in ('clean-batch-1', 'clean-batch-2', 'clean-batch-3', 'clean-test-no-violations')]
        historical = {}
        for path in paths:
            historical[path] = [{'rule': f.rule_id, 'severity': f.severity,
                                 'line': int(f.location.rsplit(':', 1)[1])}
                                for f in detector.review_file(str(ROOT / path))
                                if f.location.rsplit(':', 1)[-1].isdigit()]
        matches = Counter()
        for row in ledger['alerts']:
            if {k: row[k] for k in ('rule', 'severity', 'line')} in historical[row['file']]:
                matches[row['rule']] += 1
        manifest = json.loads((ROOT / 'docs/reports/v156-dummy-manifest.json').read_text())
        controlled = []
        clean = []
        rules = ('R10-URL', 'R23', 'R28', 'R27')
        for item in manifest:
            if item['kind'] != 'positive':
                for file in item['files']:
                    fixture = folder / file['file_path']
                    fixture.parent.mkdir(parents=True, exist_ok=True)
                    fixture.write_text(file['content'])
                    content = file['content']
                    _, inline = contract.normalize('', [], [(file['file_path'], content, set(range(1, len(content.splitlines()) + 1)))], detector, severity, guard)
                    clean.append({'project': item['project'], 'findings': len(detector.review_file(str(fixture))),
                                  'normalizer_findings': len(inline), 'sha256': hashlib.sha256(content.encode()).hexdigest()})
                continue
            for file, rule in zip(item['files'][:4], rules):
                fixture = folder / file['file_path']
                fixture.parent.mkdir(parents=True, exist_ok=True)
                fixture.write_text(file['content'])
                findings = detector.review_file(str(fixture))
                content = file['content']
                _, inline = contract.normalize('', [], [(file['file_path'], content, set(range(1, len(content.splitlines()) + 1)))], detector, severity, guard)
                controlled.append({'project': item['project'], 'rule': rule,
                                   'detected': any(f.rule_id == rule for f in findings),
                                   'normalizer_detected': any(f['rule_id'] == rule for f in inline),
                                   'sha256': hashlib.sha256(content.encode()).hexdigest()})
        # Replay the completed !685 summary against the same complete added files.
        audit = evidence / 'docs/reports/mr685-629e308a'
        notes = json.loads((audit / 'notes.json').read_text())
        summary = next(n['body'] for n in notes if n['id'] == 91025)
        sources = []
        patch = (audit / 'diff.patch').read_text()
        # These are wholly added files; reject changed/deleted-line patches.
        chunks = re.split(r'^--- ', patch, flags=re.M)[1:]
        for chunk in chunks:
            lines = chunk.splitlines()
            path = lines[0]
            if not re.fullmatch(r'@@ -0,0 \+1,\d+ @@', lines[1]):
                raise ValueError('Expected wholly added file')
            content = '\n'.join(line[1:] for line in lines[2:] if line.startswith('+')) + '\n'
            sources.append((path, content, set(range(1, len(content.splitlines()) + 1))))
        if len(sources) != 2:
            raise ValueError('Expected two complete added files')
        normalized, inline = contract.normalize(summary, [], sources, detector, severity, guard)
        blocks = contract.finding_blocks(normalized)
        counts = {level: len(items) for level, items in blocks.items()}
        snapshot = evidence / 'docs/reports/mr678-23aa605c'
        old_ledger = json.loads((snapshot / 'finding-ledger.json').read_text())
        findings = {rule: set() for rule in ('R28', 'R29')}
        for file in sorted((snapshot / 'head').rglob('*.ts')):
            relative = file.relative_to(snapshot / 'head').as_posix()
            for rule, function in (('R28', detector.check_assertion_without_message),
                                   ('R29', detector.check_duplicate_test_steps)):
                findings[rule].update(f.location for f in function(file.read_text(), relative))
        return {'target': target, 'module_sha256': hashes,
                'historical': {'files': len(paths), 'files_with_findings': sum(bool(v) for v in historical.values()),
                               'counts': dict(Counter(f['rule'] for rows in historical.values() for f in rows)),
                               'adjudicated_anchor_matches': dict(matches), 'scans': historical},
                'controlled': {'detected': sum(row['detected'] for row in controlled),
                               'expected': len(controlled), 'normalizer_detected': sum(row['normalizer_detected'] for row in controlled), 'rows': controlled, 'clean_controls': clean},
                'mr685_local_summary_replay': {'counts': counts, 'inline_rule_counts': dict(Counter(f.get('rule_id') for f in inline)),
                                             'sources_sha256': {p: hashlib.sha256(c.encode()).hexdigest() for p,c,_ in sources}},
                'mr678_audited_anchor_matches': {rule: sum(row['rule'].split(' / ')[0] == rule and row['location'] in locations
                                                         for row in old_ledger) for rule, locations in findings.items()}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--baseline', default=BASE)
    parser.add_argument('--guard-path', type=Path)
    parser.add_argument('--evidence-root', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = {stage: measure(args.evidence_root, target, args.guard_path) for stage, target in (('baseline', args.baseline), ('changed', 'working-tree'))}
    if args.guard_path:
        result['guard'] = {'path': str(args.guard_path), 'sha256': hashlib.sha256(args.guard_path.read_bytes()).hexdigest(), 'scope': 'local read-only import, no live core attestation'}
    result['limits'] = ['Local static and captured-output replay only; no consumer jobs or organic post-fix observation',
                        'No model execution; prompt efficacy unmeasured',
                        'Controlled 8-target replay does not establish live 8/8 consumer detection',
                        'Historical R4 WARNINGs are compared at their original severity; inspect changed scans for corrected SUGGESTION anchors',
                        'Source snapshots external/read-only; only hashes and counts published']
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    for stage in ('baseline', 'changed'):
        print(stage, json.dumps({k:v for k,v in result[stage].items() if k not in ('module_sha256', 'historical')}))
        print(stage, 'historical', {k:v for k,v in result[stage]['historical'].items() if k != 'scans'})
