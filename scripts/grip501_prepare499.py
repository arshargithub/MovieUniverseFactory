"""Admit one exact retained-source form diagnostic; no solver or art candidate."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
R=Path.cwd();T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==498
D=R/'results/grip501-form-diagnosis/c499';D.mkdir(parents=True,exist_ok=True)
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/grip501-form-diagnosis/DIRECTOR501_CYCLES.md');b=copy.deepcopy(pk.read_json(R,'results/grip500-whole-grip/c493/brief.json'));src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip499-c482-gripTarget/scene.blend')
method='498terminal-only native render failed with a projecting tip. One fixed manual index curve: middle hinge+10degrees, terminal-30degrees from482, supported by measured joint and skin geometry. Thumb, shaft, arm and other fingers frozen; no optimizer/sweep. Actual contact and revealing form veto.'
early='Actual index501report must show unchanged non-target bones/skin and index penetration<=3mm. Six current native views must show improved index shape with credible thumb/shaft relationship; an open flare rejects this control. No moving or production acceptance.'
sp='results/grip501-form-diagnosis/c499/STRATEGY.md';(R/sp).write_text('# Static form diagnosis\n\n'+method+'\n\n'+early+'\n')
changed=['src/movie_factory/production_contracts.py','AGENTS.md','docs/engineering-intelligence/ACTIVE_MODEL_DIRECTIVE.json','docs/engineering-intelligence/STAGE_MODEL_ROUTING.md','docs/engineering-intelligence/README.md','docs/engineering-intelligence/events.json','docs/planning/RELEASE_01_STATUS.json','src/movie_factory/adapters/blender/nihang_joint481.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py']
extra=['results/grip501-form-diagnosis/C496_DIAGNOSTIC.md','results/grip501-form-diagnosis/PREDICTED499.json','results/grip501-form-diagnosis/C498_REVIEW.md',sp,s['direction']['knowledge_task'],'src/movie_factory/adapters/blender/nihang_grip501.py','tests/test_grip501.py','results/grip501-form-diagnosis/DIRECTOR501_CYCLES.md','results/grip501-form-diagnosis/MODEL_DIRECTOR501.md','results/grip501-form-diagnosis/MEASURED482.json','results/grip501-form-diagnosis/DIAGNOSIS.md','results/grip500-whole-grip/C493_REVIEW.json','.runtime/context-hygiene/runs/grip501-curve-tests/stdout.log']
for key,v in b['source_bindings'].items():
 actual=bind(v['path'])
 if actual!=v:assert v['path'] in changed,('UNREVIEWED',v['path']);b['source_bindings'][key]=actual
for p in changed+extra:b['source_bindings'][p]=bind(p)
for row in src:
 if row['binding']['path'] in changed:row['binding']=bind(row['binding']['path'])
next(x for x in src if x['id']=='strategy495')['binding']=bind(sp)
for row in src:
 if row['binding']['path']=='docs/engineering-intelligence/STAGE_MODEL_ROUTING.md':row['lines']=[3,5]
new501=dict(id='director501',binding=auth,category='constraints',status='adopted',required=True,lines=[3,3],statement='Ten additional static grip cycles plus one old unused slot; Sol High all stages.',scope='494..504, existing task, no spend or motion.')
if not any(x['id']=='director501' for x in src):src.append(new501)
b.update(strategy=method,early_proof=early,scope='Retained482static thumb/index diagnostic at276only; source restored.')
for r in b['expert_plan']['realizations'].values():r.update(method=method,early_proof=early,failure_condition='Wrong source, incomplete surface/matrix capture, restoration drift, or false art claim rejects diagnostic.')
b['source_bindings'][native['path']]=native
u=b['work_unit'];u['cycle_window']=[494,504];u['appearance_proof']['motion_source']=native;u['allowed_domains']=['One fixed index-terminal hinge control; diagnostic cameras and evaluated skin measurements'];u['frozen_domains']=['Accepted source/master files, horse/rear/tail/arm performance','All actor bones except index middle/distal hinges in static276derivative','Thumb, shaft, other fingers, materials and topology; finite local skin deformation measured'];u['scope_decision'].update(rationale=method,worst_proof=early);u['causal_experiment'].update(hypothesis='Index hook may be pose-induced; thumb still requires actual skin/weight discrimination.',unknown='Pose versus skin deformation under known matrices.',discriminator=early,success_prediction='Complete paired neutral/posed measurements with exact restoration.',failure_prediction='Missing vertex correspondence, wrong source or state drift.',failure_response='Reject diagnostic and repair handler; no anatomy repair inferred.',evidence=[auth,bind(sp),bind('results/grip501-form-diagnosis/MEASURED482.json')]);u['scope_challenge'].update(observation='500whole-grip searches failed. Measure two visibly failing digits before a changed correction.',counterexample='Reasonable bone angles can still deform skin; numeric diagnostic is not art approval.')
kt=copy.deepcopy(pk.read_json(R,s['direction']['knowledge_task']));kt.update(id='grip501-c499',query='thumb index native joint pose skin weights diagnostic static grip');
for p in changed+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip501-form-diagnosis/c499/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
prior=pk.read_json(R,'results/grip500-whole-grip/c493/brief.json');steps=pk.read_json(R,'results/grip500-whole-grip/c493/steps.json')[:1];ops=copy.deepcopy(prior['production_contract397']['operations'][:1]);rec=pk.read_json(R,steps[0]['native_recipe']['path']);rec['edits'][0]['phase']='diagnose501';write('inspect-recipe.json',rec);rb=bind('results/grip501-form-diagnosis/c499/inspect-recipe.json');steps[0].update(native_recipe=rb,native_parent=native,acceptance=early);ops[0]['recipe']=rb;b['source_bindings'][rb['path']]=rb
# Integrated static control plus six revealing/intended renders; same original source.
steps=pk.read_json(R,'results/grip500-whole-grip/c493/steps.json');ops=copy.deepcopy(prior['production_contract397']['operations'])
for step,op in zip(steps,ops):
 if step['id']=='inspectGrip':step['native_recipe']=op['recipe']=rb;step['native_parent']=native
 if step['id']=='gripTarget':
  rec=pk.read_json(R,'results/grip494-native/gripTarget-recipe.json');rec['edits'][0]['phase']='index501';write('index-recipe.json',rec);step['native_recipe']=op['recipe']=bind('results/grip501-form-diagnosis/c499/index-recipe.json');step['native_parent']=native
 step['acceptance']=early;b['source_bindings'][step['native_recipe']['path']]=step['native_recipe']
contract=b['production_contract397'];contract['operations']=ops;sc=contract['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Read-only index/thumb diagnostic',control=method)],discriminator=early,necessary_coupling='Paired skin and joint data distinguishes pose from deformation.',success_next='Choose one local correction from measured anatomy evidence.',failure_next='Repair diagnostic without artistic claim.')
sc['children']=[x for x in sc['children'] if x['id']=='grip_form'];sc['children'][0]['operation_ids']=[x['id'] for x in steps]
b['output_review485']['evidence_steps']=copy.deepcopy(prior['output_review485']['evidence_steps']);tests=bind('.runtime/context-hygiene/runs/grip501-curve-tests/stdout.log');guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 path=f'results/grip501-form-diagnosis/c499/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,exact_retained_source=True,explicit_restore_veto=True),scope='Reviewed diagnostic handler/tests; actual restoration requires native output. Contact quality NOT_RUN, never artistic qualification.');(R/path).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][path]=bind(path);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(path)))
contract['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'501changed-method index/thumb diagnostic, same finite task and limits.','grip501-revise499',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),tests=tests)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);old=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip501-scope499')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=6,expiry='At504; no automatic renewal.',recipes=[pk.digest(pk.read_json(R,x['native_recipe']['path'])) for x in steps],scope='Exact482static thumb/index form diagnostic only; no failed search revival, motion or spend.',reason='Director501changed method approved; diagnose representation before correction.');write('EXCEPTION499.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip501-form-diagnosis/c499/EXCEPTION499.json'),assignment=a),'grip501-exact499');print(C.state(T)['cycle'],'prepared')
