"""Actual412native leases; preserve prior469work and Director idle interval."""
import json,sqlite3
from pathlib import Path
from datetime import datetime,timezone
from movie_factory.experiment_ledger import Ledger,timestamp
from movie_factory import production_knowledge as pk,experiment_ops as ops
R=Path.cwd();D=R/'results/spear470-continuation';L=Ledger(R/'.runtime/experiment-ops.sqlite3');c=sqlite3.connect('file:.runtime/factory-entry.sqlite3?mode=ro',uri=True);rows=c.execute("SELECT event_id,utc,action FROM events WHERE task=? AND action IN ('job:acquire','job:release') AND event_id LIKE '%spear469-c412-%' ORDER BY seq",('sikh335-supporting-appearance',)).fetchall();jobs={}
for eid,utc,action in rows:
 ident=eid.split(':',1)[1];kind='job_started' if action=='job:acquire' else 'job_completed';entry=jobs.setdefault(ident,dict(id=ident));entry['start' if kind=='job_started' else 'end']=utc;e=dict(event_id='spear470-ops-'+eid,experiment_id='SERIES01-NIHANG',episode_id='spear469',task_id='sikh335-supporting-appearance',run_id=ident,utc=utc,event_type=kind,phase='native',job_id=ident,reason='Actual412canonical lease; includes admission/transport, not pure render or processor usage.',evidence_ref='.runtime/factory-entry.sqlite3#'+eid)
 if kind=='job_completed':
  p=R/'.runtime/factory-native'/ident/'runner-status.json';x=json.loads(p.read_text());e.update(outcome='success' if x.get('ok') else 'failure',worker_elapsed_seconds=x.get('elapsed'));entry['worker_elapsed_seconds']=x.get('elapsed');entry['runner']=dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
 L.append(e)
intervals=[]
for j in jobs.values():
 if 'end' in j:j['lease_elapsed_seconds']=timestamp(j['end'])-timestamp(j['start']);intervals.append((timestamp(j['start']),timestamp(j['end'])))
merged=[]
for a,z in sorted(intervals):
 if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(z,merged[-1][1]))
 else:merged.append((a,z))
x=dict(jobs=list(jobs.values()),completed=len(jobs),continuing=[i for i,j in jobs.items() if 'end' not in j],lease_sum_seconds=sum(j.get('lease_elapsed_seconds',0) for j in jobs.values()),lease_union_seconds=sum(z-a for a,z in merged),worker_observed_sum_seconds=sum(j.get('worker_elapsed_seconds',0) or 0 for j in jobs.values()),rendered_outputs=56,unique_film_frames=35,unique_arm_controls=14,repeat_film_controls=7,scope='412only. Prior411and planning410remain recorded separately. Clock/bootstrap/commit tails and tokens unknown; Director pause excluded only by explicit wait interval.')
(D/'native-job-accounting470.json').write_text(json.dumps(x,indent=2)+'\n');utc=datetime.now(timezone.utc).isoformat()
L.append(dict(event_id='spear470-work-end',experiment_id='SERIES01-NIHANG',episode_id='spear469',task_id='sikh335-supporting-appearance',utc=utc,event_type='work_ended',phase='phase_review',activity_id='spear470-work',reason='Complete412source/image/media review; packaging commit/final-response tail unmeasured. No active native jobs.'))
L.append(dict(event_id='spear470-close',experiment_id='SERIES01-NIHANG',episode_id='spear469',task_id='sikh335-supporting-appearance',utc=utc,event_type='close',phase='phase_review',disposition='YELLOW',technical_outputs=1,director_outputs=1,reason='Exact412opening phase queued for Director AV; no full action or release acceptance.'))
events=L.events();(D/'operating-events.json').write_text(json.dumps([e for e in events if e['episode_id']=='spear469'],indent=2)+'\n');report=ops.build_report(events,'SERIES01-NIHANG');ep=next(e for e in report['episodes'] if e['episode_id']=='spear469');(D/'operating-report.json').write_text(json.dumps(ep,indent=2)+'\n');print({k:v for k,v in x.items() if k not in {'jobs','scope'}})
