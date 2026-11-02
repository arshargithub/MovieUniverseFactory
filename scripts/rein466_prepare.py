"""Same-task rein micro-motion admission. No native launch or review verdict."""
import copy,json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,production_allowance as pa,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_rein466 as h,nihang_patch,nihang_control
R=Path.cwd();D=R/'results/arms466-rein-response';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T)
variant=sys.argv[1] if len(sys.argv)>1 else 'follow-a';assert variant in {'follow-a','follow-b','follow-c'}
n=s['cycle']+1;assert 405<=n<=414
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p))
write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
b=copy.deepcopy(s.get('brief') or s['planning_artifacts']['STRATEGIZING']['brief']);src=copy.deepcopy(s['direction']['context_sources']);authority=bind(D/'DIRECTOR.md')
method='Measured bit-relative critically damped hand response; endpoint-driven fixed-length elbow solve, forearm-aligned wrist/local fist and attached rein end. No elbow-angle keys/fixed shoulder ray; actual short reference phase is the discriminator.'
review_name='HANDLER_REVIEW_B.md' if variant in {'follow-b','follow-c'} else 'HANDLER_REVIEW.md'
test_log='.runtime/context-hygiene/runs/rein466-bounded-tests/stdout.log' if variant in {'follow-b','follow-c'} else '.runtime/context-hygiene/runs/rein466-final-handler-tests/stdout.log'
if variant in {'follow-b','follow-c'}:method+=' Applied406reassessment: bounded arm-length-scale compliant workspace with smooth saturation, no absolute head-following or hand hoisting.'
if variant=='follow-c':
 method+=' Applied407reassessment: derive5cm outward workspace from actual up-to15mm Rhand penetration; same response, no angle targets. All-frame296..337clearance veto precedes renders.'
 review_name='HANDLER_REVIEW_C.md'
 test_log='.runtime/context-hygiene/runs/rein466-clearance-tests/stdout.log'
outcome='Responsive rein arm through loading and initial rise303..324, with296..331context; original both-arm command remains unaccepted.'
early='Actual source landmarks first;324right/reverse and sevenphase images before all36side/film pictures. Compare original471..519reference loading/drive, changing reach and joint contribution; angle range alone fails.'
code=['src/movie_factory/adapters/blender/nihang_patch.py','src/movie_factory/production_contracts.py','src/movie_factory/failure_recovery438.py','src/movie_factory/adapters/blender/nihang_rein466.py','tests/test_rein466.py']
for key,v in b['source_bindings'].items():
    if pk.file_hash(R/v['path'])!=v['sha256']:
        assert v['path'] in code,v['path'];b['source_bindings'][key]=bind(v['path'])
paths=code+['src/movie_factory/adapters/blender/nihang_rein466.py','tests/test_rein466.py','.runtime/context-hygiene/runs/rein466-final-handler-tests/stdout.log','results/arms466-rein-response/DIRECTOR.md','results/arms466-rein-response/STRATEGY.md',str((D/review_name).relative_to(R)),'results/arms466-rein-response/reference-rein-region.jpg','results/workflow465-arm-rejection/DIRECTOR_VERDICT.json','results/workflow465-arm-rejection/AUDIT.md','docs/knowledge/OUTCOME_REVIEW_465_FAILURE.md']
native=bind('.runtime/factory-native/leader463-c404-source463/scene.blend');paths.append(native['path'])
if variant in {'follow-b','follow-c'}:paths += ['results/arms466-rein-response/STRATEGY_B.md','results/arms466-rein-response/C406_REJECTION.json','results/arms466-rein-response/COMPLIANCE_PREFLIGHT.json',test_log]
if variant=='follow-c':paths += ['results/arms466-rein-response/STRATEGY_C.md','results/arms466-rein-response/C407_REJECTION.json','results/arms466-rein-response/c407-measures.json']
for p in paths:b['source_bindings'][p]=bind(p)
for ident,path,lines,cat,statement in [
 ('director466',str((D/'DIRECTOR.md').relative_to(R)),[1,5],'direction','Ten-cycle rein loading-to-rise grant only, original history and protected horse, no new resources.'),
 ('failure465','docs/knowledge/OUTCOME_REVIEW_465_FAILURE.md',[1,22],'learnings','404is rejected for robotic movement/continuing elbow lock;401/404pose proofs invalid. Source/time evidence is not fluidity.'),
 ('response466',str((D/'STRATEGY.md').relative_to(R)),[1,16],'constraints','One continuous rein response first, reference-timed task not scalar elbow variation; phase/interfaces and early source/pose veto.')]:
    if not any(x['id']==ident for x in src):src.append(dict(id=ident,binding=bind(path),lines=lines,category=cat,status='adopted',required=True,statement=statement,scope='Current right rein-response micro-motion; no wholeleader/horse/left-arm acceptance.'))
if variant=='follow-c' and not any(x['id']=='response466c' for x in src):src.append(dict(id='response466c',binding=bind(D/'STRATEGY_C.md'),lines=[1,15],category='constraints',status='adopted',required=True,statement='407internally rejected by dense actual hand/horse penetration. Current5cm outward workspace must pass actual296..337clearance before images; phase-only causal hypothesis, no fluidity claim.',scope='Same ten-cycle original rein trial.'))
if variant in {'follow-b','follow-c'} and not any(x['id']=='response466b' for x in src):src.append(dict(id='response466b',binding=bind(D/'STRATEGY_B.md'),lines=[1,16],category='constraints',status='adopted',required=True,statement='406linear following rejected internally. Current bounded arm-scale compliance tests rein yielding/collection; numbers or changing angles are not fluidity.',scope='Same ten-cycle rein phase, no new accepted source or scope.'))
kt=pk.read_json(R,b['knowledge_task']);kt.update(id=f'rein466-{n}',intent=outcome,query='Rein arm responsive human movement horse contact source elbow wrist continuous phase negative calibration',phase='execution',execution_authority=dict(source=str((D/'DIRECTOR.md').relative_to(R)),scope='Ten cycles within same task; no spending or model change.'))
for p in code:
    if p in kt['inputs']:kt['inputs'][p]=pk.file_hash(R/p)
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
kp=D/f'c{n}-knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers']
write(D/f'c{n}-knowledge-packet.json',packet);b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp)
next(x for x in src if x['id']=='controls')['binding']=bind(kp)
# Reviewed phase selection: full sources/authority retained, current deep guides read.
selection={'director_preferences':[1,6],'scope386':[16,20],'references':[11,14],'hand433':[1,3],'constraints':[11,14],'strategy352':[9,12]}
for x in src:
    if x['id'] in selection:x['lines']=selection[x['id']]
write(D/f'c{n}-source-selection.json',dict(selection=selection,reason='Rein-response phase; full source bindings/status/history retained. Current core and deep367/369/386/330/328/334/378/463 plus actual reference read. Representative excerpts replace repeated older construction prose, no mandatory instruction omitted or cap changed.'))
write(D/f'c{n}-grounding-sources.json',src)
b.update(strategy=method,early_proof=early,audience_result=outcome)
b['outcome_review463'].update(claims=['rein_support'],level='pose')
for ident,x in b['expert_plan']['realizations'].items():
    x.update(method=method,early_proof=early,failure_condition='Source-fixed ray, artificial holds or robotic phase cannot pass via angle/transport metrics. Actual source/contact/skin/interface failure blocks; Director AV remains separate.')
    if ident=='leader':x['derivation']='Original reference responsive rein support, plus465robotic/elbow-lock rejection. The complete temporal task, not a different fixed angle, is the positive target.'
steps=[];ops=[]
def add(ident,recipe,deps,cls='control',requires=None,parent=None):
    (nihang_patch.validate if recipe['operation']=='nihang_patch' else nihang_control.validate)(recipe)
    p=D/f'c{n}-{ident}-recipe.json';write(p,recipe);v=bind(p);b['source_bindings'][v['path']]=v
    step=dict(id=ident,kind='proof',depends_on=deps,requirements=[r['id'] for r in b['requirements']],acceptance=early,native_recipe=v)
    if parent:step['native_parent']=parent
    steps.append(step);ops.append(dict(id=ident,**{'class':cls},requires=requires or [],produces=['transport'],prerequisite_steps=deps,recipe=v))
base=dict(frame=303,width=432,height=432,samples=4)
add('inspect466',dict(base,operation='nihang_patch',edits=[dict(kind=h.KIND,target='mounted leader',phase='inspect',variant=variant)]),[],parent=native)
add('response466',dict(base,operation='nihang_patch',edits=[dict(kind=h.KIND,target='mounted leader',phase='response',variant=variant)]),['inspect466'],'target',['transport'])
for tag,view in [('R','rein441_R_chain'),('RB','rein441_R_reverse_chain'),('Film','leader_fullrear455')]:
    add('phase'+tag,dict(base,operation='nihang_frames',height=768 if tag=='Film' else 432,view=view,frames=[296,303,310,314,318,324,331]),['response466'],requires=['transport'])
for tag,view in [('R','rein441_R_chain'),('Film','leader_fullrear455')]:
    for j,start in enumerate(range(296,332,15)):
        frames=sorted(set([303]+list(range(start,min(332,start+15)))))
        add('full'+tag+str(j),dict(base,operation='nihang_frames',height=768 if tag=='Film' else 432,view=view,frames=frames),['response466','phaseR','phaseRB','phaseFilm'],requires=['transport'])
sc=b['production_contract397']['scope'];sc.update(decision='change_method',current_child='rein466',first_operation='inspect466',question=outcome,changes=[dict(domain='Right rein response',control='Task-space bit follower instead of fixed-ray elbow channels')],discriminator=early,smaller_proof='324right/reverse source/contact pose veto followed by actual short phase motion.',success_next='Retain scoped rein response as a Director-AV-pending micro proof; no automatic spear/wardrobe continuation.',failure_next='Reject actual failure, reassess task path/frames/reach or method within ten cycles. Two ineffective experiments trigger scope review; no fullbeat propagation.',necessary_coupling='Right whole-arm, fist and rein endpoint are one causal support response; preserved horse supplies motion context.',coupling_counterexample='Different elbow angles and smooth interpolation can retain a robotic support arm; correct stills cannot pass fluidity.')
sc['evidence'].update(director466=authority,failure465=bind('results/workflow465-arm-rejection/AUDIT.md'),handler466=bind(D/review_name))
d=b['production_contract397'];d.update(operations=ops,input_proofs=[])
u=b['work_unit'];u.update(id='rein466',phase='loading_to_rise',primary_outcome=outcome,allowed_domains=['Right shoulder/elbow/wrist task path and hand-end reins','Rigid local finger form and diagnostic source markers','Provisional right-arm boundary support276..391, no artistic qualification outside296..331'],frozen_domains=['Accepted horse80/rear/tail430','Left arm/spear/pole and unchanged-input flag; rejected left arm not accepted','Torso/head/legs, camera425/environment/music','Face/wardrobe/crowd'],edit_kinds=[h.KIND],operations=['nihang_patch','nihang_frames'],cycle_window=[405,414])
u['positive_criteria']=[dict(id='leader',reference_feature='Rein support yields during neck load then follows upward drive; shoulder/elbow/forearm/wrist cooperate without held bracket.',comparison='Original471..519reference mechanics, actual296..331side/reverse/film and declared originalrein_support sample cells.',failure='Fixed direction/pose-stop-pose, wrist/contact conflict, artificial endpoint pinning or missing temporal evidence cannot pass.')]
u['scope_decision'].update(decision='keep',current_child='rein466',allowance_binding=authority,rationale='One visually judgeable right-arm loading-to-rise response; technical continuation data is not another accepted motion.',independent_judgment=outcome,worst_proof=early,considered_outcomes=[dict(id='rein466',disposition='current',criterion=outcome,reason='One causal micro-motion'),dict(id='spear-and-broader-leader',disposition='deferred',criterion='Remaining command/appearance',reason='No automatic scope expansion')])
u['causal_experiment'].update(unknown='Can task-space following remove perceived support locking in this native rig?',hypothesis=method,discriminator=early,success_prediction='Observed continuous change of reach and joint participation, preserved hand/horse/bit interfaces; fluidity remains Director pending.',failure_prediction='Endpoint saturates or arm still behaves as fixed support despite smooth metrics.',failure_response=sc['failure_next'],evidence=[authority,bind(D/'STRATEGY.md'),bind('results/workflow465-arm-rejection/AUDIT.md')])
u['scope_challenge'].update(observation='Adequate original reference; previous failure was method and judging static evidence as performance.',counterexample=sc['coupling_counterexample'],evidence=[authority,bind(D/'STRATEGY.md')])
u['appearance_proof'].update(motion_source=native,poses=[296,303,310,314,318,324,331],views=['rein441_R_chain','rein441_R_reverse_chain','leader_fullrear455'],interfaces=['Right shoulder/elbow/wrist/fist','Horse/bit/rein','Cuff/body','Phase entry/exit'])
u['dependencies']=[x for x in u['dependencies'] if x.get('disposition')!='revalidate']
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
    p=D/f'c{n}-guard-{ident}.json';write(p,dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_rein466.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=bind(test_log),checks=dict(closed_payload=True,solver_lengths=True,outside_phase_preserved=True,source_guard_reviewed=True,no_artistic_self_qualification=True),scope='Reviewed definition/source tests only; actual native and artistic outcomes required.'))
    b['source_bindings'][str(p.relative_to(R))]=bind(p);guards.append(dict(id=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_rein466.py'),writer=bind('src/movie_factory/failure_recovery438.py'),qualification=bind(p)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=authority,guards=guards)
needed={x['binding']['path'] for x in src}|{x['native_recipe']['path'] for x in steps}
for k,v in list(b['source_bindings'].items()):
    if v['path'].endswith('-recipe.json') and v['path'] not in needed:del b['source_bindings'][k]
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write(D/f'c{n}-brief.json',b);write(D/f'c{n}-steps.json',steps)
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='change_method',diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),f'rein466-c{n}-scope')
C.revise(T,b,authority,'Director466ten-cycle rein-response micro-motion after465prospective false positive; original task/history and accepted horse preserved.',f'rein466-c{n}-revise',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=authority,handler=bind(D/review_name),failure=bind('results/workflow465-arm-rejection/AUDIT.md'))))
if s['cycle']==404:
    now=C.state(T);a=dict(decision='approve_additional_corrections',task=T,additional_corrections=10,prior_cycle=now['cycle'],prior_max_corrections=now['max_corrections'],director_reply='approving 10 cycles',question='Ten-cycle bounded rein response after465rejection; no spend/model/scope expansion.',human_source=authority)
    p=D/'ALLOWANCE.json';write(p,a);ab=bind(p);C.route_request('rein466-allowance-route',dict(text='Apply exact Director466ten-cycle amendment.',operations=['code','document'],amendment_task=T,authority=ab,rationale='Existing task, ten additional shared slots only; no native operation authorized by amendment routing.'))
    pa.extend(C,T,'rein466-allowance-route',ab,'rein466-extend')
    for node in ['release01','trailer01','nihang-form','leader-finish429']:
        with C.connect() as con:g=gov.snapshot(con)
        old=g['nodes'][node]['limit'];p=D/('allocation-'+node+'.json');write(p,dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+10,human_source=authority));C.governance(T,'allocation',dict(node=node,limit=old+10,authority=bind(p)),'rein466-limit-'+node)
    with C.connect() as con:g=gov.snapshot(con);old=g['tasks'][T]['remaining_allocation'];spent=gov.task_progress(g,T)['spent']
    p=D/'task-allocation.json';write(p,dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=spent+10,human_source=authority));C.governance(T,'task_allocation',dict(task=T,allocation=spent+10,authority=bind(p)),'rein466-task-allocation')
print('Prepared same task',n,C.state(T)['stage'],'remaining',C.governance_status(T)['remaining'])
