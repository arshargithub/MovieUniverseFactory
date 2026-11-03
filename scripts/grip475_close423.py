"""Record observed static contact progress, not motion or production approval."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
R=Path.cwd();D=R/'results/grip475-enclosing';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==423
bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p))
note='Actual303left, reverse, edge, palm and film images inspected: four curled fingers enclose the shaft, thumb opposes across index instead of pointing outward, with supported wrist and retained low forearm torsion/sleeve. This is a credible static target for moving transfer only. No natural-performance/flag/full leader/Director AV pass.'
ev={tag:bind(f'.runtime/factory-native/grip475-c423-pose{tag}/frame.png') for tag in ['L','LB','Edge','Palm','Film']};ev.update(native=bind('.runtime/factory-native/grip475-c423-thumb/scene.blend'),actual_contact=bind('.runtime/factory-native/grip475-c423-thumb/thumb475.json'),reference=bind('results/grip474-low-arm/references/hojoundo-grip.png'),anatomy=bind('results/grip475-enclosing/ANATOMICAL_FRAME.json'))
p=D/'STATIC423_REVIEW.json';p.write_text(json.dumps(dict(status='STATIC_TARGET_RETAINED',observation=note,evidence=ev,claims=dict(enclosure='PASS static',thumb_opposition='PASS static actual images; skin gap not self-volume proof',wrist_support='PASS static actual context and edge',moving_grip='NOT_RUN',full_leader='NOT_QUALIFIED',director_av='PENDING'),remaining_failures=['Moving transfer not tested','Current flag not refreshed','Inherited underarm garment opening and whole leader clothes/face/tack outside contact unit']),indent=2)+'\n');ev={'review':bind(str(p.relative_to(R)))}
with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in ['leader','preservation'] else 'NOT_TESTED',observation=note if q['id']=='leader' else 'Exact frozen native replay only, no whole character acceptance' if q['id']=='preservation' else 'Static target only') for q in s['brief']['requirements']];eid='grip475-c423-static-outcome';covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status='NOT_TESTED',observation=note));covered.add(v['key'])
batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='423:'+s['fingerprint'],observations=obs,evidence=ev))]
for i,v in z['interventions'].items():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v:batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='effective' if v['key']=='leader' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'UNKNOWN',eid+'-close')
print('423static target retained, moving goal unqualified; remaining',C.governance_status(T)['remaining'])
