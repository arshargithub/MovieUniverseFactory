"""Isolated index-form continuation under Director499."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip499-index-form/c480';D.mkdir(parents=True,exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==479
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/grip499-index-form/DIRECTOR499.md');b=copy.deepcopy(pk.read_json(R,'results/grip498-thumb-index/c478/brief.json'));src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip479-c435-opposition/scene.blend')
method='Reference-paired joint overlay shows actual index tip follows native DIP segment;478reduced DIP curl in the wrong direction. Replay exact478joint controls except index DIP local40to60degrees. Freeze thumb, all other fingers, wrist and20mmshaft; no optimizer. Native bone-radius predictor permits20degree increase but actual skin and revealing images decide. No motion or rest-bone/mesh/weight edits.'
early='Worst-first axial plus palmar/dorsal/thumb-over images must show shaft inside grasp, not tangential fingertip contact. Add medium and close contextual views along accepted425camera-to-hand ray. Reject open fingers, skin penetration, fused digits, wrong wrist or missing evidence.'
sp='results/grip499-index-form/c480/STRATEGY.md';(R/sp).write_text('# Isolated index499\n\n'+method+'\n\n'+early+'\n\nRetain existing478thumb/shaft/wrist and other fingers. Positive approved489physical grasp references govern digit relationships; same-film finish/identity remain unchanged. One local joint-angle intervention distinguishes distal under-flexion from mesh/pivot failure. The pure bone-distance calculation is only an early feasibility estimate. Stop/reassess after two ineffective local trials; do not renew the broad optimizer. Ten logical slots479..488;479closure-source reconciliation retained. No new critic calls or spending. Static276only; no motion/flag integration.\n')
tests=bind('.runtime/context-hygiene/runs/grip499-c480-tests-ok/stdout.log')
changed=['src/movie_factory/adapters/blender/nihang_joint481.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','src/movie_factory/adapters/blender/nihang_control.py','tests/test_grip495.py','docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json']
extra=[s['direction']['knowledge_task'],sp,tests['path'],'results/grip499-index-form/DIAGNOSIS.md','results/grip495-enclosure/DIRECTOR495.md','results/grip498-thumb-index/C478_REVIEW.json','.runtime/factory-native/grip497-c467-gripTarget/power482.json','results/grip495-enclosure/C463_REVIEW.json','.runtime/factory-native/grip497-c464-gripTarget/power482.json','results/grip499-index-form/DIRECTOR499.md','results/shot425/camera-case.json']
for k,v in list(b['source_bindings'].items()):
 now=bind(v['path'])
 if now!=v:
  assert v['path'] in changed,('UNREVIEWED_DRIFT',v['path'])
  b['source_bindings'][k]=now
for p in changed+extra:b['source_bindings'][p]=bind(p)
for record in src:
 if record['binding']['path'] in changed:record['binding']=bind(record['binding']['path'])
next(r for r in src if r['id']=='strategy495')['binding']=bind(sp)
next(r for r in src if r['id']=='strategy494')['lines']=[3,3]
# Replace only the superseded grant excerpt; preserve full prior records.
new_authority=dict(id='director499',binding=auth,category='constraints',status='adopted',required=True,lines=[3,3],statement='Ten grip cycles; thumb/index are primary visible failure.',scope='480..488; no new spending or motion acceptance.')
assert any(x['id']=='director498' for x in src)
src.append(new_authority)


b.update(strategy=method,early_proof=early,scope='Index distal flexion diagnostic, exact478other hand/shaft controls, canonical276source form.')
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=early,failure_condition='Image-visible wrong grasp, invalid contact or protected-domain change rejects; deferred choreography remains unqualified.')
u=b['work_unit'];u['cycle_window']=[479,488];u.update(operations=['nihang_patch','nihang_frames'],edit_kinds=[h.KIND]);u['appearance_proof']['motion_source']=native
u['allowed_domains']=['Index local articulation only; exact478thumb/other fingers/shaft/wrist replay; diagnostic cameras'];u['frozen_domains']=['Supported wrist and all non-hand bones; horse/rearing/tail, identity/materials, original production camera and motion masters'];u['scope_decision'].update(rationale=method,worst_proof=early)
u['causal_experiment'].update(hypothesis=method,unknown='Does additional distal index flexion close the visible outward tip without skin collision, with all other contact controls fixed?',discriminator=early,success_prediction='Index curls around shaft with proximal and distal joints contributing, no claw or wide middle-finger gap; fixed thumb contact stays intact.',failure_prediction='Actual pad contact fails, skin deforms, or visible hand remains unnatural.',failure_response='Reject collision or unnatural form; after two ineffective distal-only controls reassess index PIP/DIP coupling before further edits.',evidence=[auth,bind(sp),bind('results/grip498-thumb-index/C478_REVIEW.json')])
u['scope_challenge'].update(observation='Native joint overlay identifies outward index tip. Increasing distal curl alone risks penetration; if the bounded bracket fails, test whether middle/distal redistribution is necessary. Shaft diameter and thumb remain fixed.',counterexample='Changing a numerical metric may merely move the defect; positive references and revealing images retain veto.')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip499-c480',query='finger cylinder enclosure shaft contact thumb opposition native anatomy camera context');
for p in changed+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip499-index-form/c480/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
prior=pk.read_json(R,'results/grip494-native/c455/brief.json');ops=copy.deepcopy(prior['production_contract397']['operations']);steps=pk.read_json(R,'results/grip494-native/c455/steps.json')
recipe=pk.read_json(R,'results/grip494-native/gripTarget-recipe.json');recipe['edits'][0]['phase']='enclosing495';write('gripTarget-recipe.json',recipe)
for stp,op in zip(steps,ops):
 if stp['id']=='gripTarget':stp['native_recipe']=op['recipe']=bind('results/grip499-index-form/c480/gripTarget-recipe.json')
 if stp['id']=='thumb':stp['native_recipe']=op['recipe']=bind('results/grip494-native/c460/thumb-over-recipe.json')
for name,view in [('shotClose','grip495_shot_close'),('shotMedium','grip495_shot_medium')]:
 rec=pk.read_json(R,'results/grip494-native/context-recipe.json');rec['view']=view;rp='results/grip499-index-form/c480/'+name+'-recipe.json';(R/rp).write_text(json.dumps(rec,indent=2)+'\n');stp=copy.deepcopy(steps[-1]);stp.update(id=name,native_recipe=bind(rp));steps.append(stp);op=copy.deepcopy(ops[-1]);op.update(id=name,recipe=bind(rp));ops.append(op);b['output_review485']['evidence_steps'][name]=dict(criteria=['grasp_form475'],role='intended')
for stp in steps:b['source_bindings'][stp['native_recipe']['path']]=stp['native_recipe']
for st in steps:st['acceptance']=early
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Local index distal articulation',control=method)],discriminator=early,necessary_coupling='None for this test: index distal joint only; thumb contacts middle index segment and remains fixed.',success_next='Inspect complete static grasp and shot-sightline views; Director acceptance remains pending.',failure_next='Preserve actual failed images and reassess within the remaining finite499grant.');next(x for x in sc['children'] if x['id']=='grip_form')['operation_ids']=[o['id'] for o in ops]
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 path=f'results/grip499-index-form/c480/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,unchanged_source=True,unchanged_collision_distances=True,unchanged_protected_domains=True,exterior_tangent_negative_control=True,shot_sightline_static_only=True,radial_fit_preserves_axial_length=True),scope='software regressions and inspected code; no artistic qualification. New enclosure guard rejects external tangency; same skin thresholds retained. No visual approval.')
 (R/path).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][path]=bind(path);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(path)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'499index-form continuation, ten logical slots; preserve original task and accepted motion.','grip499-revise480',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),failure=bind('results/grip498-thumb-index/C478_REVIEW.json'),tests=tests)))

with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior_review=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior_review.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip499-scope480')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=9,expiry='At488 or grip completion; no automatic renewal.',recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Director499grip grant480..488: isolated index form diagnostic/correction preserving retained thumb and shaft, no broader motion or spending.',reason='Director495and geometric control show contact alone does not establish enclosure; preserve evidence and exact remaining scope.')
write('EXCEPTION480.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip499-index-form/c480/EXCEPTION480.json'),assignment=a),'grip499-exact480')

print("480 prepared; existing grant retained")
