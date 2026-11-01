"""Complete actual read-only clearance proof, without qualifying the grasp."""
from pathlib import Path
import json
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/clearance369';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);runs=B.runs(s);r=runs['reverse454'];bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));ev={**r['artifacts'],'finding':bind(D/'GEOMETRY_FINDING.json')};note='Read-only diagnosis complete: actual reverse333image confirms hand/chest merge; closed-manifold horse/three agreeing rays locate4929of6462hand vertices more than3mminside at333, deepest62.32mm. Other five sampled poses show zero deep-inside points. Primitive controls pass and original hand matrices remain unchanged within1e-5. Current right grasp is NOT production-qualified. Preserve improved local fist; next coupled support shift must remove apex overlap without changing left spear/horse/tail/camera.'
v=dict(verdict='PASS',observation=note,comparison='Actual reverse333 and front arm/colour/exposed views, evaluated mesh query and source-preservation comparison; diagnosis only, not corrected form/motion.',open_defects=[],evidence=ev,run_digest=pk.digest(r),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Confirmed fixed-wrist collision cause; no artistic progress/target_form awarded.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id'] in {'preservation','hand_clearance454'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,'reverse454',v);(D/'DIAGNOSTIC_REVIEW.json').write_text(json.dumps(v,indent=2)+'\n')
with C.connect() as con:retro=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation','hand_clearance454'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']];obs.append(dict(requirement='__worker__',status='PASS',observation='Both admitted369workers returned; diagnostic-only output.'))
covered={x['requirement'] for x in obs}
for i,x in retro['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='native454-c369-diagnostic-outcome';evidence={'review':bind(D/'DIAGNOSTIC_REVIEW.json'),'finding':bind(D/'GEOMETRY_FINDING.json')};batch=[dict(id=eid,action='outcome',data=dict(role='diagnostic',attempt='native454-c369-clearance',observations=obs,evidence=evidence))];lookup={x['requirement']:x['status'] for x in obs}
for i,x in retro['interventions'].items():
 if x['plan']!=pk.digest(s['brief']) or 'result' in x:continue
 status=lookup.get(x['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='effective' if status=='PASS' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'UNKNOWN','native454-c369-diagnostic-complete')
print('369diagnosis complete; no target_form/artistic pass. Coupled right-arm correction next.')
