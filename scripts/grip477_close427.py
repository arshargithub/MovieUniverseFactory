"""Preserve complete field diagnosis, no native success or art implied."""
import json,math
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
R=Path.cwd();D=R/'results/grip476-moving';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==427;bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));x=pk.read_json(R,'.runtime/factory-native/grip476-c427-inspectField/field475.json');geo=max(min(r['wrist_bend'],2*math.pi-r['wrist_bend']) for r in x['records'])*180/math.pi;note='427owned-terrain lookup produced all140field records. Max lift6.771mm, added forearm correction33.724deg. Reported max330.058degwrist is quaternion double-cover sign error; shortest-arc worst49.370deg at280. Worker then failed embedded Text256000-byte guard because raw numeric field was oversized. No posed transfer or saved derivative/target proof. Repair metric and bounded lossless numeric serialization without raising original guard, then rerun same source.';p=D/'c427-FAIL.json';p.write_text(json.dumps(dict(status='TECHNICAL_FAILURE',observation=note,actual_field=bind('.runtime/factory-native/grip476-c427-inspectField/field475.json'),worker_error=bind('.runtime/factory-native/grip476-c427-inspectField/stderr.log'),shortest_arc_wrist_degrees=geo,poses_authored=False,artifact_qualified=False),indent=2)+'\n')
with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=k,status='NOT_TESTED',observation=note) for k in z['requirements']];covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status='FAIL' if v['key']=='__worker__' else 'NOT_TESTED',observation=note));covered.add(v['key'])
eid='grip477-c427-field-transport';ev=dict(failure=bind(str(p.relative_to(R))));batch=[dict(id=eid,action='outcome',data=dict(role='technical',attempt='427:'+s['fingerprint'],observations=obs,evidence=ev))]
for i,v in z['interventions'].items():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v:batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='ineffective' if v['key']=='__worker__' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'TECHNICAL_FAILURE',eid+'-close')
D.joinpath('handler427.py.snapshot').write_bytes((R/'src/movie_factory/adapters/blender/nihang_grip475_field.py').read_bytes());print('427closed;',C.governance_status(T)['remaining'],'remaining')
