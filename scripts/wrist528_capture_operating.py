"""Capture canonical job-lease intervals, explicitly not exact render-only time."""
import json,sqlite3
from pathlib import Path
from movie_factory.experiment_ledger import Ledger
from movie_factory import production_knowledge as p
R=Path.cwd();D=R/'results/wrist528';ledger=Ledger(R/'.runtime/experiment-ops.sqlite3')
with sqlite3.connect('file:'+str(R/'.runtime/factory-entry.sqlite3')+'?mode=ro',uri=True) as c:
 rows=c.execute("SELECT event_id,utc FROM events WHERE task=? AND (event_id LIKE 'native-acquire:wrist528-%' OR event_id LIKE 'native-release:wrist528-%') ORDER BY seq",('sikh335-supporting-appearance',)).fetchall()
 intervals={}
 for ident,utc in rows:
  action,job=ident.split(':',1);intervals.setdefault(job,{})['start' if action=='native-acquire' else 'end']=utc
 paired={k:v for k,v in intervals.items() if set(v)=={'start','end'}}
 open_intervals={k:v for k,v in intervals.items() if set(v)!={'start','end'}}
 active=c.execute('SELECT COUNT(*) FROM heavy_job').fetchone()[0]
record=dict(scope='Canonical heavy-worker lease timestamps; includes admission/startup/save/reopen overhead, not exact render-only time. Runner elapsed is separately observed. No token estimates.',paired=paired,unpaired=open_intervals,active_heavy_leases=active)
q=D/'OPERATING_NATIVE_LEASES528.json';q.write_text(json.dumps(record,indent=2)+'\n');binding=dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
for job,t in paired.items():
 status=R/'.runtime/factory-native'/job/'runner-status.json';extra={}
 if status.exists():
  j=json.loads(status.read_text());extra=dict(runner_elapsed_seconds=j.get('elapsed'),runner_evidence=dict(path=str(status.relative_to(R)),sha256=p.file_hash(status)))
 for suffix,kind,key in [('start','job_started','start'),('end','job_completed','end')]:
  ledger.append(dict(event_id='standing528-lease-'+job+'-'+suffix,experiment_id='SERIES01-NIHANG',episode_id='grip519',utc=t[key],event_type=kind,phase='native_heavy_job_lease',job_id=job,task_id='sikh335-supporting-appearance',evidence_ref=binding,measurement='Canonical lease interval; not pure renderer or CPU core time.',**extra))
print('Captured',len(paired),'actual native lease intervals; unpaired',len(open_intervals),'active',active)
