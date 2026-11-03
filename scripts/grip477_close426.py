"""Retain reviewed thumb-up static target; moving performance remains unqualified."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
R=Path.cwd();D=R/'results/grip476-moving';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==426;bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));note='Actual303left/reverse/edge/palm/film inspected. Thumb/index side faces spearhead; actual thumb base→tip+42mm and index→pinky+55mm along shaft. Thumb pulp follows shaft, four-finger enclosure and supported wrist/cuff retained; no obvious reverse hinge or merged thumb in contextual views. Hand-aligned edge camera has inverted screen-up relative to world-up; labelled actual joints/axis reviewed. Static target only, no moving/flag/whole leader/DirectorAVqualification.'
p=D/'STATIC426_REVIEW.json';ev={t:bind(f'.runtime/factory-native/grip476-c426-pose{t}/frame.png') for t in ['L','LB','Edge','Palm','Film']};ev.update(actual=bind('.runtime/factory-native/grip476-c426-thumb/thumb477.json'),native=bind('.runtime/factory-native/grip476-c426-thumb/scene.blend'),axis=bind('results/grip476-moving/HAND_SENSE477.json'),oriented_edge=bind('results/grip476-moving/media/thumb477-edge-oriented.png'));p.write_text(json.dumps(dict(status='STATIC_TARGET_RETAINED',observation=note,evidence=ev,limits=['Thumb-up direction follows Director477; physical grip photograph governs enclosure/opposition, not exact thumb angle.','Image/numeric checks do not prove dynamic contact or full-speed naturalness.','Existing underarm garment opening and broader leader appearance remain unaccepted outside contact scope.']),indent=2)+'\n')
with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in ['leader','grasp_form475','preservation'] else 'NOT_TESTED',observation=note if q['id']!='preservation' else 'Actual frozen/nonthumb/horse/pole/rein and segment replay only.') for q in s['brief']['requirements']];covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status='NOT_TESTED',observation=note));covered.add(v['key'])
eid='grip477-c426-static';evidence=dict(review=bind(str(p.relative_to(R))));batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='426:'+s['fingerprint'],observations=obs,evidence=evidence))]
for i,v in z['interventions'].items():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v:batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='effective' if v['key'] in ['leader','grasp_form475'] else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'UNKNOWN',eid+'-close')
print('426static thumb-up target retained;',C.governance_status(T)['remaining'],'remaining')
