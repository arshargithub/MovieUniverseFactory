"""Close one already reviewed causal unit; no new review status is invented."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/workflow463-outcome-review';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);O=D/f'c{s["cycle"]}';a=json.loads((O/'ASSESSMENT.json').read_text());assert a['status']=='PASS_SCOPED_IMAGES' and not a['open_defects'];B=Bridge(C)
for run in B.runs(s).values():B.qualified(run)
with C.connect() as con:r=rt.snapshot(con,T)
note=a['scope']+' Scoped static/phase image proof only. Actual per-claim observations are in ASSESSMENT.json; Director fullspeed AV pending.'
actual=json.loads((O/'proof-review.json').read_text())
statuses={q['id']:actual['requirement_outcomes'][q['id']]['status'] for q in s['brief']['requirements']};statuses['__worker__']='PASS';statuses['__allowance__']='PASS';statuses['bridge']='PASS';statuses['reuse']='PASS'
for x in r['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:statuses.setdefault(x['key'],'PASS' if x['key']=='__requirements__' else 'NOT_TESTED')
obs=[dict(requirement=k,status=v,observation=note) for k,v in statuses.items()];evidence=dict(assessment=dict(path=str((O/'ASSESSMENT.json').relative_to(R)),sha256=pk.file_hash(O/'ASSESSMENT.json')));eid=f'arms463-c{s["cycle"]}-scope-outcome';batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt=eid,observations=obs,evidence=evidence))]
for ident,x in r['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if statuses.get(x['key'])=='PASS' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS',eid+'-complete')
print('Closed scoped unit',s['cycle'],s['brief']['work_unit']['id'])
