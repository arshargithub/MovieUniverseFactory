"""Import actual bridge lease boundaries; no inferred Director idle or tokens."""
import json,sqlite3
from pathlib import Path
from movie_factory.experiment_ledger import Ledger,timestamp
from movie_factory import production_knowledge as pk
R=Path.cwd();D=R/'results/nihang454-native-resume';L=Ledger(R/'.runtime/experiment-ops.sqlite3');c=sqlite3.connect('file:.runtime/factory-entry.sqlite3?mode=ro',uri=True)
rows=c.execute("SELECT event_id,utc,action FROM events WHERE task=? AND action IN ('job:acquire','job:release') AND (event_id LIKE '%454%' OR event_id LIKE '%leader429-c367-right_target441%') ORDER BY seq",('sikh335-supporting-appearance',)).fetchall();jobs={}
for eid,utc,action in rows:
 ident=eid.split(':',1)[1];kind='job_started' if action=='job:acquire' else 'job_completed';p=R/'.runtime/factory-native'/ident;status=p/'runner-status.json';entry=jobs.setdefault(ident,dict(id=ident));entry['start' if kind=='job_started' else 'end']=utc
 e=dict(event_id='native454-ops-'+eid,experiment_id='SERIES01-NIHANG',episode_id='native454',task_id='sikh335-supporting-appearance',run_id=ident,utc=utc,event_type=kind,phase='native',job_id=ident,job_kind='native',reason='Actual canonical heavy-job lease envelope; includes validation/transport, not isolated render time.',evidence_ref='.runtime/factory-entry.sqlite3#'+eid)
 if kind=='job_completed' and status.exists():
  s=json.loads(status.read_text());e.update(outcome='success' if s.get('ok') else 'failure',worker_elapsed_seconds=s.get('elapsed'));entry.update(worker_elapsed_seconds=s.get('elapsed'),exit_code=s.get('exit_code'),runner=dict(path=str(status.relative_to(R)),sha256=pk.file_hash(status)))
 L.append(e)
intervals=[]
for e in jobs.values():
 if 'start' in e and 'end' in e:e['lease_elapsed_seconds']=timestamp(e['end'])-timestamp(e['start']);intervals.append((timestamp(e['start']),timestamp(e['end'])))
merged=[]
for a,z in sorted(intervals):
 if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(merged[-1][1],z))
 else:merged.append((a,z))
summary=dict(jobs=list(jobs.values()),completed=sum('end' in e for e in jobs.values()),continuing=[i for i,e in jobs.items() if 'end' not in e],lease_sum_seconds=sum(e.get('lease_elapsed_seconds',0) for e in jobs.values()),lease_union_seconds=sum(z-a for a,z in merged),worker_observed_sum_seconds=sum(e.get('worker_elapsed_seconds',0) or 0 for e in jobs.values()),scope='Actual454named jobs plus explicitly inherited initial367failed launch; bridge envelope and separately observed worker elapsed; not pure rendering/CPU. No token estimate. Initial bootstrap and startup-approval Director wait capture incomplete; exact net assistant time UNKNOWN.')
(D/'native-job-accounting454.json').write_text(json.dumps(summary,indent=2)+'\n');print({k:v for k,v in summary.items() if k not in {'jobs','scope'}})
