"""Current-input flag or final read-only integrated footage; original463limits."""
import copy,json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_flag457 as h,nihang_control,nihang_patch
from articulation457_batches import batches
R=Path.cwd();D=R/'results/workflow463-outcome-review';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle']+1;phase=sys.argv[1];assert phase in {'flag','finish','complete'} and n<=405
with_flag=phase in {'flag','complete'};unit_id='finish463' if phase=='complete' else phase+'463'
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);bind=lambda p:dict(path=str(Path(p).relative_to(R) if Path(p).is_absolute() else p),sha256=pk.file_hash(R/p if not Path(p).is_absolute() else p))
changed={'src/movie_factory/adapters/blender/nihang_flag457.py','src/movie_factory/adapters/blender/nihang_flag363.py','src/movie_factory/adapters/blender/nihang_control.py'}
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:assert v['path'] in changed,v['path'];b['source_bindings'][k]=bind(v['path'])
with C.connect() as con:g=gov.snapshot(con)
want='transfer463' if with_flag else 'flag463';prior=next(p for p in reversed(list(g['proofs'].values())) if p['valid'] and p['conditions'].get('unit')==want and p['conditions'].get('proof_kind')=='pose_form');native=prior['conditions']['native']
outcome='Current-input tied flag follows the qualified both-arm performance without detachment, excessive stretch or face intrusion.' if with_flag else 'Integrated whole rear276..367, preserving qualified both-arm performance, actual refreshed cloth and accepted horse/tail/camera/music; numbered review clip.'
method='Original363physical solver/settings and pin/stretch limits, strict392cache/463pose lineage. Prepared input clock230..391 covers22preroll,140qualified motion frames and one-second post-picture; excludes unrelated old392continuation that failed402. Actor/horse/pole unchanged; real whole-pennant probe before phase views.' if with_flag else 'Read-only current native persistence, current425camera control, all92actual frames in bounded batches, source-clock existing audio and technical metadata; no animation change.'
early='Current-input cache/solver receipt then333wholeflag probe; actual303/314/333/343/367dedicated/reverse/film controls before newclothqualification.' if with_flag else 'Current profile control and first/middle/last frames, then full actual frame index and decoded numbered output; exact claims paired to suppliedreference, DirectorAVpending.'
if phase=='complete':
 outcome='Integrated reference-led both-arm command276..367with current-input tied flag, accepted horse/tail/camera/audio, and a numbered92frame Director-review clip.'
 method+=' Source snapshot uses loaded baseline; requested picture clock unchanged. Same physical bake then dedicated/reverse/film cloth controls, read-only save and exact425camera/all92frames/audio/metadata. No new creative degrees of freedom or allowance reset.'
 early='Actual333flag probe with exact same-frame source snapshot/dependencies, then dedicated/reverse/film checks before profile and all92pictures. Keep current paired arm claims and actual motion/AV limitations.'
review=D/f'HANDLER_REVIEW{n}.md';review.write_text('#463dependent integration review\n\n'+method+'\nNo changed solver thresholds, pose/body/camera edits, provider calls or automatic artistic qualification. Same exact predeclared recipes and finite463assignment, original failed evidence retained. Existing guards require source lineage and real returned artifacts. Actual paired arm claims remain independent of cloth/source checks.\n')
paths=[native['path'],str(review.relative_to(R)),'src/movie_factory/adapters/blender/nihang_flag457.py','src/movie_factory/adapters/blender/nihang_flag363.py','src/movie_factory/adapters/blender/nihang_control.py','tests/test_arms463_snapshot_clock.py','.runtime/context-hygiene/runs/arms463-source-clock-tests/stdout.log','results/workflow463-outcome-review/SOURCE_CLOCK403.md','tests/test_flag463_lineage.py','tests/test_flag463_clock.py','.runtime/context-hygiene/runs/arms463-clock-final-tests/stdout.log','results/workflow463-outcome-review/FRAME_BOUNDARY402.md','results/workflow463-outcome-review/FLAG_PRE_ADMISSION_NOTE.md']
for p in paths:b['source_bindings'][p]=bind(p)
kt=pk.read_json(R,b['knowledge_task']);kt.update(id=f'arms463-{phase}-{n}',intent=outcome,phase='execution',query='Reference arm performance current tied flag source preservation actual camera framing allframes music metadata source proof')
for p,v in kt['inputs'].items():
 if pk.file_hash(R/p)!=v:assert p in changed,p;kt['inputs'][p]=pk.file_hash(R/p)
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
kp=D/f'knowledge-task{n}.json';kp.write_text(json.dumps(kt,indent=2)+'\n');q=pk.task_packet(R,kt);assert q['dispatch_ready'],q['blockers'];b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=q['packet_digest'],audience_result=outcome,strategy=method,early_proof=early,scope=phase+'463dependent wholearm/flag/clipintegration; no broader appearance or release approval.')
b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
b['outcome_review463']['level']='pose' if phase=='flag' else 'integration'
for z in b['expert_plan']['realizations'].values():z.update(method=method,early_proof=early,failure_condition='Current source/cloth/visible arm regression, missing phase evidence or changed framing blocks handoff; actual paired claim and existing controls must pass separately.')
steps=[];ops=[]
def add(name,recipe,deps,cls,requires,produces,parent=None):
 (nihang_patch.validate if recipe['operation']=='nihang_patch' else nihang_control.validate)(recipe)
 p=D/f'c{n}-{name}-recipe.json';p.write_text(json.dumps(recipe,indent=2)+'\n');v=bind(p);b['source_bindings'][str(p.relative_to(R))]=v;step=dict(id=name,kind='proof',depends_on=deps,requirements=[r['id'] for r in b['requirements']],acceptance=early,native_recipe=v)
 if parent:step['native_parent']=parent
 steps.append(step);ops.append(dict(id=name,**{'class':cls},requires=requires,produces=produces,prerequisite_steps=deps,recipe=v))
base=dict(frame=303,width=432,height=432,samples=4)
if with_flag:
 add('flag463',dict(base,operation='nihang_patch',edits=[dict(kind=h.KIND,target='mounted leader')]),[],'integration',['pose_form'],['transport'],native)
 add('clothProbe',dict(base,frame=333,operation='nihang_frames',view='flag363',frames=[333]),['flag463'],'control',['transport'],['transport'])
 names=[]
 for suffix,view in [('A','flag363'),('B','flag363_reverse'),('Film','leader_fullrear455')]:
  name='cloth'+suffix;deps=['flag463','clothProbe']+names if suffix=='Film' else ['flag463','clothProbe'];add(name,dict(base,operation='nihang_frames',height=768 if suffix=='Film' else 432,view=view,frames=[303,314,333,343,367]),deps,'control',['transport'],['transport','pose_form'] if suffix=='Film' else ['transport']);names.append(name)
if phase in {'finish','complete'}:
 add('source463',dict(base,operation='nihang_save'),['clothFilm','flag463'] if phase=='complete' else [],'control',['pose_form'],['transport'],None if phase=='complete' else native)
 add('profile463',dict(base,frame=333,height=768,operation='nihang_frames',view='leader_fullrear455',frames=[333]),['source463'],'control',['transport'],['transport'])
 for j,frames in enumerate(batches()):add('full463_'+str(j),dict(base,frame=333,height=768,operation='nihang_frames',view='leader_fullrear455',frames=frames),['source463','profile463']+(['full463_0'] if j else []),'control',['transport'],['transport'])
d=b['production_contract397'];d.update(operations=ops,input_proofs=[dict(id=prior['id'],kind='pose_form',artifact=native,conditions=prior['conditions'],consumer_steps=[steps[0]['id']],requires_outcome_claims463=b['outcome_review463']['claims'])]);sc=d['scope'];sc.update(decision='keep',current_child=unit_id,first_operation=steps[0]['id'],question=outcome,changes=[dict(domain='Current cloth input' if with_flag else 'Read-only integrated evidence',control='One qualified lineage')],discriminator=early,success_next='Continue internally to current integrated numbered review clip.',failure_next='Reject actual scoped failure and reassess owning input within original405ceiling; no stale substitution or genericPASS.',necessary_coupling='Changed pole requires cache refresh; accepted arms and cloth require actual integrated motion evidence.',coupling_counterexample='Good still poses can coexist with stale cloth or oldfootage in finalclip.');sc['evidence']['handler463']=bind(review)
u=b['work_unit'];u.update(id=unit_id,phase=unit_id,primary_outcome=outcome,allowed_domains=['Dependent current-input flag cache' if with_flag else 'Read-only current native persistence/render/encoding','Diagnostic views'],frozen_domains=['Qualified both-arm pose/hand/shaft/reins','Accepted horse/rear/tail430','Camera425/environment/music','Broader leader identity/garments/crowd'],edit_kinds=[h.KIND] if with_flag else ['readonly463'],operations=['nihang_patch','nihang_save','nihang_frames'] if phase=='complete' else ['nihang_patch','nihang_frames'] if with_flag else ['nihang_save','nihang_frames'],cycle_window=[395,405]);u['positive_criteria']=[dict(id='flag455' if phase=='flag' else 'leader',reference_feature=outcome,comparison='Actual current reference-paired claims and dedicated cloth/intended film controls, not transport success.',failure='Any known scoped visible/source failure blocks artistic qualification.')];u['appearance_proof'].update(motion_source=native,poses=[303,314,333,343,367] if phase=='flag' else list(range(276,368)),views=['flag363','flag363_reverse','leader_fullrear455'] if with_flag else ['shot425_leader','leader_fullrear455'],interfaces=['Qualified arm/pole/cache','Actual film framing/continuity','Sourceindexed clip/audio/metadata']);u['scope_decision']['considered_outcomes']=[dict(id=unit_id,disposition='current',criterion=outcome,reason='One dependent integrated outcome'),dict(id='rest-of-leader',disposition='deferred',criterion='Broader face/wardrobe/crowd fidelity',reason='Outside the accepted both-arm correction')]
u['scope_decision'].update(decision='keep',current_child=unit_id,rationale='One dependent cache or integrated evidence outcome; accepted arm/horse performance frozen.',independent_judgment=outcome,worst_proof=early);u['causal_experiment'].update(unknown=outcome,hypothesis=method,discriminator=early,success_prediction='Actual input/cache or full indexed images support scoped original claims without regression.',failure_prediction='Stale cloth, altered actor, missing images or old footage substitutes despite successful worker.',failure_response=sc['failure_next'],evidence=[bind(review)]);u['scope_challenge'].update(observation='Preserve original outcome claims through final integration; no proxy of source/worker success.',counterexample=sc['coupling_counterexample'],evidence=[bind(review)])
if phase=='complete':u['allowed_domains'].append('Read-only current native persistence/render/encoding')
if with_flag:
 guards=[]
 for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
  p=D/f'c{n}-{ident}.json';x=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_flag457.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=bind('.runtime/context-hygiene/runs/arms463-clock-final-tests/stdout.log'),checks=dict(closed_recipe=True,strict_lineage=True,original_solver_limits=True,prepared_clock=True),limitations='Code/source contract only; actual solver and art must still qualify.');p.write_text(json.dumps(x,indent=2)+'\n');b['source_bindings'][str(p.relative_to(R))]=bind(p);guards.append(dict(id=ident,definition=definition,handler=x['handler'],writer=x['writer'],qualification=bind(p)))
 d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=bind(D/'DIRECTOR.md'),guards=guards)
else:d.pop('failure_policy438',None)
allowed=pk.read_json(R,'results/workflow463-outcome-review/exact-recipes463.json')
assert all(pk.read_json(R,x['native_recipe']['path']) in allowed for x in steps),'Unlisted463recipe payload'
needed={x['binding']['path'] for x in src}|{x['native_recipe']['path'] for x in steps}
for k,v in list(b['source_bindings'].items()):
 if v['path'].endswith('-recipe.json') and v['path'] not in needed:del b['source_bindings'][k]
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(D/f'c{n}-brief.json').write_text(json.dumps(b,indent=2)+'\n');(D/f'c{n}-steps.json').write_text(json.dumps(steps,indent=2)+'\n')
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),f'arms463-{phase}{n}-scope')
C.revise(T,b,bind(D/'DIRECTOR.md'),'Current-input dependency and integrated original-outcome verification; same463authority/history/405ceiling.',f'arms463-{phase}{n}-revision',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=bind(D/'DIRECTOR.md'),handler=bind(review))))
print('Prepared',phase,n,'no native launched')
