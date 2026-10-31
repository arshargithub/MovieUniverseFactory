"""Current438admitted diagnostic continuation, same objective/source/seed as failed350."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender.nihang_control import validate as control
from movie_factory.adapters.blender.nihang_patch import validate as patch
R=Path.cwd();O=R/'results/nihang429-leader';D=R/'results/workflow438-recovery';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==350
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
b=copy.deepcopy(json.loads((O/'c350-brief.json').read_text()));src=copy.deepcopy(s['direction']['context_sources']);original_scope=fr.scope_digest(b)
changed=[]
for key,item in b['source_bindings'].items():
 if item['path']==b['knowledge_task']:continue
 actual=pk.file_hash(R/item['path'])
 if actual!=item['sha256']:changed.append(item['path']);b['source_bindings'][key]=bind(item['path'])
allowed={'src/movie_factory/adapters/blender/nihang_spear436.py','src/movie_factory/production_contracts.py','src/movie_factory/production_workflow.py','docs/knowledge/pilot/catalog.json','docs/knowledge/pilot/source-pins.json'}
assert set(changed)<=allowed,changed
newpaths=['src/movie_factory/failure_recovery438.py','src/movie_factory/production_governance.py','src/movie_factory/native_admission.py','tests/test_failure_recovery438.py','docs/knowledge/FAILURE_RECOVERY_438.md','results/workflow438-recovery/DIRECTOR.md','results/workflow438-recovery/HANDLER_REVIEW.md','results/workflow438-recovery/GUARD_QUALIFICATION.json','results/workflow438-recovery/SCOPE_RECONCILIATION.md','results/nihang431-grip/TEST350_OUTCOME.json']
for p in newpaths:b['source_bindings'][p]=bind(p)
b.update(strategy='Repeat exact350fit/source/seed with438failure telemetry; objective, numeric search,1e-5guard and frozen targets unchanged. Diagnose receipt before repair. Actual source339and guard-qualified writer bound; five original slots only. Preserve known negative hands and all accepted media.',early_proof='First guard receipt: worst pose/frozen/pole matrix/frame/bone, exact horse signature, complete actual fit checkpoint. Any rejection blocks contact/chain renders; classify cause before in-scope repair. If guard passes, actual thumb/skin/support images still required.',scope='438continuation:351diagnostic replay of350only, within original355ceiling. No new variants or acceptance from score.',exclusions='No horse/tail/camera/audio/right/torso/mesh/material/identity edits; no new spending/model/cloud. No art pass from diagnostic success.')
steps=[];ops=[]
for old,new in [('target436','target438'),('contact436','contact438'),('chain436','chain438')]:
 r=json.loads((O/f'c350-{old}-recipe.json').read_text());(patch if r['operation']=='nihang_patch' else control)(r)
 path=f'results/nihang429-leader/c351-{new}-recipe.json';(R/path).write_text(json.dumps(r,indent=2));binding=bind(path);b['source_bindings'][path]=binding
 deps=[] if old=='target436' else ['target438']
 step=dict(id=new,kind='proof',depends_on=deps,requirements=[q['id'] for q in b['requirements']],acceptance='Same actual grip/support target and source; guard/skin rejection vetoes, no numeric or static whole-motion pass.',native_recipe=binding)
 if not deps:step['native_parent']=bind('.runtime/factory-native/leader429-c339-m2_source/scene.blend')
 steps.append(step);ops.append(dict(id=new,**{'class':'target' if not deps else 'control'},requires=[] if not deps else ['transport'],produces=['transport','pose_form'] if old=='chain436' else ['transport'],prerequisite_steps=deps,recipe=binding))
current={x['native_recipe']['path'] for x in steps}
for key,v in list(b['source_bindings'].items()):
 if '-recipe.json' in v['path'] and v['path'] not in current:del b['source_bindings'][key]
d=b['production_contract397'];d['operations']=ops;d['feature_map']={k:['leader-grasp-anatomy'] for k in d['feature_map']};d['input_proofs']=[]
sc=d['scope'];sc.update(first_operation='target438',failure_next='Record exact failure cause; UNKNOWNdiagnosis only. Repair supported implementation cause within remaining grant; true anatomy/method failure routes scope retro, no relaxed guards or automatic restart.',success_next='Review actual contact/chain views against real grip and431negative; then independent right rein only if current left qualifies.',evidence=dict(authority=bind('results/workflow438-recovery/DIRECTOR.md'),failure=bind('results/nihang431-grip/TEST350_OUTCOME.json'),qualification=bind('results/workflow438-recovery/GUARD_QUALIFICATION.json'),scope=bind('results/workflow438-recovery/SCOPE_RECONCILIATION.md')))
next(x for x in sc['children'] if x['id']=='HL2b')['operation_ids']=[x['id'] for x in steps]
u=b['work_unit'];u.update(id='grip438-HL2b-c351',phase='same_grasp_diagnostic',primary_outcome=b['intent']);u['scope_decision']['current_child']='HL2b';u['scope_decision']['rationale']='Current grasp goal unchanged; one diagnostic supplies missing actual350preservation cause. All accepted unrelated targets fixed.';u['causal_experiment'].update(hypothesis='An unchanged fit can reproduce the350guard rejection with sufficient actual metrics to identify its cause.',discriminator=b['early_proof'],failure_response=sc['failure_next']);u['scope_challenge'].update(observation='Diagnostic response to known unqualified candidate, not another blind aesthetic variant.',counterexample='A lower skin score does not prove valid bake, self-contact or a natural supported grip.',evidence=list(sc['evidence'].values()))
for x in b['expert_plan']['realizations'].values():x.update(method=b['strategy'],early_proof=b['early_proof'],failure_condition=sc['failure_next'])
b['expert_plan']['challenge'].update(cross_discipline_conflicts='Numeric skin clearance may coexist with wrong thumb/self-contact or unreproducible pose; guard then actual pictures veto.',omission_probe='Persist all guard components/final fit before abort; source/recipe/writer/current scope and original grant bound.',scope_tradeoff='One unchanged diagnostic; no right-hand or whole-actor pass.')
q=json.loads((D/'GUARD_QUALIFICATION.json').read_text());guard=dict(id=q['guard'],definition=q['definition'],handler=q['handler'],writer=q['writer'],qualification=bind('results/workflow438-recovery/GUARD_QUALIFICATION.json'))
assert fr.scope_digest(b)==original_scope
policy=dict(version=1,scope_digest=original_scope,authority=bind('results/workflow438-recovery/DIRECTOR.md'),purpose='diagnostic',guards=[guard],action=dict(origin='leader429-c350-target436',purpose='diagnostic',scope_digest=original_scope,question='Which actual residual/frame/bone caused the350preservation rejection under unchanged source/fit?',evidence=bind('results/nihang431-grip/TEST350_OUTCOME.json'),origin_brief=bind('results/nihang429-leader/c350-brief.json')))
d['failure_policy438']=policy;fr.validate_policy(R,b)
# Keep all original required source statements, roles, scopes and status. Add actual current authority.
src.append(dict(id='director438',category='direction',status='adopted',required=True,binding=bind('results/workflow438-recovery/DIRECTOR.md'),lines=[1,5],statement='Implement final437failure/recovery/accounting amendment, then continue Nihang within original remaining allowance.',scope='Implementation and existing351..355continuation; protected media/resources unchanged. No new grant or revival of350.'))
for x in src:
 matches=[v for v in b['source_bindings'].values() if v['path']==x['binding']['path']]
 if matches:x['binding']=matches[0]
kt=pk.read_json(R,b['knowledge_task']);kt.update(id='grip438-c351',intent=b['intent'],query='grasp actual skin wrist diagnostic failure438 scope conservation')
for p in kt['inputs']:
 actual=pk.file_hash(R/p)
 if actual!=kt['inputs'][p]:assert p in changed or p in allowed,p
 kt['inputs'][p]=actual
for p in newpaths:kt['inputs'][p]=pk.file_hash(R/p)
(O/'knowledge-task.json').write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];(O/'knowledge-packet.json').write_text(json.dumps(packet,indent=2));b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][b['knowledge_task']]=bind(b['knowledge_task']);next(x for x in src if x['id']=='controls')['binding']=bind(b['knowledge_task']);b=ep.seal_planner_response(b)
(O/'c351-brief.json').write_text(json.dumps(b,indent=2));(O/'c351-steps.json').write_text(json.dumps(steps,indent=2));wf.validate_brief(R,b,'production','local_native')
(D/'SOURCE_RECONCILIATION.json').write_text(json.dumps(dict(changed_reviewed_bindings=changed,added=newpaths,all_original_required_sources_retained=True,scope_digest_unchanged=original_scope),indent=2))
C.revise(T,b,bind('results/workflow438-recovery/DIRECTOR.md'),'438adopts tested failure protocol and conserved hand-scope projection. Same350goal/source/seed; diagnostic native replay before any repair, original355limit.', 'director438-grip351',grounding=dict(context_sources=src,reason='Explicit current438authority, reviewed code/corpus changes and source-scope reconciliation; all original source roles/status/statements preserved.',evidence=sc['evidence']))
with C.connect() as con:g=gov.snapshot(con);progress=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},next_operation='target438',next_operation_binding=ops[0]),'director438-grip351-investment')
print('351current-source diagnostic prepared; original goal/seed/guards and all required source authority retained.')
