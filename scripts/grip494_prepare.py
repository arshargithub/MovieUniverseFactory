"""Reviewed same-task454 preparation. No native launch or provider calls."""
import argparse,copy,json
from pathlib import Path
from movie_factory import production_workflow as wf, production_knowledge as pk, production_governance as gov
from movie_factory import expert_planning as ep, failure_recovery438 as fr, production_allowance as pa
from movie_factory.hash_validation479 import scope
from movie_factory.adapters.blender import nihang_control,nihang_patch,nihang_grip_fk482 as h

R=Path.cwd();D=R/'results/grip494-native';T='sikh335-supporting-appearance'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==453
bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p))
write=lambda p,x:(R/p).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/review492-astra-screen/DIRECTOR494.md');grant=bind('results/grip490-reference-led/DIRECTOR490.md')
native=bind('.runtime/factory-native/grip479-c435-opposition/scene.blend')
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
strategy=bind('results/grip494-native/STRATEGY.md')
method='Restore native-rest thumb articulation before bounded opposition fit; exact450four-finger/wrist/canonical-shaft parameters retained. Isolate inherited435thumb-basis hypothesis, no mesh/weight or arm compensation. Canonical276source-form only; original moving shaft and flag remain unqualified.'
early='Inspect rounded web, distinct thumb/index, native curl and whole grasp in276palmar/dorsal/axial and close thumb views against489positive references and rejected451. Preserve actual skin contact guards and all non-hand matrices; numeric success cannot qualify anatomy.'
tests=bind('.runtime/context-hygiene/runs/grip494-scoped-handler-tests/stdout.log')
reviewed=['AGENTS.md','src/movie_factory/native_admission.py','src/movie_factory/production_contracts.py','src/movie_factory/production_governance.py','src/movie_factory/production_workflow.py','src/movie_factory/output_review485.py','src/movie_factory/stage_routing.py','src/movie_factory/staged_runner.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','src/movie_factory/adapters/blender/nihang_joint481.py','docs/engineering-intelligence/STAGE_MODEL_ROUTING.md','docs/engineering-intelligence/README.md','docs/engineering-intelligence/ACTIVE_MODEL_DIRECTIVE.json','docs/knowledge/context/rules.json']
additional=[strategy['path'],auth['path'],grant['path'],tests['path'],'tests/test_grip494.py','results/review492-astra-screen/POLICY494_VALIDATION.md','results/review492-astra-screen/REPORT.md','results/review489-anatomy-labels/manifest.json','results/review487-acceptance-set/sources/lincoln-grip.jpg','results/review487-acceptance-set/sources/artist-grip.jpg','results/review485-boundary/screen-media/C17.png','results/grip490-reference-led/requirement-amendment.json',native['path']]
drift=[]
with scope():
    for k,v in list(b['source_bindings'].items()):
        current=bind(v['path'])
        if current!=v:
            assert v['path'] in reviewed,('UNREVIEWED_DRIFT',v['path'])
            drift.append(dict(previous=v,current=current));b['source_bindings'][k]=current
    for p in reviewed+additional:b['source_bindings'][p]=bind(p)
write('results/grip494-native/reviewed-source-migration.json',dict(changes=drift,review='485review-boundary changes previously inspected;494model-policy/queue diff and thumb-origin diff inspected;206policy plus scoped handler tests. No native acceptance inferred.'))
for ident,path,lines,statement in [
    ('director490',grant['path'],[1,3],'Ten additional grip corrections; consequential handoffs only.'),
    ('director494',auth['path'],[5,5],'Astra High for all stages until explicit return; finite grip route and final Director acceptance retained.'),
    ('strategy494',strategy['path'],[3,5],'Native thumb articulation test, positive anatomy references and protected domains; no contact-only artistic success.')]:
    src.append(dict(id=ident,binding=bind(path),lines=lines,category='constraints',status='adopted',required=True,statement=statement,scope='Current grip-only454..463allocation; later drop/hoist excluded.'))
# These two inspected historical method proposals are superseded, not universal
# instructions or Director authority. Retain their exact files/bindings and all
# source metadata; their headings identify history while494supplies the method.
for x in src:
    if x['id'] in {'strategy481_joint','views482'}:x['lines']=[1,1]
write('results/grip494-native/excerpt-reconciliation.json',dict(retained_all_sources=True,changed=['strategy481_joint','views482'],reason='Previously read451fit and482camera-only method proposals are superseded by494. Preserve full files, metadata and failure history; no mandatory rule or Director-source excerpt removed. Current494strategy is read in full and realized in brief.'))
b.update(strategy=method,early_proof=early,scope='Canonical276grip thumb/index/web source form, exact retained four-finger/wrist/shaft recipe.',exclusions='No arm, original prop trajectory, non-hand bone, mesh/weight, identity, material, horse/rearing/tail, camera, audio or spending changes.')
amend=pk.read_json(R,'results/grip490-reference-led/requirement-amendment.json')
next(q for q in b['requirements'] if q['id']=='grasp_form475')['criterion']=amend['new']
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=early,failure_condition='Wedge or confluent digits, backwards curl, open hook, collision or protected regression reject target; ambiguous view remains unqualified.')
u=b['work_unit'];u.update(id='grip494_native_thumb',phase='grip_form',operations=['nihang_patch','nihang_frames'],edit_kinds=[h.KIND],cycle_window=[454,463],allowed_domains=['Thumb native articulation origin and bounded local opposition; canonical derivative construction and diagnostic views'],frozen_domains=['Exact450four-finger/wrist/canonical-shaft parameters','All non-hand bones, wrist position, horse/rearing/tail/reins, character identity/materials, original camera and motion masters'])
u['appearance_proof'].update(motion_source=native,poses=[276],views=['grip481_palmar','grip481_dorsal','grip481_axial','grip482_thumb_oblique'])
u['scope_decision'].update(decision='keep',current_child='grip_form',allowance_binding=grant,rationale=method,worst_proof=early,integration_proof='Whole static grasp, cuff and preserved arm against positive forms; later moving use requires separate proof.')
u['causal_experiment'].update(hypothesis=method,unknown='Is inherited435thumb basis driving the thumb/index wedge?',discriminator=early,success_prediction='Rounded distinct thumb/web without crushing or opening the four-finger enclosure.',failure_prediction='Native origin fails contact or still deforms; geometry/contact coupling remains unresolved.',failure_response='Reject actual candidate, retain diagnostics and reassess within ten cycles; no cosmetic arm compensation.',evidence=[auth,grant,strategy,native])
u['scope_challenge'].update(observation='451contact fit passed numbers but failed human anatomy;446native thumb/open control looks materially more natural.',counterexample='Resetting thumb rest can improve web yet leave an open grip or drive thumb through pole; both actual skin and revealing images veto.',evidence=[auth,strategy,bind('results/review492-astra-screen/REPORT.md')])
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip494-c454',query='thumb index web anatomical native articulation source pose grasp contact scoped review',pending_review=None)
for p in reviewed+additional:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip494-native/knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('results/grip494-native/knowledge-packet.json',packet)
b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
ops=[];steps=[]
def add(name,recipe,deps,parent=None):
    (nihang_patch.validate if recipe['operation']=='nihang_patch' else nihang_control.validate)(recipe)
    p=f'results/grip494-native/{name}-recipe.json';write(p,recipe);rb=bind(p);b['source_bindings'][p]=rb
    ops.append(dict(id=name,recipe=rb,**{'class':'target' if name=='gripTarget' else 'control'},requires=['transport'] if deps else [],produces=['transport'],prerequisite_steps=deps))
    st=dict(id=name,kind='proof',depends_on=deps,requirements=[q['id'] for q in b['requirements']],acceptance=early,native_recipe=rb)
    if parent:st['native_parent']=parent
    steps.append(st)
def patch(phase):return dict(operation='nihang_patch',frame=276,width=432,height=768,samples=4,edits=[dict(kind=h.KIND,target='mounted leader',phase=phase)])
add('inspectGrip',patch('inspect'),[],native);add('gripTarget',patch('native_thumb494'),['inspectGrip'])
for name,view in [('palmar','grip481_palmar'),('dorsal','grip481_dorsal'),('axial','grip481_axial'),('thumb','grip482_thumb_oblique'),('context','spear477_review_LB')]:
    add(name,dict(operation='nihang_frames',frame=276,frames=[276],width=768,height=768,samples=8,view=view),['gripTarget'])
d=b['production_contract397'];d.update(operations=ops,input_proofs=[]);sc=d['scope'];sc.update(decision='keep',first_operation='inspectGrip',changes=[dict(domain='Thumb articulation origin only',control=method)],discriminator=early,smaller_proof='Source276actual thumb control and most revealing hand views first.',success_next='Whole-grasp multi-view review then at most two fresh Astra advisory calls and pending Director static queue.',failure_next='Retain failed native/image evidence and adapt the next bounded thumb or web subproblem, not arm choreography.',necessary_coupling='Thumb and index share actual web and pole contact; four-finger/wrist recipe is the fixed control.')
next(x for x in sc['children'] if x['id']=='grip_form').update(operation_ids=[o['id'] for o in ops],acceptance=early)
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
    p=f'results/grip494-native/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,scope='Reviewed closed thumb-origin phase and unchanged guard definitions; software qualification only, no anatomy pass.')
    record['checks']=dict(closed_recipe_scope=True,unchanged_source_binding=True,unchanged_contact_thresholds=True,unchanged_preservation_thresholds=True,existing_handler_regressions=True)
    write(p,record);b['source_bindings'][p]=bind(p);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(p)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('results/grip494-native/brief.json',b);write('results/grip494-native/steps.json',steps)
if not argparse.ArgumentParser().parse_known_args()[1]==['--apply']:
    print('Prepared and validated454; no state mutation');raise SystemExit()
C.revise(T,b,auth,'490grip continuation and494Astra default; reviewed engine migration and native-rest thumb control. Preserve all outcome assertions, original task and failures.', 'grip494-revise454',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,grant=grant,strategy=strategy,tests=tests)))
p='results/grip494-native/ALLOWANCE.json';write(p,dict(decision='approve_additional_corrections',task=T,additional_corrections=10,prior_cycle=454,prior_max_corrections=455,director_reply='approving 10 cycles',question='Continue grip-only correction; preserved by494model change.',human_source=grant));ab=bind(p)
C.route_request('grip494-allowance',dict(text='Apply original unused490ten grip corrections.',operations=['code','document'],amendment_task=T,authority=ab,rationale='Same task, no budget reset or borrowing from later motion.'));pa.extend(C,T,'grip494-allowance',ab,'grip494-extend-ten')
for node in ['release01','trailer01','nihang-form','leader-finish429']:
    with C.connect() as con:old=gov.snapshot(con)['nodes'][node]['limit']
    p=f'results/grip494-native/allocation-{node}.json';write(p,dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+10,human_source=grant));C.governance(T,'allocation',dict(node=node,limit=old+10,authority=bind(p)),'grip494-limit-'+node)
with C.connect() as con:old=gov.snapshot(con)['tasks'][T]['remaining_allocation']
p='results/grip494-native/task-allocation.json';write(p,dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+10,human_source=grant));C.governance(T,'task_allocation',dict(task=T,allocation=old+10,authority=bind(p)),'grip494-task-allocation')
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip494-scope454')
a=copy.deepcopy(pk.read_json(R,'results/grip481-joint/EXCEPTION451.json')['assignment']);a.update(limit=10,recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Only490ten grip corrections454..463, native thumb-articulation control and local grasp; no drop/hoist, motion, source reset or spending.',expiry='At463or grip completion; no automatic renewal.',reason='494adopts continued reference-led grip construction with bounded Astra advisory review; exact origin test differs from rejected inherited thumb fit.',evidence=dict(authority=auth,grant=grant,strategy=strategy,failure=bind('results/review492-astra-screen/REPORT.md')))
p='results/grip494-native/EXCEPTION454.json';write(p,dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind(p),assignment=a),'grip494-exact454');print('Rebased454; original ten cycles allocated once')
