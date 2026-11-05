"""Isolated index-form continuation under Director499."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip500-whole-grip/c493';D.mkdir(parents=True,exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==492
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/grip500-whole-grip/DIRECTOR500.md');b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip479-c435-opposition/scene.blend')
method='492first-contact failed because distal skin was excluded and shaft centre lies behind MCP roots in hand-long coordinates. Close each joint against all downstream segment skin; seat shaft15mmforward and3mmpalmar from482control, based on actual492coordinates. Same native wrist/arm, no broad optimizer. Actual full-skin contact/enclosure and images veto; no acceptance inferred.'
early='Worst-first axial plus palmar/dorsal/thumb-over images must show shaft inside grasp, not tangential fingertip contact. Add medium and close contextual views along accepted425camera-to-hand ray. Reject open fingers, skin penetration, fused digits, wrong wrist or missing evidence.'
sp='results/grip500-whole-grip/c493/STRATEGY.md';(R/sp).write_text('# Whole grip500\n\n'+method+'\n\n'+early+'\n')
tests=bind('.runtime/context-hygiene/runs/grip500-c493-tests/stdout.log')
changed=['src/movie_factory/adapters/blender/nihang_joint481.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','src/movie_factory/adapters/blender/nihang_control.py','tests/test_grip495.py','docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json']
extra=[s['direction']['knowledge_task'],sp,tests['path'],'results/grip500-whole-grip/DIAGNOSIS.md','results/grip495-enclosure/DIRECTOR495.md','results/grip500-whole-grip/C492_REVIEW.json','.runtime/factory-native/grip497-c467-gripTarget/power482.json','results/grip495-enclosure/C463_REVIEW.json','.runtime/factory-native/grip497-c464-gripTarget/power482.json','results/grip500-whole-grip/DIRECTOR500.md','results/shot425/camera-case.json']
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
new_authority=dict(id='director500',binding=auth,category='constraints',status='adopted',required=True,lines=[3,3],statement='Ten whole-grip static cycles; preserve supported wrist and performance.',scope='485..494; whole static grip and seating; no new spend/motion.')
assert any(x['id']=='director498' for x in src)
if not any(x['id']=='director500' for x in src):src.append(new_authority)


b.update(strategy=method,early_proof=early,scope='Whole static grip and shaft seating at276; supported wrist/arm frozen.')
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=early,failure_condition='Visible unnatural grasp, collision, missing evidence or protected change rejects.')
u=b['work_unit'];u['cycle_window']=[485,494];u.update(operations=['nihang_patch','nihang_frames'],edit_kinds=[h.KIND]);u['appearance_proof']['motion_source']=native
u['allowed_domains']=['Native fingers, thumb and metacarpal articulation; shaft seating; diagnostic cameras'];u['frozen_domains']=['Supported wrist and non-hand bones; accepted horse/rear/tail and motion masters; materials/identity'];u['scope_decision'].update(rationale=method,worst_proof=early)
u['causal_experiment'].update(hypothesis=method,unknown='Can a reference-led coherent native fist contain the shaft without distorting finger form?',discriminator=early,success_prediction='Compact coherent fingers around seated shaft, thumb across index, no protruding hooked tip.',failure_prediction='Pole cannot seat without penetration, thumb crushes index or native shape still looks wrong.',failure_response='Inspect actual failing interface; after two ineffective experiments reassess shape versus contact coupling.',evidence=[auth,bind(sp),bind('results/grip500-whole-grip/C492_REVIEW.json')])
u['scope_challenge'].update(observation='499isolated index adjustments collide or barely change form. Wholehand and shaft are physically coupled; native446full-fist is better positive form starting point.',counterexample='A convincing empty fist may not contain a20mmpole; contact and all revealing views still veto.')

kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip500-c493',query='finger cylinder enclosure shaft contact thumb opposition native anatomy camera context');
for p in changed+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip500-whole-grip/c493/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
prior=pk.read_json(R,'results/grip494-native/c455/brief.json');ops=copy.deepcopy(prior['production_contract397']['operations']);steps=pk.read_json(R,'results/grip494-native/c455/steps.json')
recipe=pk.read_json(R,'results/grip494-native/gripTarget-recipe.json');recipe['edits'][0]['phase']='enclosing495';write('gripTarget-recipe.json',recipe)
for stp,op in zip(steps,ops):
 if stp['id']=='gripTarget':stp['native_recipe']=op['recipe']=bind('results/grip500-whole-grip/c493/gripTarget-recipe.json')
 if stp['id']=='thumb':stp['native_recipe']=op['recipe']=bind('results/grip494-native/c460/thumb-over-recipe.json')
for name,view in [('shotClose','grip495_shot_close'),('shotMedium','grip495_shot_medium')]:
 rec=pk.read_json(R,'results/grip494-native/context-recipe.json');rec['view']=view;rp='results/grip500-whole-grip/c493/'+name+'-recipe.json';(R/rp).write_text(json.dumps(rec,indent=2)+'\n');stp=copy.deepcopy(steps[-1]);stp.update(id=name,native_recipe=bind(rp));steps.append(stp);op=copy.deepcopy(ops[-1]);op.update(id=name,recipe=bind(rp));ops.append(op);b['output_review485']['evidence_steps'][name]=dict(criteria=['grasp_form475'],role='intended')
for stp in steps:b['source_bindings'][stp['native_recipe']['path']]=stp['native_recipe']
for st in steps:st['acceptance']=early
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Static whole grip and shaft seating',control=method)],discriminator=early,necessary_coupling='Finger shape defines pole cavity and thumb contact; evaluate this static interface together.',success_next='Inspect complete static grasp and shot-sightline views; Director acceptance remains pending.',failure_next='Preserve actual failed images and reassess within the remaining finite500grant.');next(x for x in sc['children'] if x['id']=='grip_form')['operation_ids']=[o['id'] for o in ops]
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 path=f'results/grip500-whole-grip/c493/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,unchanged_source=True,unchanged_collision_distances=True,unchanged_protected_domains=True,exterior_tangent_negative_control=True,shot_sightline_static_only=True,radial_fit_preserves_axial_length=True),scope='software regressions and inspected code; no artistic qualification. New enclosure guard rejects external tangency; same skin thresholds retained. No visual approval.')
 (R/path).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][path]=bind(path);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(path)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'500whole-grip continuation, ten logical slots; preserve original task and accepted motion.','grip500-revise493',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),failure=bind('results/grip500-whole-grip/C492_REVIEW.json'),tests=tests)))

with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior_review=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior_review.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip500-scope493')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=2,expiry='At494 or grip completion; no automatic renewal.',recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Director500whole static grasp and shaft seating486..494; preserve wrist/arm/accepted performance; no broad finger optimizer/spend/motion.',reason='Director495and geometric control show contact alone does not establish enclosure; preserve evidence and exact remaining scope.')
write('EXCEPTION493.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip500-whole-grip/c493/EXCEPTION493.json'),assignment=a),'grip500-exact493')

print("493 prepared; existing grant retained")
