"""Observed native leases and startup limits; no invented net effort or idle."""
import json,sqlite3
from pathlib import Path
from movie_factory.experiment_ledger import Ledger,timestamp
from movie_factory import production_knowledge as pk
R=Path.cwd();D=R/'results/spear471-side-drop/recovery1';L=Ledger(R/'.runtime/experiment-ops.sqlite3');c=sqlite3.connect('file:.runtime/factory-entry.sqlite3?mode=ro',uri=True)
rows=c.execute("SELECT event_id,utc,action FROM events WHERE task=? AND action IN ('job:acquire','job:release') AND (event_id LIKE '%spear471-c413-%' OR event_id LIKE '%spear473-%') ORDER BY seq",('sikh335-supporting-appearance',)).fetchall();jobs={}
for eid,utc,action in rows:
 ident=eid.split(':',1)[1];j=jobs.setdefault(ident,dict(id=ident));j['start' if action=='job:acquire' else 'end']=utc
for ident,j in jobs.items():
 p=R/'.runtime/factory-native'/ident/'runner-status.json'
 if p.exists():
  x=json.loads(p.read_text());j.update(worker_elapsed_seconds=x.get('elapsed'),outcome='success' if x.get('ok') else 'failure',runner=dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p)))
 else:j.update(worker_elapsed_seconds=None,outcome='interrupted_transport',evidence='CANCELLED_RENDER.json')
 if 'end' in j:j['lease_seconds']=timestamp(j['end'])-timestamp(j['start'])
start=min(j['start'] for j in jobs.values());last=max(j.get('end',j['start']) for j in jobs.values());base=dict(experiment_id='SERIES01-NIHANG',episode_id='spear471',task_id='sikh335-supporting-appearance',phase='native',reason='Observed canonical job leases only; initial planning, Director waits, commit tails and exact tokens/net effort unknown.')
L.append(dict(base,event_id='spear473-ops-start',event_type='start',utc=start,evidence_ref='.runtime/factory-entry.sqlite3'))
for ident,j in jobs.items():
 L.append(dict(base,event_id='spear473-ops-start-'+ident,event_type='job_started',utc=j['start'],job_id=ident,run_id=ident))
 if 'end' in j:L.append(dict(base,event_id='spear473-ops-end-'+ident,event_type='job_completed',utc=j['end'],job_id=ident,run_id=ident,outcome=j['outcome'],worker_elapsed_seconds=j['worker_elapsed_seconds']))
intervals=sorted((timestamp(j['start']),timestamp(j['end'])) for j in jobs.values() if 'end' in j);merged=[]
for a,b in intervals:
 if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(b,merged[-1][1]))
 else:merged.append((a,b))
x=dict(jobs=list(jobs.values()),lease_sum_seconds=sum(j.get('lease_seconds',0) for j in jobs.values()),lease_union_seconds=sum(b-a for a,b in merged),worker_observed_sum_seconds=sum(j['worker_elapsed_seconds'] or 0 for j in jobs.values()),continuing=[k for k,j in jobs.items() if 'end' not in j],unknown_worker_jobs=[k for k,j in jobs.items() if j['worker_elapsed_seconds'] is None],scope=base['reason'],cycles=dict(first=413,last=416,original_max=420,scoped470remaining=0,allocated_remaining=3,new_scope_exception_pending=True),startup=dict(explicit473=3,used=1,retained_total=5,unused_expired_on_departure_from413=2),new_spending=0,provider_calls=0,net_work_seconds=None,token_usage=None,director_idle_seconds=None)
(D/'OPERATING.json').write_text(json.dumps(x,indent=2)+'\n');L.append(dict(base,event_id='spear473-ops-close',event_type='close',utc=last,disposition='RED',reason='416static progress retained but wrist rejection blocks motion. Await new scoped exception; no production acceptance.'))
(D/'OPERATING_EVENTS.json').write_text(json.dumps([e for e in L.events() if e['episode_id']=='spear471'],indent=2)+'\n');print({k:v for k,v in x.items() if k not in ['jobs','scope']})
