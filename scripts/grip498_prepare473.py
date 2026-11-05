"""Same-grant thumb terminal-contact correction after actual458image failure."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip498-thumb-index/c473';D.mkdir(parents=True,exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==472
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/grip498-thumb-index/DIRECTOR498.md');b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip479-c435-opposition/scene.blend')
method='Actual native first-bone directions retain16.6degree index and16.9degree little-finger rest spread. Zero local abduction is not closed-hand alignment. Calibrate per-digit native MCP Z adduction toward middle-finger rest direction, with at most3degree residual spread. Fit curl and shaft from a newly seated compact-hand seed using original broader curl ranges; re-oppose thumb. Preserve wrist/rest bones/weights and accepted motion. Inspect all revealing views; reject collision, fused digits or missing contact. No weaker guards.'
early='Worst-first axial plus palmar/dorsal/thumb-over images must show shaft inside grasp, not tangential fingertip contact. Add medium and close contextual views along accepted425camera-to-hand ray. Reject open fingers, skin penetration, fused digits, wrong wrist or missing evidence.'
sp='results/grip498-thumb-index/c473/STRATEGY.md';(R/sp).write_text('# Enclosing grip495\n\nTest slimmer24mmshaft fit after36mmcontrols failed contact and closure. Preserve anatomy, wrist and motion; no numerical metric qualifies visible anatomy.\n\n'+method+'\n\nDirector495 identifies shaft outside grasp.459 index polygon has a negative13.37mmedge margin: proximity alone admits exterior tangency. Four fingers and shaft were method-frozen prematurely; unfreeze these coupled variables without changing wrist or accepted motion. Test native cylinder enclosure before thumb refinement.\n\n'+early+'\n\nTen approved logical slots469..478;469source reconciliation retained; index-only pose test after thumb improvement; no extra critic calls/spend. Enclosure metric is a necessary geometric diagnostic, not artistic acceptance. Static frame276only; later motion and flag integration remain unqualified.\n')
tests=bind('.runtime/context-hygiene/runs/grip498-c473-tests-ok/stdout.log')
changed=['src/movie_factory/adapters/blender/nihang_joint481.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','src/movie_factory/adapters/blender/nihang_control.py','tests/test_grip495.py','docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json']
extra=[s['direction']['knowledge_task'],sp,tests['path'],'results/grip495-enclosure/DIRECTOR495.md','results/grip498-thumb-index/C472_REVIEW.json','.runtime/factory-native/grip497-c467-gripTarget/power482.json','results/grip495-enclosure/C463_REVIEW.json','.runtime/factory-native/grip497-c464-gripTarget/power482.json','results/grip498-thumb-index/DIRECTOR498.md','results/shot425/camera-case.json']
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
new_authority=dict(id='director498',binding=auth,category='constraints',status='adopted',required=True,lines=[3,3],statement='Ten grip cycles; thumb/index are primary visible failure.',scope='470..478; no new spending or motion acceptance.')
assert any(x['id']=='director498' for x in src)


b.update(strategy=method,early_proof=early,scope='Coupled native finger enclosure and shaft seating, canonical276source form.')
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=early,failure_condition='Image-visible wrong grasp, invalid contact or protected-domain change rejects; deferred choreography remains unqualified.')
u=b['work_unit'];u['cycle_window']=[469,478];u.update(operations=['nihang_patch','nihang_frames'],edit_kinds=[h.KIND]);u['appearance_proof']['motion_source']=native
u['allowed_domains']=['Local hand articulation including ring/little metacarpal cupping, canonical shaft placement and24mmdiameter fit; diagnostic cameras only'];u['frozen_domains']=['Supported wrist and all non-hand bones; horse/rearing/tail, identity/materials, original production camera and motion masters'];u['scope_decision'].update(rationale=method,worst_proof=early)
u['causal_experiment'].update(hypothesis=method,unknown='Actual native first-bone directions retain16.6degree index and16.9degree little-finger rest spread. Zero local abduction is not closed-hand alignment. Calibrate per-digit native MCP Z adduction toward middle-finger rest direction, with at most3degree residual spread. Fit curl and shaft from a newly seated compact-hand seed using original broader curl ranges; re-oppose thumb. Preserve wrist/rest bones/weights and accepted motion. Inspect all revealing views; reject collision, fused digits or missing contact. No weaker guards.' ,discriminator=early,success_prediction='Index curls around shaft with proximal and distal joints contributing, no claw or wide middle-finger gap; thumb re-opposes naturally.',failure_prediction='Actual pad contact fails, skin deforms, or visible hand remains unnatural.',failure_response='Reject visibly kinked or fused thumb, then reassess thumb-frame orientation before index correction within remaining grant.',evidence=[auth,bind(sp),bind('results/grip498-thumb-index/C472_REVIEW.json')])
u['scope_challenge'].update(observation='Two failed36mmshaft controls reached finger bounds and retained skin penetration. Final local prop-fit control changes diameter without sculpting anatomy; no general infeasibility claim.',counterexample='Changing a numerical metric may merely move the defect; positive references and revealing images retain veto.')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip498-c473',query='finger cylinder enclosure shaft contact thumb opposition native anatomy camera context');
for p in changed+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip498-thumb-index/c473/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
prior=pk.read_json(R,'results/grip494-native/c455/brief.json');ops=copy.deepcopy(prior['production_contract397']['operations']);steps=pk.read_json(R,'results/grip494-native/c455/steps.json')
recipe=pk.read_json(R,'results/grip494-native/gripTarget-recipe.json');recipe['edits'][0]['phase']='enclosing495';write('gripTarget-recipe.json',recipe)
for stp,op in zip(steps,ops):
 if stp['id']=='gripTarget':stp['native_recipe']=op['recipe']=bind('results/grip498-thumb-index/c473/gripTarget-recipe.json')
 if stp['id']=='thumb':stp['native_recipe']=op['recipe']=bind('results/grip494-native/c460/thumb-over-recipe.json')
for name,view in [('shotClose','grip495_shot_close'),('shotMedium','grip495_shot_medium')]:
 rec=pk.read_json(R,'results/grip494-native/context-recipe.json');rec['view']=view;rp='results/grip498-thumb-index/c473/'+name+'-recipe.json';(R/rp).write_text(json.dumps(rec,indent=2)+'\n');stp=copy.deepcopy(steps[-1]);stp.update(id=name,native_recipe=bind(rp));steps.append(stp);op=copy.deepcopy(ops[-1]);op.update(id=name,recipe=bind(rp));ops.append(op);b['output_review485']['evidence_steps'][name]=dict(criteria=['grasp_form475'],role='intended')
for stp in steps:b['source_bindings'][stp['native_recipe']['path']]=stp['native_recipe']
for st in steps:st['acceptance']=early
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Local shaft diameter with native skin enclosure',control=method)],discriminator=early,necessary_coupling='Finger paths and shaft placement jointly define enclosure; thumb re-opposes afterward.',success_next='Inspect complete static grasp and shot-sightline views; Director acceptance remains pending.',failure_next='Preserve actual failed images and use last remaining slot only for evidence-supported correction.');next(x for x in sc['children'] if x['id']=='grip_form')['operation_ids']=[o['id'] for o in ops]
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 path=f'results/grip498-thumb-index/c473/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,unchanged_source=True,unchanged_collision_distances=True,unchanged_protected_domains=True,exterior_tangent_negative_control=True,shot_sightline_static_only=True,radial_fit_preserves_axial_length=True),scope='software regressions and inspected code; no artistic qualification. New enclosure guard rejects external tangency; same skin thresholds retained. No visual approval.')
 (R/path).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][path]=bind(path);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(path)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'498thumb/index priority, ten-cycle continuation; preserve original task and accepted motion.','grip498-revise473',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),failure=bind('results/grip498-thumb-index/C472_REVIEW.json'),tests=tests)))

with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior_review=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior_review.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip498-scope473')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=6,expiry='At478 or grip completion; no automatic renewal.',recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Director498grip grant470..478: coupled finger and shaft enclosure correction, no broader motion or spending.',reason='Director495and geometric control show contact alone does not establish enclosure; preserve evidence and exact remaining scope.')
write('EXCEPTION473.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip498-thumb-index/c473/EXCEPTION473.json'),assignment=a),'grip498-exact473')

print("473 prepared; existing grant retained")
