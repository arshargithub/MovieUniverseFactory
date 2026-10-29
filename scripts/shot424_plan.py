"""Camera-only continuation with retained original counters and governance."""
from pathlib import Path
import copy,json,sys
from movie_factory import production_workflow as wf, production_knowledge as pk
from movie_factory import production_governance as gov, production_allowance as pa
from movie_factory import planning_pipeline as pp, expert_planning as ep

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/shot424'
TASK='sikh335-supporting-appearance';c=wf.Controller(ROOT,'.runtime/factory-entry.sqlite3')
SOURCE='.runtime/factory-native/sikh373-motion-c80-contact/scene.blend'
def bind(p):return dict(path=p,sha256=pk.file_hash(ROOT/p))
def write(n,v):
 p=OUT/n;p.write_text(json.dumps(v,indent=2)+'\n');return bind(str(p.relative_to(ROOT)))
def action(name,data):return c.governance(TASK,name,data,'shot424-'+name+'-'+data.get('node',data.get('task','camera')))

s=c.state(TASK);src=copy.deepcopy(s['direction']['context_sources'])
for x in src:x['binding']=bind(x['binding']['path'])
for ident,path,category,statement in [
 ('director424','results/shot424/APPROVAL.md','direction','Ten camera-continuity cycles, accepted rearing frozen, tail parked.'),
 ('continuity423','results/shot423/CONTINUITY_PROPOSAL.md','learnings','Diagnostic-camera reuse failed spatial continuity; prove connected staging and night landmarks.'),
 ('rear_approval423','results/shot423/REARING_APPROVAL.json','references','Director approves exact displayed422 rearing performance, not camera continuity or whole scene.'),
 ('camera_handler424','results/shot424/HANDLER_REVIEW.md','constraints','Reviewed closed camera transport; no actor/light/material/pose edits, scoped frame windows.'),
]:
 if not any(x['id']==ident for x in src):src.append(dict(id=ident,binding=bind(path),category=category,status='adopted',required=True,statement=statement,scope='Director424 camera-continuity scope only; preserve original task/history.'))

# Explicit scoped excerpts: preserve source records/history while reading the
# camera-relevant clauses. Full originals remain bound, never silently truncated.
for x in src:
 if x['id']=='film_language':x['lines']=[25,25]
 if x['id']=='scope386':x['lines']=[16,33]
 if x['id']=='continuity423':x['lines']=[15,17]
 if x['id']=='rear_approval423':x['lines']=[18,20]
 if x['id']=='camera_handler424':x['lines']=[3,7]

paths=[x['binding']['path'] for x in src]+[SOURCE,'src/movie_factory/adapters/blender/nihang_control.py','src/movie_factory/adapters/blender/shot_camera424.py','scripts/shot424_plan.py','results/shot424/camera-case.json','results/shot423/approach-reverse.jpg','results/horse422/final-encoded-review.jpg','.runtime/art-direction/sikh373-review-c80/full-rear-with-landing.mp4','.runtime/art-direction/series01-sikh319/movie-19/frames/frame-0276.png','docs/knowledge/CURRENT_PRODUCTION_STATE.md','.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4']
sb={p:bind(p) for p in dict.fromkeys(paths) if p!='results/shot424/knowledge-task.json'}
kt=dict(id='shot424-camera-coverage',operation='render',entities=['nihang_horse','nihang_leader','sikh_camera','renderer','punjab_night'],query='camera geographic continuity same night hill leader eyelines accepted horse motion source reuse no anatomy work',intent='Connect motorcycle approach/greeting to accepted leader rear in one place; original action/tail/body unchanged.',phase='execution',inputs={p:v['sha256'] for p,v in sb.items()},open_decisions=[],execution_authority=dict(source='results/shot424/APPROVAL.md',scope='Ten shared camera-continuity corrections316..325 only; no new spend/model/asset motion.'),max_context_characters=60000,preserve_accepted_artifact='1004ed9f2e06d2eafb008c925eb9d266e8a13b8603086020e28d19e3b606722b')
kb=write('knowledge-task.json',kt);packet=pk.task_packet(ROOT,kt);write('knowledge-packet.json',packet);assert packet['dispatch_ready'],packet['blockers'];sb[kb['path']]=kb
next(x for x in src if x['id']=='controls')['binding']=kb
for x in src:sb[x['binding']['path']]=x['binding']

reqs=[]
specs={
 'preservation':('Original80 geometry, pose/action/world, rider, tack and tail unchanged. Camera-only rendering; protected masters hash-identical.',['technical','authority']),
 'geography':('Approach makes mounted leader on screen-left hill readable against sky, with crowd and rider in shared geography.',['image','technical']),
 'bridge':('After greeting, foreground rider/bike, middle crowd and leader on hill establish an exchange without crossing the established line.',['image','technical']),
 'leader':('Front-three-quarter whole horse retains approved rearing silhouette and readable chest at339; night sky/crest/torch match established location.',['image','technical']),
 'reuse':('Only affected coverage rendered; Pashtun and unchanged Sikh footage reused, existing music/action timing retained.',['technical','authority']),
 'director_av':('Connected whole passage at original speed, perceptible geography/response and seamless music/effects; Director full-speed judgment.',['direct_motion','direct_audio']),
}
for k,(text,modes) in specs.items():reqs.append(dict(id=k,criterion=text,modes=modes,director_av=k=='director_av'))
ids=list(specs)
refs=[]
for ident,path,role,linked,extra in [
 ('accepted_rear','.runtime/art-direction/sikh373-review-c80/full-rear-with-landing.mp4','faithful_motion',['preservation'],{'time_range_seconds':[0,92/24],'unit_required':True}),
 ('story_night','.runtime/art-direction/series01-sikh319/movie-19/frames/frame-0276.png','accepted_quality',['leader'],{}),
 ('spatial_source','results/shot423/approach-reverse.jpg','source_evidence',['geography','bridge'],{}),
 ('disconnected_cut','results/horse422/final-encoded-review.jpg','negative_control',['leader','bridge'],{}),
]:
 refs.append(dict(id=ident,binding=bind(path),role=role,authority='Director423/424 approval/proposal and exact existing source evidence.',scope='Performance source, scene/night anchors or failed continuity comparator as explicitly labeled.',fidelity='Accepted action timing exact; new camera geometry must preserve location and evaluate actual visibility.',allowed_variation='Camera coverage only within this finite grant.',not_authority='No universal anatomy, leader/crowd finish, tail changes or release approval.',aspects=[dict(id='application',instruction='Preserve this source role and compare actual new coverage; no asset readiness inference.',requirements=linked)],**extra))

needs=[dict(id='staging',purpose='staging',question='How do rider/crowd/hill leader relate and remain recognizable across shots?',critical=True,coverage=['scene']),dict(id='action',purpose='motion_mechanics',question='Which action and timing must be retained?',critical=True,coverage=['accepted_action'])]
ready=dict(version=1,scope=dict(version=1,id='camera424',kind='production',needs=needs),decisions={})
for need,rid,label,observation in [('staging','spatial_source','scene','Existing approach establishes leader upper-left and crowd middle; current tiny silhouette and422 field background fail clear continuity.'),('action','accepted_rear','accepted_action','Complete original276..367 action approved; framing may change, pose/timing may not.')]:
 ref=next(x for x in refs if x['id']==rid);ready['decisions'][need]=dict(decision='reuse_existing',status='sufficient',reason='Existing source establishes the intended relationship/action; actual new framing is the early proof, not assumed.',reopen_when='Source cannot establish required pose/position, or new proof contradicts it.',references=[dict(id=rid,origin='accepted_asset',observation=observation,governs='Current labeled need only.',excluded_authority='No inferred hidden-view acceptance, new choreography or universal anatomy.',provenance='Existing Director-reviewed local production evidence.',rights_use='reference_only',coverage={label:observation},evidence=[ref['binding']])])

cycle=316 if s['cycle']==315 else s['cycle'];suffix=f'c{cycle}';steps=[];ops=[]
def add(name,recipe,deps,parent=None):
 rb=write(suffix+'-'+name+'-recipe.json',recipe);sb[rb['path']]=rb
 q=dict(id=name,kind='proof',depends_on=deps,requirements=ids,acceptance='Actual camera/coverage/source proof; no automatic artistic or AV pass.',native_recipe=rb)
 if parent:q['native_parent']=bind(parent)
 steps.append(q);ops.append(dict(id=name,**{'class':'control'},requires=['transport'] if deps else [],produces=['transport'],prerequisite_steps=deps,recipe=rb))
base=dict(width=720,height=1280,samples=16)
add('source',dict(base,operation='nihang_save',frame=283),[],SOURCE)
for name,frame,frames in [('approach',96,[84,96,108]),('bridge',283,[276,283,293]),('leader',333,[294,333,339,367])]:
 add(name+'-source',dict(base,operation='nihang_save',frame=frame,view='shot424_'+name),['source'])
 add(name+'-proof',dict(base,operation='nihang_frames',frame=frame,frames=frames,view='shot424_'+name),[name+'-source'])

# Actual representative pose proof must precede dense finish.
for op in ops:
 if op['id'].endswith('-proof'):op['produces']=['transport','pose_form']
for name,selected,start,end in [('approach',96,84,108),('bridge',283,276,293),('leader',333,294,367)]:
 for a in range(start,end+1,15):
  fs=list(range(a,min(a+15,end+1)))
  if selected not in fs:fs.append(selected)
  add(f'{name}-finish-{a}',dict(base,operation='nihang_frames',frame=selected,frames=sorted(fs),view='shot424_'+name),[name+'-proof',name+'-source'])
  ops[-1].update({'class':'finish','requires':['pose_form'],'produces':['transport']})

lenses={'story_performance':['geography','bridge','director_av'],'camera_editorial':['geography','bridge','leader','director_av'],'animation_physics':['preservation','director_av'],'anatomy_contact':['leader'],'effects_environment':['leader'],'sound_music':['reuse','director_av'],'production_reuse':['preservation','reuse']}
beats=[dict(id='exchange',audience_read='A rider greets an identifiable mounted leader, whose accepted rear responds within the same moonlit place.',framing='Approach, shared-space bridge and whole-horse three-quarter view; actual descent339 is first veto test.',lenses={n:dict(applies=True,why='Apply the lens to camera/coverage interfaces; preserve all existing actor/action and music authority.',requirements=lenses[n]) for n in ep.LENSES})]
real={k:dict(beats=['exchange'],lenses=[n for n in lenses if k in lenses[n]],derivation=specs[k][0],origin='director',priority='quality_floor',reference_ids=[x['id'] for x in refs],method='Source-bound perspective camera profiles; representative early frames under saved film EEVEE route, then affected-shot-only render.',interfaces=['rider/crowd/leader line of action','hill crest/torch/night horizon','accepted chest/foreleg view at339','unchanged sound/frame map'],early_proof='Three approach and bridge frames plus leader294/333/339/367 before any dense rendering.',failure_condition='Leader unreadable, spatial/night mismatch, clipped horse, visible chest break or any actor/action drift.',reopen_when='Changed camera/profile/source/render conditions or integrated playback rejection.') for k in ids}
km={o['id']:dict(requirements=['preservation','leader','reuse'],reason='Camera-only use of existing assets: retain known failures and scope limits, revalidate visible interfaces and shared look; no asset reconstruction.') for o in packet['obligations']}
brief=dict(schema=1,route='production',offline_only=False,intent=kt['intent'],audience_result=beats[0]['audience_read'],strategy='Prove mutually connected coverage with source-bound camera-only views; preserve action, retain actual hill/night setting and render only affected shots.',early_proof=real['leader']['early_proof'],scope='Director424 camera coverage only, ten cycles316..325 on original task. Tail/anatomy/performance edits excluded.',exclusions='New primary motion/geometry, tail, identity, assets, paid calls, cloud, publication and unrequested leader/crowd construction.',open_decisions=[],protected=['Original80 and accepted Pashtun masters','Original task counters/failures and retired anatomy method','Primary action/tack/tail and all source actor/light/material data'],source_bindings=sb,knowledge_task=kb['path'],knowledge_digest=packet['packet_digest'],knowledge_mapping=km,requirements=reqs,capabilities={'image':True,'timed_images':True,'technical':True,'authority':True,'direct_motion':False,'direct_audio':False},references=refs,reference_plan={x['id']:dict(reference_digest=pk.digest(x),application='Use exact source only for its labeled performance, place/night or negative-camera role.') for x in refs},reference_readiness=ready,reference_mapping={k:['staging','action'] for k in ids})
brief['expert_plan']=dict(version=1,beat_intents={'exchange':kt['intent']},beats=beats,realizations=real,challenge=dict(plan_digest='__PARENT_COMPUTES__',intent_coverage={'exchange':dict(reason='Camera continuity is the one outcome; tail parked and rearing accepted.',requirements=ids)},cross_discipline_conflicts='Lower camera can expose chest; actual339 veto before motion rendering. EEVEE look must be inspected, not assumed.',omission_probe='Check approach phone-size readability, line of action, horse/flag frame margins, night background and music boundary.',scope_tradeoff='One shared coordinate/camera coverage unit; no simultaneous anatomy or tail improvement.',open_issues=[]))
u=dict(version=2,id='camera424-'+suffix,task=TASK,discipline='motion',phase='spatial_coverage',primary_outcome=kt['intent'],reference='accepted_rear',allowed_domains=['temporary_camera_profile','named_coverage_render_settings'],frozen_domains=['primary_actor_geometry_material_lights','horse_and_rider_action','tail','original_masters','history_and_retirements'],positive_criteria=[dict(id=k,reference_feature=specs[k][0],comparison='Actual new intended-framing images versus423 source/negative control and approved original rear.',failure='Unreadable relationship, night mismatch, missing body or exposed chest defect.') for k in ['geography','bridge','leader']],boundaries=[dict(id='approach_to_stop',state=['pose','velocity','contacts'],consumer='Unchanged original109..275 motorcycle stop/greeting'),dict(id='response_to_crowd',state=['pose','velocity','contacts'],consumer='Unchanged crowd source357 onward after accepted367')],negative_controls=[dict(id='disconnected422',binding=bind('results/horse422/final-encoded-review.jpg'),expected='FAIL',failure='Leader small during approach; new rear field wall breaks apparent location.')],calibration={'disconnected422':dict(verdict='FAIL',observation='Director423 rejects actual continuity;423 existing-source inspection corroborates sky/field mismatch.')},operations=['nihang_save','nihang_frames'],edit_kinds=['none_camera_only'],cycle_window=[316,325],scope_decision=dict(decision='keep',rationale='One spatial relationship across three views; isolated camera success previously failed the exchange.',independent_judgment='Recognizable shared place and relationship can be judged from linked coverage.',coupled_context='Rider, crowd, leader and hill/light anchors must coexist across the cut.',worst_proof='Leader339 at new view and approach96 readability.',integration_proof='Complete joined passage and both full music cuts.',considered_outcomes=[dict(id='spatial_coverage',criterion='Connected scene across views',disposition='current',reason='Primary requested outcome'),dict(id='accepted_horse_motion',criterion='Original accepted action unchanged',disposition='coupled',reason='Camera must not undo it'),dict(id='tail',criterion='Tail correction',disposition='deferred',reason='Explicitly parked before this camera unit')],parent_task=TASK,allowance_binding=bind('results/shot424/APPROVAL.md')),causal_experiment=dict(unknown='Can camera composition reconnect the scene without actor/anatomy changes?',hypothesis='Readable approach and shared-space bridge with matching night/crest views restore causal continuity.',method_family='camera-coverage424',discriminator=brief['early_proof'],success_prediction='Leader recognizable before cut; closer action belongs to the same hill;339 chest remains acceptable.',failure_prediction='Unreadable leader, field-wall mismatch or unacceptable visible anatomy at new angle.',failure_response='Reject camera profile; change coverage within same ten cycles, no anatomy restart.',failed_alternatives=['422 diagnostic-camera insertion without new coverage'],evidence=[bind('results/shot423/CONTINUITY_PROPOSAL.md')]),scope_challenge=dict(status='PASS',observation='Shared camera line is the coupled control; no actor edits or broad quality waiver.',counterexample='An appealing hero close-up can still fail the connecting wide; test them together.',evidence=[bind('results/shot423/CONTINUITY_PROPOSAL.md')]),dependencies=[dict(id='motion80',binding=bind(SOURCE),interfaces=['pose','contacts','rearing timing'],disposition='preserve',reason='Director-approved action is fixed.')])
brief['work_unit']=u
scope=dict(decision='keep',current_child='spatial_coverage',question=u['causal_experiment']['unknown'],first_operation=ops[0]['id'],success_next='Render only affected coverage and integrate full music cuts.',failure_next='Revise camera profiles within retained finite allocation; do not touch horse anatomy.',smaller_proof='One approach96 and leader339 matched intended-framing pair.',coupling_counterexample='Isolated rear camera422 succeeded as action view but failed scene continuity.',discriminator=brief['early_proof'],prerequisites=['Pinned original80 source','Reviewed camera-only handler and tests','Exact424 ten-cycle authority'],changes=[dict(domain='coverage',control='one_source_bound_camera_profile_set')],invariants=[dict(owner='director',condition='Approved rear/body/tail unchanged'),dict(owner='consumer',condition='Same hill/torch/night and established line of action')],evidence={'proposal':bind('results/shot423/CONTINUITY_PROPOSAL.md'),'handler':bind('results/shot424/HANDLER_REVIEW.md')})
criteria=[dict(id=q['id'],anchor=q['criterion'],assessor='Director AV' if q['director_av'] else 'Agent actual returned frame/source review',cells=['scoped'],kind='judgment' if 'image' in q['modes'] or q['director_av'] else 'evidence',critical=True,coordinate_space='Actual original scene/world and portrait screen',profile='shot424 EEVEE source-bound coverage',references=[x['id'] for x in refs],invalidation='Changed source/camera/profile/action or observed adjacent regression',human_av=q['director_av'],threshold=None,comparator=None) for q in reqs]
brief['production_contract397']=dict(version=1,family='camera-coverage424',capability='nihang-form',criteria=criteria,feature_map={k:['continuous-forequarter-form'] for k in ids},scope=scope,operations=ops,input_proofs=[])
brief=ep.seal_planner_response(brief);write(suffix+'-brief.json',brief);write(suffix+'-steps.json',steps)
wf.validate_brief(ROOT,brief,'production','local_native')

if s['cycle']==315:
 c.revise(TASK,brief,bind('results/shot424/APPROVAL.md'),'Director424 changes next unit to camera continuity; original task and retired anatomy history preserved.', 'shot424-revise',grounding=dict(context_sources=src,reason='423 approves rearing and rejects scene continuity. All historical required sources retained as history;424 is current authority. Handler/current-status changes inspected.',evidence={'proposal':bind('results/shot423/CONTINUITY_PROPOSAL.md'),'handler':bind('results/shot424/HANDLER_REVIEW.md')}))
 ab=write('allowance.json',dict(decision='approve_additional_corrections',task=TASK,additional_corrections=10,prior_cycle=315,prior_max_corrections=315,director_reply='go ahead. 10 cycles approved',question='Execute423 camera-continuity proposal; tail and anatomy parked.',human_source=bind('results/shot424/APPROVAL.md')))
 c.route_request('shot424-allowance-route',dict(text='Apply ten approved camera cycles without resetting original task',operations=['code','document'],amendment_task=TASK,authority=ab,rationale='Exact Director424 scope and315→325 amendment.'))
 pa.extend(c,TASK,'shot424-allowance-route',ab,'shot424-extend',grounding=dict(context_sources=src,knowledge_task=kb['path'],knowledge_digest=packet['packet_digest'],reason='Fresh camera transport/source binding; no anatomy authoring.',evidence={'handler':bind('results/shot424/HANDLER_REVIEW.md')}))
 for node in ['release01','trailer01','nihang-form']:
  with c.connect() as con:snap=gov.snapshot(con)
  old=snap['nodes'][node]['limit'];a=write('allocation-'+node+'.json',dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+10,human_source=bind('results/shot424/APPROVAL.md')));action('allocation',dict(node=node,limit=old+10,authority=a))
 with c.connect() as con:snap=gov.snapshot(con)
 if 'camera-coverage424' not in snap['nodes']:action('node',dict(id='camera-coverage424',kind='family',parent='nihang-form',limit=10,purpose='Director424 camera-only integration, not renewed anatomy crafting.',authority=bind('results/shot424/APPROVAL.md')))
 action('rebind',dict(task=TASK,node='camera-coverage424',authority=bind('results/shot424/APPROVAL.md')))
 with c.connect() as con:snap=gov.snapshot(con)
 old=snap['tasks'][TASK]['remaining_allocation'];a=write('task-allocation.json',dict(decision='approve_task_allocation',task=TASK,old_allocation=old,new_allocation=old+10,human_source=bind('results/shot424/APPROVAL.md')));action('task_allocation',dict(task=TASK,allocation=old+10,authority=a))
if s['cycle']>=318 or (s['cycle']==316 and s['stage']=='BRIEFING'):
 c.revise(TASK,brief,bind('results/shot424/APPROVAL.md'),'Retain all required sources and semantics; remove generated repetitive paraphrases causing packet overflow. No native candidate exists. Charge the same finite grant.', f'shot424-c{s["cycle"]}-technical-revision',grounding=dict(context_sources=src,reason='Source evidence preserved; generated mappings shared rather than restating every source statement.',evidence={'authority':bind('results/shot424/APPROVAL.md')}))
with c.connect() as con:snap=gov.snapshot(con);progress=gov.task_progress(snap,TASK);oldreview=snap['reviews'].get(TASK,{})
effects={k:n+oldreview.get('effect_counts',{}).get(k,0) for k,n in progress['ineffective_interventions'].items()}
c.governance(TASK,'scope_review',dict(task=TASK,decision='keep',diagnostic=scope,effect_counts=effects,next_operation=ops[0]['id'],next_operation_binding=ops[0]),'shot424-'+suffix+'-scope')

g=dict(uses={x['id']:dict(disposition='apply',reason='Apply exact bound source statement and declared scope; current424 camera authority supersedes historical implementation assignments without clearing failures.',implication='Preserve original task, accepted primary action, film look, source roles and failures; apply only to the current camera/visibility interfaces.') for x in src},knowledge_uses={o['id']:km[o['id']]['reason'] for o in packet['obligations']},reconciliation='Camera-first424 grant; no anatomy/tail edits or universal asset approval. Historical anatomy method stays retired; new camera family has only ten new slots and all sunk parent investment.',unresolved=[],reference_readiness=ready)
d=dict(requirements=reqs,beats=beats,derivations={k:{f:v[f] for f in pp.DERIVATION_FIELDS} for k,v in real.items()},context_mapping={x['id']:dict(requirements=ids,reason=g['uses'][x['id']]['reason']) for x in src},knowledge_mapping=km,reference_readiness=ready,reference_mapping=brief['reference_mapping'])
st=dict(brief=brief,steps=steps,method_choice=dict(chosen=brief['strategy'],alternatives='Reusing the422 diagnostic view alone failed continuity; anatomy work is explicitly outside this camera grant.',evidence_status='hypothesis',discriminating_test=brief['early_proof']),resource_scope='Original task ten new316..325 slots, one worker, small EEVEE proofs first. No provider/cloud/new asset or model escalation.',replan_triggers='New camera has unreadable leader, spatial mismatch, chest failure or source drift; reject before dense render.')
for stage,data in [('GROUNDING',g),('DERIVING',d),('STRATEGIZING',st)]:
 state=c.state(TASK)
 if state['planning_step']!=stage:continue
 p=c.packet(TASK);result=dict(input_digest=p['planning_input_digest'],outcome='complete',artifact=data);write(suffix+'-'+stage.lower()+'.json',result);c.submit(TASK,p['actor'],p['ticket'],result,'shot424-'+suffix+'-'+stage)
print('Prepared',c.state(TASK)['cycle'],c.state(TASK)['planning_step'])
