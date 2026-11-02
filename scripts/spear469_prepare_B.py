"""Admit one opening-carry correction within the existing five slots."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,failure_recovery438 as fr,production_governance as gov
from movie_factory.adapters.blender import nihang_spear469 as h,nihang_patch,nihang_control
R=Path.cwd();D=R/'results/spear469-opening-fix';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle']+1
assert n==412 and C.governance_status(T)['remaining']==3
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p))
write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
authority=bind(D/'DIRECTOR.md');b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
code=['src/movie_factory/adapters/blender/nihang_spear469.py','src/movie_factory/adapters/blender/nihang_patch.py','src/movie_factory/production_contracts.py','src/movie_factory/failure_recovery438.py','tests/test_spear469.py']
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:
  assert v['path'] in code,v['path'];b['source_bindings'][k]=bind(v['path'])
native=bind('.runtime/factory-native/rein467-c409-start467/scene.blend')
paths=code+[str((D/k).relative_to(R)) for k in ['DIRECTOR.md','STRATEGY_B.md','HANDLER_REVIEW_B.md','C411_REJECTION.json']]+['results/spear468-reference-opening/REFERENCE_FINDING.json','.runtime/context-hygiene/runs/spear469-B-tests/stdout.log',native['path']]
for p in paths:b['source_bindings'][p]=bind(p)
for ident,path,lines,cat,statement in [('director469',D/'DIRECTOR.md',[1,5],'direction','Explicit correction of468spear-opening mismatch within existing remaining slots; preserve409rein and horse.'),('carry469',D/'STRATEGY.md',[1,17],'constraints','Compact upright carry then downward plant, no preliminary forward reach. Pole/hand coupled; current-input original solver refresh.303+actor/pole state preserved.'),('spear468',Path('results/spear468-reference-opening/CURRENT.md'),[1,11],'learnings','Reference carries spear close to torso; previous forward anticipation is a known mismatch, not accepted frozen context.')]:
 b['source_bindings'][str(path)]=bind(path)
 if any(x['id']==ident for x in src):continue
 src.append(dict(id=ident,binding=bind(path),lines=lines,category=cat,status='adopted',required=True,statement=statement,scope='Opening spear unit only. Existing both-arm task/limits preserved; later command and rein remain AV-pending.'))
selection={'carry469':[1,12],'failure465':[1,10],'start467':[6,9],'lessons361':[44,48],'effects386':[67,74],'strategy361':[1,6],'strategy386':[3,5],'director387':[1,4]}
for row in src:
 if row['id'] in selection:row['lines']=selection[row['id']]
path=D/'STRATEGY_B.md';b['source_bindings'][str(path)]=bind(path);src.append(dict(id='carry469b',binding=bind(path),lines=[1,11],category='constraints',status='adopted',required=True,statement='411source carry was already forward/outward. Bring endpoint inward/back/down, prove positive upright compact support and wrist/body contacts before dense motion.',scope='Same opening spear unit and existing remaining slots; no new resources.'))
write(D/'SOURCE_SELECTION.json',dict(selections=selection,reason='Explicitly read old chest/rein/retro excerpts. Preserve all mandatory IDs/status/roles/full hashes. Selected current applicable rule clauses; old anatomy method and expired grant detail stay archived in full bindings. No cap change or dropped current authority.'))
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='spear469-c412',intent='Compact upright spear carry joining the downward plant without a preliminary forward reach.',query='Mounted spear opening arm shoulder wrist grasp cloth cache reference motion',phase='execution',pending_review=None)
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
kp=D/'c412-knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write(D/'c412-knowledge-packet.json',packet)
b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
outcome='Compact upright spear carry beside torso, followed by a downward plant; no forward-reaching anticipation. Preserve409rein/horse and303+arm/pole motion; whole signal remains unaccepted.'
method='Applied411reassessment: move source289carry endpoint inward/back/down before the same coupled solve. Source289is negative, not a visual target. Replace only252..302left carry using source289compact shoulder-relative reach and upright shaft; smooth return to existing plant303. Solve original arm lengths/palm plane, preserve shaft-local grasp and local fingers. Rebuild original363cloth from changed pole, then source guards, revealing/reverse/film and every276..310film frame.'
early='Actual276/289/296carry beside reference450/460/471before dense footage; inspect plant300/303and310interface from film and both arm sides. Reject forward thrust, wrist/cuff/contact or303+regression. Existing flag pin/stretch limits and fresh input hash required.'
b.update(intent=outcome,audience_result=outcome,strategy=method,early_proof=early)
b['outcome_review463'].update(claims=['spear_plant'],level='pose')
for req in b['requirements']:
 if req['id']=='leader':req['criterion']=outcome
b['expert_plan']['beat_intents']['exchange']=outcome
for beat in b['expert_plan']['beats']:
 beat['audience_read']='Leader carries spear calmly upright close to body before a purposeful downward plant; no anticipatory forward thrust.'
 for lens,row in beat['lenses'].items():
  if lens=='effects_environment':row.update(applies=True,requirements=[x['id'] for x in b['requirements']],why='Changed pole invalidates pennant cache; rerun original solver and inspect visible pins/shape.')
  elif row['applies']:row['why']={'anatomy_contact':'Endpoint/palm solve with fixed segment lengths and shaft-relative grasp; no angle lock.','animation_physics':'Separate carried spear from rein support; no preparatory spear thrust, smooth join to plant.','camera_editorial':'Actual film plus spear-side/reverse frames include both start and plant; source clocks/native speeds.','production_reuse':'Current409source and unchanged right rein/horse; no broad full-sequence render.','story_performance':'Confident carried spear -> decisive downward plant. Reference governs mechanics, not actor/daylight.'}.get(lens,row['why'])
for k,rr in b['expert_plan']['realizations'].items():
 if 'effects_environment' not in rr['lenses']:rr['lenses'].append('effects_environment')
 rr.update(method=method,early_proof=early,failure_condition='Forward spear anticipation, rigid wrist/elbow shelf, moving/sliding grasp, flag source mismatch or frozen-domain regression fails; fullspeed performance remains Director-owned.')
 if k=='leader':rr['derivation']='468reference mismatch and469instruction supersede old generic bent/right-angle interpretation for this opening. Each arm has its own task and phase.'
for dec in b['reference_readiness']['decisions'].values():
 dec['reason']='Reuse exact original reference for this opening:450/460/471compact upright carry;477..489downward plant. No generic90degree target.393+history is negative, not motion authority.'
 for ref in dec.get('references',[]):
  if ref.get('id')=='leader_reference429':
   ref['observation']='Original450..501images inspected: compact spear carry then downward plant. No forward spear stretch at start. Wrist is small in frame, so no exact3Djoint-angle recovery.'
   ref['governs']='Declared opening carry/plant mechanics only'
u=b['work_unit'];u.update(id='spear469',phase='carry_to_plant',primary_outcome=outcome,allowed_domains=['Left spear arm task/shaft path252..302 and dependent original363flag cache','Local fingers rigid relative wrist; diagnostic views'],frozen_domains=['Right rein409arm/grasp and all rein curves','Accepted horse80/rear/tail430 and torso/head/legs','Both arms/pole at303+; flag may retain physically dependent follow-through','Camera425/environment/music and face/garments/crowd'],edit_kinds=[h.KIND],cycle_window=[410,414])
u['positive_criteria']=[dict(id='leader',reference_feature='Compact upright spear beside torso before downward plant; no reaching forward first.',comparison='Original450/460/471carry and480/489plant versus actual276..310whole film and left/reverse controls.',failure='Forward thrust at opening, geometry/contact/cuff failure, smooth but still robotic performance cannot pass from metrics.')]
u['appearance_proof'].update(motion_source=native,poses=[276,289,296,300,303,307,310],views=['leader_left_chain434','leader_left_chain434_reverse','leader_fullrear455'],interfaces=['Left whole arm/wrist/fingers/shaft','New flag input/pins/full pennant','Right409support and horse frozen','303+plant/hoist join'])
u['scope_decision'].update(decision='keep',current_child='spear469',rationale='Latest469explicitly authorizes the identified spear correction using same remaining five slots; no new ceiling or broader appearance work.',independent_judgment=outcome,worst_proof=early,considered_outcomes=[dict(id='spear469',disposition='current',criterion=outcome,reason='Opening carry and coupled shaft/flag form one causal unit'),dict(id='later-arms',disposition='deferred',criterion='Crest/landing and spear hoist',reason='Separate remaining units, not accepted')])
u['causal_experiment'].update(unknown='411retained a raised/outward carry. Does an inward/back/down endpoint replace the erroneous forward anticipation without disturbing plant or rein/horse?',hypothesis=method,discriminator=early,success_prediction='Visible compact carry and purposeful downstroke, same303+native state and current-input flag.',failure_prediction='No longer reaching forward but new wrist/elbow/cuff or pole/flag discontinuity.',failure_response='Reject and repair the opening source/representation within remaining allowance; no direct templatePASS.',evidence=[authority,bind(D/'STRATEGY_B.md')])
u['scope_challenge'].update(observation='411failed positive compact carry despite valid guards; source endpoint itself was wrong. Same causal unit, stronger target before dense motion.',counterexample='Shortening reach can produce a shelf or sudden plant; upright shaft alone does not prove natural motion.',evidence=[authority,bind(D/'STRATEGY_B.md')])
steps=[];ops=[]
def add(name,recipe,deps,cls='control',parent=None):
 if recipe.get('frames') and recipe['frame'] not in recipe['frames']:recipe['frame']=recipe['frames'][0]
 (nihang_patch.validate if recipe['operation']=='nihang_patch' else nihang_control.validate)(recipe)
 p=D/f'c412-{name}-recipe.json';write(p,recipe);rb=bind(p);b['source_bindings'][rb['path']]=rb
 op=dict(id=name,recipe=rb,**{'class':cls},requires=[] if name=='inspect469' else ['transport'],produces=['transport'],prerequisite_steps=deps);ops.append(op)
 st=dict(id=name,kind='proof',depends_on=deps,requirements=[q['id'] for q in b['requirements']],acceptance=early,native_recipe=rb)
 if parent:st['native_parent']=parent
 steps.append(st)
base=dict(frame=296,width=432,height=768,samples=4)
add('inspect469',dict(base,operation='nihang_patch',edits=[dict(kind=h.KIND,target='mounted leader',phase='inspect')]),[],parent=native)
add('carry469',dict(base,operation='nihang_patch',edits=[dict(kind=h.KIND,target='mounted leader',phase='carry')]),['inspect469'],'target')
for tag,view,w,hh in [('L','leader_left_chain434',432,432),('LB','leader_left_chain434_reverse',432,432),('Film','leader_fullrear455',432,768)]:
 add('phase'+tag,dict(base,operation='nihang_frames',frames=[276,289,296,300,303,307,310],view=view,width=w,height=hh),['carry469'])
for j,start in enumerate([276,291,306]):
 add('fullFilm'+str(j),dict(base,operation='nihang_frames',view='leader_fullrear455',frames=list(range(start,min(start+15,311)))),['carry469','phaseL','phaseLB','phaseFilm'])
d=b['production_contract397'];d.update(operations=ops,input_proofs=[]);sc=d['scope'];sc.update(decision='change_method',current_child='spear469',first_operation='inspect469',question=outcome,changes=[dict(domain='Opening spear carry',control='Compact source carry and upright shaft until downstroke; no forward thrust')],discriminator=early,smaller_proof='276/289/296whole-arm and film before dense timing.',success_next='Reference-paired original-speed review of carry into plant.',failure_next='Reject source-visible carry/contact/flag or join failure internally within five remaining shared slots.',necessary_coupling='Left whole arm/shaft/flag share one prop path. Right rein, horse and303+performance preserved.',coupling_counterexample=u['scope_challenge']['counterexample']);sc['evidence'].update(director469=authority,strategy469=bind(D/'STRATEGY_B.md'))
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
 p=D/f'c412-guard-{ident}.json';write(p,dict(status='PASS',guard=ident,definition=definition,handler=bind(code[0]),writer=bind('src/movie_factory/failure_recovery438.py'),tests=bind('.runtime/context-hygiene/runs/spear469-B-tests/stdout.log'),checks=dict(closed_payload=True,exact_source=True,frozen_right_horse=True,original_flag_solver_limits=True,no_art_self_qualification=True),scope='Reviewed code/tests only; actual native guards/images still required.'));b['source_bindings'][str(p.relative_to(R))]=bind(p);guards.append(dict(id=ident,definition=definition,handler=bind(code[0]),writer=bind('src/movie_factory/failure_recovery438.py'),qualification=bind(p)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=authority,guards=guards)
needed={x['binding']['path'] for x in src}|{x['native_recipe']['path'] for x in steps}
for k,v in list(b['source_bindings'].items()):
 if v['path'].endswith('-recipe.json') and v['path'] not in needed:del b['source_bindings'][k]
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write(D/'c412-brief.json',b);write(D/'c412-steps.json',steps)
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='change_method',diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),'spear469-scope412')
C.revise(T,b,authority,'469expressly resumes the468identified spear-opening correction. Existing five slots and415ceiling conserved, no rein/horse acceptance or broadened polish.', 'spear469-revise412',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=authority,handler=bind(D/'HANDLER_REVIEW_B.md'),finding=bind('results/spear468-reference-opening/REFERENCE_FINDING.json'))))
print('Admitted revision',C.state(T)['cycle'],C.state(T)['stage'],'remaining',C.governance_status(T)['remaining'])
