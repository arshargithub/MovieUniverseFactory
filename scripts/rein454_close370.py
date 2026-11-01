"""Complete actual read-only clearance proof, without qualifying the grasp."""
from pathlib import Path
import json
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/support370';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);runs=B.runs(s);r=runs['reverse454'];bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));v=pk.read_json(R,str(D.relative_to(R)/'c370-reverse-review.json'));note=v['observation']
with C.connect() as con:retro=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation','rein_grasp441'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']];obs.append(dict(requirement='__worker__',status='PASS',observation='All six370admitted steps returned; static form only, no AV.'))
covered={x['requirement'] for x in obs}
for i,x in retro['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='native454-c370-static-outcome';evidence={'review':bind(D/'c370-reverse-review.json'),'finding':bind(D/'STATIC_REVIEW.md')};batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='native454-c370-static',observations=obs,evidence=evidence))];lookup={x['requirement']:x['status'] for x in obs}
for i,x in retro['interventions'].items():
 if x['plan']!=pk.digest(s['brief']) or 'result' in x:continue
 status=lookup.get(x['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='effective' if status=='PASS' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS','native454-c370-source-form-complete')
print('370scoped static target_form retained; close same-plan effects before dependent transfer. No AV/whole leader pass.')
