"""Close from an explicit actual assessment; never infer art PASS from transport."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
R=Path.cwd();D=R/'results/grip476-moving';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);p=Path(sys.argv[1]).resolve();a=json.loads(p.read_text());assert a['cycle']==s['cycle'];n=s['cycle'];bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));note=a['observation'];outcomes=a.get('requirements',{});effects=a.get('effects',{});ev=dict(assessment=bind(p));eid=f'grip476-c{n}-closure'
with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status=outcomes.get(q['id'],'NOT_TESTED'),observation=note) for q in s['brief']['requirements']];covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status=outcomes.get(v['key'],'NOT_TESTED'),observation=note));covered.add(v['key'])
batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt=f'{n}:'+s['fingerprint'],observations=obs,evidence=ev))]
for i,v in z['interventions'].items():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v:batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=i,outcome_event=eid,result=effects.get(v['key'],'inconclusive'),observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),a['cycle_result'],eid+'-close')
print('Closed',n,a['cycle_result'],'remaining',C.governance_status(T)['remaining'])
