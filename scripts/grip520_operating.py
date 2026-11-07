"""Actual508job envelopes; no reconstructed Director idle, tokens or pure-render time."""
import json,sqlite3
from pathlib import Path
from movie_factory.experiment_ledger import Ledger,timestamp
from movie_factory import production_knowledge as pk
R=Path.cwd();D=R/'results/grip520-continuation';L=Ledger(R/'.runtime/experiment-ops.sqlite3');c=sqlite3.connect('file:.runtime/factory-entry.sqlite3?mode=ro',uri=True);rows=c.execute("SELECT event_id,utc,action FROM events WHERE task=? AND action IN ('job:acquire','job:release') AND (event_id LIKE '%grip519-%' OR event_id LIKE '%grip520-%') ORDER BY seq",('sikh335-supporting-appearance',)).fetchall();jobs={}
for eid,utc,action in rows:
 ident=eid.split(':',1)[1];kind='job_started' if action=='job:acquire' else 'job_completed';status=R/'.runtime/factory-native'/ident/'runner-status.json';entry=jobs.setdefault(ident,dict(id=ident));entry['start' if kind=='job_started' else 'end']=utc;e=dict(event_id='grip520-ops-'+eid,experiment_id='SERIES01-NIHANG',episode_id='grip519',task_id='sikh335-supporting-appearance',run_id=ident,utc=utc,event_type=kind,phase='native',job_id=ident,job_kind='native',reason='Actual canonical 519/520heavy-job lease, including validation/transport; worker elapsed separately observed, not isolated render time.',evidence_ref='.runtime/factory-entry.sqlite3#'+eid)
 if kind=='job_completed' and status.exists():
  data=json.loads(status.read_text());e.update(outcome='success' if data.get('ok') else 'failure',worker_elapsed_seconds=data.get('elapsed'));entry.update(worker_elapsed_seconds=data.get('elapsed'),exit_code=data.get('exit_code'),runner=dict(path=str(status.relative_to(R)),sha256=pk.file_hash(status)))
 L.append(e)
intervals=[]
for j in jobs.values():
 if 'start' in j and 'end' in j:j['lease_elapsed_seconds']=timestamp(j['end'])-timestamp(j['start']);intervals.append((timestamp(j['start']),timestamp(j['end'])))
merged=[]
for a,z in sorted(intervals):
 if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(z,merged[-1][1]))
 else:merged.append((a,z))
x=dict(jobs=list(jobs.values()),completed=sum('end' in j for j in jobs.values()),continuing=[i for i,j in jobs.items() if 'end' not in j],lease_sum_seconds=sum(j.get('lease_elapsed_seconds',0) for j in jobs.values()),lease_union_seconds=sum(z-a for a,z in merged),worker_observed_sum_seconds=sum(j.get('worker_elapsed_seconds',0) or 0 for j in jobs.values()),scope='Actual519/520jobs only. Initialplanningcapturegap; exact neteffort/tokens UNKNOWN. Canonical leases include review/admission/transport; not pure-render or CPU/GPU utilization. No inferred Director idle.');(D/'native-job-accounting520.json').write_text(json.dumps(x,indent=2)+'\n');print({k:v for k,v in x.items() if k not in {'jobs','scope'}})
