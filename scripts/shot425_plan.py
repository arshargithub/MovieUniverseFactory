"""Same-task, two-slot camera correction; no allowance reset or actor edits."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,production_governance as gov
R=Path.cwd();O=R/'results/shot425';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);b=copy.deepcopy(s['brief']);cycle=s['cycle']+1
assert cycle<=325

def bind(p):return dict(path=p,sha256=pk.file_hash(R/p))
def write(n,x):p=O/n;p.write_text(json.dumps(x,indent=2)+'\n');return bind(str(p.relative_to(R)))
src=copy.deepcopy(s['direction']['context_sources'])
for x in src:
 if x['id']=='continuity423':x['lines']=[18,19]
 if x['id']=='director411':x['lines']=[6,10] # Retained historical method, not current camera construction authority.
for ident,p,cat,statement,lines in [('director425','results/shot425/REQUEST.md','direction','Lower and shift camera left, with less obliquity; commanding and flattering horse/leader. Same two remaining camera slots.',[1,3]),('handler425','results/shot425/HANDLER_REVIEW.md','constraints','New named camera only; original actor, material, motion, light and tail frozen.',[3,3])]:
 if not any(x['id']==ident for x in src):src.append(dict(id=ident,binding=bind(p),category=cat,status='adopted',required=True,statement=statement,scope='425 close-angle correction, existing324..325 camera authority only.',lines=lines))
basepaths=[x['binding']['path'] for x in src if x['id']!='controls']+['.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','src/movie_factory/adapters/blender/nihang_control.py','src/movie_factory/adapters/blender/shot_camera425.py','results/shot425/camera-case.json','scripts/shot425_plan.py','results/shot424/outputs.json','results/shot424/reuse-proof.json','results/shot424/LEARNINGS_FORWARD.md','results/shot424/TECHNICAL_REVIEW_LIMIT.json']+[r['binding']['path'] for r in b['references']]
sb={p:bind(p) for p in dict.fromkeys(basepaths)}
kt=dict(id='shot425-lower-left',operation='render',entities=['nihang_horse','nihang_leader','sikh_camera','renderer','punjab_night'],query='lower more frontal commanding camera same scene source reuse revealing chest descent framing contact',intent='More commanding and flattering lower, camera-left, less-oblique leader rear coverage; all action and other footage frozen.',phase='execution',inputs={p:v['sha256'] for p,v in sb.items()},open_decisions=[],execution_authority=dict(source='results/shot425/REQUEST.md',scope='Original task two remaining324..325 camera slots only; no new spend/actor/tail/motion.'),max_context_characters=60000,preserve_accepted_artifact='1004ed9f2e06d2eafb008c925eb9d266e8a13b8603086020e28d19e3b606722b')
kb=write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);write('knowledge-packet.json',packet);assert packet['dispatch_ready'],packet['blockers'];sb[kb['path']]=kb
next(x for x in src if x['id']=='controls')['binding']=kb
for x in src:sb[x['binding']['path']]=x['binding']
b.update(intent=kt['intent'],audience_result='A lower, more frontal view makes the powerful rear and mounted leader feel commanding, in the established hill/torch/night setting.',strategy='Move only the camera roughly1m to its left and0.85m down; prove whole horse/spear/torch, face and chest339 in six source poses, then render only294..367 and replace that interval in both424 music cuts.',early_proof='Actual720portrait294/313/333/339/342/367 before dense rendering; compare current424 framing and original80 body presentation.',scope='425 close-camera correction only, two existing slots324..325. Original80 actor/action/tail,424 other pictures and both soundtracks frozen.',exclusions='No anatomy, actor performance, tail, environment/light/material/identity change, spending/cloud/upload or model escalation.',source_bindings=sb,knowledge_task=kb['path'],knowledge_digest=packet['packet_digest'])
criteria={
'preservation':'Original80 geometry/action/world/material/light/tail and protected masters unchanged; camera only.',
'geography':'424 approach and shared-space bridge preserved exactly in source; their hill/torch/night relationship retained in close shot.',
'bridge':'Existing293-to294 and367-to368 interfaces retain action chronology; no repeated/retimed frames or changed sound.',
'leader':'Lower, camera-left, less-oblique whole-horse view feels commanding and flattering. Horse/hooves/spear/full torch fit; leader face remains readable; chest339 no worse than approved80 presentation.',
'reuse':'Only294..367 rendered; every other424 source frame and original audio reused. Pashtun remains unchanged.',
'director_av':'Director full-speed judgment of commanding appearance, cut continuity and complete audiovisual effect.'}
for q in b['requirements']:q['criterion']=criteria[q['id']]
for r in b['references']:
 sb[r['binding']['path']]=r['binding']
cur='.runtime/factory-native/shot424-c323-leader-proof/frame.png';sb[cur]=bind(cur)
r=dict(id='current_high_view',binding=bind(cur),role='source_evidence',authority='Director425 requests a lower, less offset view.',scope='Current camera comparator only; original body/action remain protected.',fidelity='Compare screen angle, face/body proportions, wholehorse and torch framing.',allowed_variation='Camera position, aim and lens only.',not_authority='No actor repair, action change or new release acceptance.',aspects=[dict(id='angle',instruction='Make a visibly lower and more frontal commanding view; no merely renamed old view.',requirements=['leader'])]);b['references'].append(r)
b['reference_plan']={r['id']:dict(reference_digest=pk.digest(r),application='Use exact declared source role; compare new camera against current425 direction, retain original accepted action.') for r in b['references']}
# Keep established scene/action readiness; their roles remain sufficient for this camera-only change.
for v in b['reference_readiness']['decisions'].values():v['reopen_when']='New actual camera cannot preserve flattering accepted-body presentation or required scene anchors.'
b['reference_mapping']={q['id']:['staging','action'] for q in b['requirements']}
for k,v in b['expert_plan']['realizations'].items():
 v.update(derivation=criteria[k],reference_ids=[r['id'] for r in b['references']],method=b['strategy'],early_proof=b['early_proof'],failure_condition='Unflattering perspective, chest distortion made prominent, face blocked, cropped horse/spear/torch, source drift or discontinuous cut.',reopen_when='Director rejects angle or actual pose/encoded interface fails.')
b['expert_plan']['beat_intents']={'exchange':kt['intent']};b['expert_plan']['beats'][0].update(audience_read=b['audience_result'],framing='Only closer leader294..367 changes; all other camera coverage frozen.')
b['expert_plan']['challenge']=dict(plan_digest='__PARENT_COMPUTES__',intent_coverage={'exchange':dict(reason='One commanding close-view correction, no adjacent asset polish.',requirements=list(criteria))},cross_discipline_conflicts='Lower camera can expose chest; more frontal view can occlude face with spear. Actual six-pose proof first.',omission_probe='Check horse power, visible leader, full torch/spear margins, chest339 and both cut interfaces.',scope_tradeoff='Only leader close coverage, no repeat of approach/bridge work.',open_issues=[])
b['knowledge_mapping']={x['id']:dict(requirements=['preservation','leader','reuse'],reason='Camera-only source reuse: apply relevant visible interfaces and known failures, preserve accepted primary motion; no wider asset readiness inferred.') for x in packet['obligations']}
steps=[];ops=[]
def add(name,recipe,deps,cls,requires,produces,parent=None):
 rb=write(f'c{cycle}-{name}-recipe.json',recipe);sb[rb['path']]=rb;q=dict(id=name,kind='proof' if cls=='control' else 'build',depends_on=deps,requirements=list(criteria),acceptance='Actual source-bound camera proof or source-preserving dense render; no automatic AV pass.',native_recipe=rb)
 if parent:q['native_parent']=bind(parent)
 steps.append(q);ops.append(dict(id=name,**{'class':cls},requires=requires,produces=produces,prerequisite_steps=deps,recipe=rb))
base=dict(width=720,height=1280,samples=16)
add('source',dict(base,operation='nihang_save',frame=333),[],'control',[],['transport'],'.runtime/factory-native/sikh373-motion-c80-contact/scene.blend')
add('leader-proof',dict(base,operation='nihang_frames',frame=333,frames=[294,313,333,339,342,367],view='shot425_leader'),['source'],'control',['transport'],['transport','pose_form'])
for start in range(294,368,15):
 fs=list(range(start,min(start+15,368)))
 if 333 not in fs:fs.append(333)
 add(f'leader-finish-{start}',dict(base,operation='nihang_frames',frame=333,frames=sorted(fs),view='shot425_leader'),['leader-proof','source'],'finish',['pose_form'],['transport'])
u=b['work_unit'];u.update(id=f'camera425-c{cycle}',phase='commanding_close_view',primary_outcome=kt['intent'],positive_criteria=[dict(id='leader',reference_feature=criteria['leader'],comparison='Actual new six poses versus current424 high view and accepted80, then complete encoded passage.',failure='Not visibly lower/less oblique or more commanding, chest/face/frame-margin failure.')],cycle_window=[324,325])
u['scope_decision'].update(current_child='commanding_close_view',rationale='Only the closer angle is being corrected. Camera, whole horse and leader/props are coupled.',worst_proof=b['early_proof'],integration_proof='Two complete music cuts; only294..367 replaced.',allowance_binding=bind('results/shot425/REQUEST.md'))
u['causal_experiment'].update(unknown='Can the requested lower/camera-left view flatter the original horse while retaining clean chest/face and scene anchors?',hypothesis='A modest0.85m drop and1m camera-left move reduces obliquity and increases commanding presence without actor changes.',discriminator=b['early_proof'],success_prediction=criteria['leader'],failure_prediction='View is unflattering, chest or spear obscures leader, or torch/hooves clip.',failure_response='Use only the one remaining camera correction after actual failed proof; no anatomy work or automatic grant.',evidence=[bind('results/shot425/REQUEST.md')])
u['scope_challenge'].update(observation='One view outcome with essential body/leader/prop context, not a geometry task.',counterexample='A dramatic low shot that exposes malformed chest or hides the leader still fails.',evidence=[bind('results/shot425/REQUEST.md')])
scope=b['production_contract397']['scope'];scope.update(current_child='commanding_close_view',question=u['causal_experiment']['unknown'],first_operation='source',success_next='Render only294..367 and integrate two unchanged-timing music cuts.',failure_next='Reject actual profile and use remaining325 once, or stop with evidence; preserve all source actors.',smaller_proof='Entry294 and worst descent339 from requested new perspective.',discriminator=b['early_proof'],changes=[dict(domain='coverage',control='one_source_bound_camera425')],evidence={'request':bind('results/shot425/REQUEST.md'),'handler':bind('results/shot425/HANDLER_REVIEW.md')})
d=b['production_contract397'];d['operations']=ops;d['input_proofs']=[]
for x in d['criteria']:x['anchor']=criteria[x['id']];x['profile']='shot425 720portrait EEVEE16';x['references']=[r['id'] for r in b['references']]
b=ep.seal_planner_response(b);write(f'c{cycle}-brief.json',b);write(f'c{cycle}-steps.json',steps);wf.validate_brief(R,b,'production','local_native')
c.revise(T,b,bind('results/shot425/REQUEST.md'),'Director425 requests lower, camera-left and less offset close coverage. Same original task and two remaining camera slots; original masters/performance/other footage frozen.',f'shot425-c{cycle}-reframe',grounding=dict(context_sources=src,reason='New camera intent; reviewed/tested named425 handler. All historical source roles retained; no native rights or body/motion scope change.',evidence={'request':bind('results/shot425/REQUEST.md'),'handler':bind('results/shot425/HANDLER_REVIEW.md')}))
with c.connect() as con:sv=gov.snapshot(con);pr=gov.task_progress(sv,T);old=sv['reviews'].get(T,{})
a=dict(node='camera-coverage424',limit=pr['remaining'],operations=['construction','native_transport','review','key_pose_render','motion_preview'],recipes=[pk.digest(pk.read_json(R,x['recipe']['path'])) for x in ops],acknowledges_retirement=True,new_variants=False,renew_automatically=False);ab=write(f'c{cycle}-scope-authority.json',dict(decision='approve_governance_exception',task=T,assignment=a,human_source=bind('results/shot425/REQUEST.md'),scope='Exact remaining425 camera recipes only; no new allocation or retired anatomy restart.'))
c.governance(T,'exception',dict(assignment=a,authority=ab),f'shot425-c{cycle}-camera-scope')
effects={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()};c.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=scope,effect_counts=effects,next_operation='source',next_operation_binding=ops[0]),f'shot425-c{cycle}-scope')
print('Prepared',c.state(T)['cycle'],c.state(T)['planning_step'])
