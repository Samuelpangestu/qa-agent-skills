"""Read-only remeasurement of the historical v1.5.1 cohort; writes safe metadata to /tmp."""
import json,re,subprocess
from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import urlencode
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3] / 'scripts'))
from review_coverage import measure, timestamp
PIN={501:'2026-12-14T16:27:42.320Z',281:'2026-12-14T16:27:44.890Z'}
EXCLUDED={501:{648,649,650,651,652,653,654},281:{504,505}}

def api(path):
 r=subprocess.run(['glab','api',path,'--hostname','git.inadigital.co.id'],capture_output=True,text=True)
 if r.returncode: raise RuntimeError('read-only API failed: '+path.split('?')[0])
 return json.loads(r.stdout)

def pages(path,query=None):
 result=[]
 for page in range(1,101):
  batch=api(path+'?'+urlencode(dict(query or {},per_page=100,page=page)))
  if not isinstance(batch,list):raise RuntimeError('expected list')
  result+=batch
  if len(batch)<100:return result
 raise RuntimeError('pagination limit reached')

projects=[]
for project,pin in PIN.items():
 base=f'projects/{project}/merge_requests'
 updated=pages(base,dict(scope='all',state='all',updated_after=pin))
 dormant=pages(base,dict(scope='all',state='opened',created_before=pin))
 rows={r['iid']:r for r in updated+dormant}
 normalized=[]
 for iid,mr in sorted(rows.items()):
  if iid in EXCLUDED[project]:continue
  # Lifecycle events prove state at pin rather than treating current-open as past-open.
  events=pages(f'{base}/{iid}/resource_state_events')
  state='opened'
  for event in sorted(events,key=lambda e:e['created_at']):
   if timestamp(event['created_at'])<=timestamp(pin):state=event['state']
  open_at_pin=timestamp(mr['created_at'])<timestamp(pin) and state in ('opened','reopened')
  notes=pages(f'{base}/{iid}/notes')
  summaries=[]
  inline=[]
  unknown_summary=[]
  for note in notes:
   body=note.get('body','')
   ref=re.search(r'QA rules:\s*qa-agent-skills@([^\s(]+)',body)
   marker=re.search(r'<!--\s*ai-review-sha:([0-9a-f]{40})',body)
   if not ref:continue
   if not marker:
    unknown_summary.append(note['id']);continue
   summaries.append(dict(note_id=note['id'],created_at=note['created_at'],reviewed_sha=marker[1],
      rules_ref=ref[1],availability='UNAVAILABLE' if 'UNAVAILABLE' in body else 'AVAILABLE',findings=[]))
  versions=pages(f'{base}/{iid}/versions')
  diff_after_pin=any(timestamp(v['created_at'])>timestamp(pin) for v in versions)
  if project==281 and iid==506:
   discussions=pages(f'{base}/{iid}/discussions')
   for discussion in discussions:
    for note in discussion['notes']:
     if note['id']!=90021:continue
     position=note.get('position',{}).get('head_sha')
     if not position:raise RuntimeError('90021 position missing')
     inline.append(dict(note_id=90021,created_at=note['created_at'],reviewed_sha=position,
      position_head_sha=position,rules_ref='v1.5.1',resolved=note.get('resolved',False),
      findings=[]))
  normalized.append(dict(iid=iid,created_at=mr['created_at'],updated_at=mr['updated_at'],
   open_at_pin=open_at_pin,eligible=True,head_sha=mr['sha'],summaries=summaries,inline=inline,
   diff_after_pin=diff_after_pin,unparsed_summary_note_ids=unknown_summary,
   provenance='paginated read-only MR, notes, versions and state-events API'))
 projects.append(dict(project_id=project,pin_at=pin,discovery=dict(updated_after=pin,
  updated_after_complete=True,all_open_at_pin_complete=True),mrs=normalized))
data=dict(snapshot_at=datetime.now(timezone.utc).isoformat(),target_rules_ref='v1.5.1',projects=projects,
 limits=['Findings omitted: coverage-only metadata collection, no TP/FP re-adjudication',
 'Only historical inline90021 retained; empty inline arrays elsewhere do not claim no inline findings',
 'Unknown older summary markers retained as IDs, not assigned invented reviewed SHAs',
 'Open-at-pin reconstructed from updated-after plus currently-open pre-pin MRs and state events'])
Path('/tmp/v152-coverage-inventory.json').write_text(json.dumps(data,indent=2)+'\n')
result=measure(data)
Path('/tmp/v152-coverage-measured.json').write_text(json.dumps(result,indent=2)+'\n')
for pid,p in result['projects'].items(): print(pid,p['coverage'])
print('combined',result['combined']['coverage'])
