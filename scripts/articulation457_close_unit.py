"""Close only an actually inspected scoped457unit; fullspeedAVstaysDirector."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang457-articulation';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle'];unit=s['brief']['work_unit']['id'];mode='cloth' if unit=='flag457' else 'pose';a=json.loads((D/f'c{n}-{mode}-ASSESSMENT.json').read_text());assert a['status']=='PASS_SCOPED_IMAGES' and not a['open_blocking_visible_defects'];B=Bridge(C);runs=B.runs(s)
for run in runs.values():B.qualified(run)
assert len(runs)==len(s['planning_artifacts']['STRATEGIZING']['steps'])
with C.connect() as con:r=rt.snapshot(con,T)
note=a['scope']+' '+a['observation'];passed={'preservation','ownership455','flag455' if mode=='cloth' else 'leader','__worker__'}
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in passed else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='PASS',observation=note)];covered={x['requirement'] for x in obs}
for x in r['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid=f'articulation457-c{n}-scoped-outcome';bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));ev=dict(inspection=bind(D/f'c{n}-{mode}-ASSESSMENT.json'),review=bind(D/f'c{n}-{mode}-review.json'));batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt=f'articulation457-c{n}',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,x in r['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if lookup.get(x['key'])=='PASS' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS',f'articulation457-c{n}-scoped-complete')
print(n,unit,'scoped evidence closed; no DirectorAVor wholeleader approval.')
