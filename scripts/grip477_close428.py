"""Retain reviewed thumb-up static target; moving performance remains unqualified."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
R=Path.cwd();D=R/'results/grip476-moving';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==428;bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));note='Actual thirteen phase images252..391 inspected in L/reverse/film. Thumb remains spearhead-side, fingers enclose pole and wrist is supported at sampled poses; all140native contact/preservation checks and original tied flag refresh pass mechanically. Opening carry is inherited too high/forward relative to reference450/471; source tilt at rear/hoist also requires separate performance review. Retain successful contact form, do not pass integrated leader performance. Existing underarm garment opening is outside scope and unaccepted. No full-speed AV qualification.'
p=D/'MOVING428_REVIEW.json';ev={v:bind(f'results/grip476-moving/media/c428-{v}-phases.jpg') for v in ['L','LB','Film']};ev.update(actual=bind('.runtime/factory-native/grip476-c428-transferField/field475.json'),cloth=bind('.runtime/factory-native/grip476-c428-transferField/field475-cloth.json'),native=bind('.runtime/factory-native/grip476-c428-transferField/scene.blend'));p.write_text(json.dumps(dict(status='CONTACT_RETAINED_PERFORMANCE_NOT_PASSED',observation=note,evidence=ev,remaining=['Opening carry and slow side drop vs reference','Permission hoist pole/body coordination','Full-speed DirectorAVpending']),indent=2)+'\n')
with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='FAIL' if q['id']=='leader' else 'PASS' if q['id'] in ['grasp_form475','preservation'] else 'NOT_TESTED',observation=note if q['id']!='preservation' else 'Actual frozen/nonthumb/horse/pole/rein and segment replay only.') for q in s['brief']['requirements']];covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status='NOT_TESTED',observation=note));covered.add(v['key'])
eid='grip477-c428-moving';evidence=dict(review=bind(str(p.relative_to(R))));batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='428:'+s['fingerprint'],observations=obs,evidence=evidence))]
for i,v in z['interventions'].items():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v:batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='effective' if v['key']=='grasp_form475' else 'ineffective' if v['key']=='leader' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'UNKNOWN',eid+'-close')
print('428contact retained, performance not passed;',C.governance_status(T)['remaining'],'remaining')
