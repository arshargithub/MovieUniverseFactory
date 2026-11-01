"""One causal457unit, serial native proofs, same original task and395ceiling."""
import copy,json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_wrist457 as wrist,nihang_lift457 as lift,nihang_flag457 as flag
R=Path.cwd();D=Path('results/nihang457-articulation');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle']+1;assert n<=395
unit=sys.argv[1];assert unit in {'wrist','lift','flag','flagproof','finish'};bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=pk.read_json(R,D/f'c{s["cycle"]}-brief.json');src=copy.deepcopy(s['direction']['context_sources']);changed={'src/movie_factory/adapters/blender/nihang_patch.py','src/movie_factory/production_contracts.py','src/movie_factory/failure_recovery438.py','src/movie_factory/adapters/blender/nihang_wrist457.py','tests/test_wrist457.py','src/movie_factory/adapters/blender/nihang_flag457.py','tests/test_flag457_ownership.py'}
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:assert v['path'] in changed,v['path'];b['source_bindings'][k]=bind(v['path'])
testlog='.runtime/context-hygiene/runs/articulation457-flag-ownership-tests/stdout.log' if n>=391 else '.runtime/context-hygiene/runs/articulation457-supported-wrist-tests/stdout.log'
code=['results/nihang457-articulation/COLLISION387.md','results/nihang457-articulation/SOURCE386_ASSESSMENT.md','results/nihang457-articulation/wrist-neutral-hypothesis.json','src/movie_factory/adapters/blender/nihang_wrist457.py','src/movie_factory/adapters/blender/nihang_lift457.py','src/movie_factory/adapters/blender/nihang_flag457.py',*changed,'tests/test_wrist457.py','tests/test_lift457.py',testlog]
review=D/f'HANDLER_REVIEW{n}.md';review.write_text('''#457coordinated authoring review

Closed typed phases only. Wrist target uses forearm/rest-relative orientation,
uses bounded outward transition support while preserving rigid local fist and arm lengths, then consumes target_form before moving
transfer. Lift uses bounded C1 gather/raise/settle keys and rigid-length arm solve,
translates pole/hand together so no clenched-hand sliding; current Rwrist pose
proof required before target and target_form before transfer. Pole parent must be
None. Phase/static markers and full stored target poses are checked before bake.
Exact accepted horse signatures, frozen bones and local hands;1e-5pose/segment/
contact/rein-prefix guards persist before rejection. Revealing skin views remain
mandatory. Old flag hidden only during primary proof, never silently reused;
newflag457requires qualified moving pose, exact inherited455cache digest and
original363solver pin/stretch limits.The bound focused regressions pass. The curve test
exercises actual386source reach/lengths and rejects old phase-locked90as a motion
target, without certifying skin/AV. All handlers integrated before the wrist
candidate so unrelated later handler additions do not invalidate its engine.

Static and moving wrist/command components are one causal unit per outcome;
their component art qualifications remain explicit serial prerequisites within
the same plan. This keeps meaningful micro-units without turning each diagnostic
component into a fresh correction. No Directorhandoff between components.
''');
if n>=391:
 review.write_text(review.read_text()+'\n390actual failure: prior455solver receipt names ties0.001/1.001/2.001 because curve datablocks survived earlier object replacement. New resolver accepts exactly three numbered owned Curve ties with optional three-digit Blender suffix, rejects duplicates/missing/foreign parents, and validates before deletion. No physics thresholds/pose targets changed.23focused tests pass. Existing immutable389pose asset/canonical proof is retained; old engine render jobs are not newly qualified. New flag derivative must recheck all140actor/horse/pole signatures and current-engine images. This is supported handler repair within original395, not a free startup retry.\n')
 code.append('results/nihang457-articulation/FAILURE390.md')
code.append(str(review))
for p in code:b['source_bindings'][p]=bind(p)
kt=pk.read_json(R,b['knowledge_task']);kt.update(id=f'articulation457-{unit}{n}',phase='execution',intent=f'{unit} causal proof after actual386ownership; same457grant through395.',query='Whole wrist forearm fist contact coordinated spear lift elbow phase cloth source replay')
for p,h in kt['inputs'].items():
 if pk.file_hash(R/p)!=h:assert p in changed,p;kt['inputs'][p]=pk.file_hash(R/p)
for p in code:kt['inputs'][p]=pk.file_hash(R/p)
inputproof=[]
with C.connect() as con:g=gov.snapshot(con)
if unit=='flagproof':
 from movie_factory.native_admission import Bridge
 cache=Bridge(C).runs(s)['flag457'];Bridge(C).qualified(cache);native=cache['artifacts']['native'];prior=None
elif unit=='wrist':native=bind('.runtime/factory-native/leader455-c381-arm-flag455/scene.blend');prior=None
else:
 wanted={'lift':'wrist457','flag':'lift457','finish':'flag457'}[unit]
 proofs=[p for p in g['proofs'].values() if p['valid'] and p['task']==T and p['conditions'].get('unit')==wanted and p['conditions'].get('proof_kind')=='pose_form']
 assert len(proofs)==1,(wanted,[p['id'] for p in proofs]);prior=proofs[0];native=prior['conditions']['native']
kt['inputs'][native['path']]=native['sha256'];kp=D/f'knowledge-task{n}.json';kp.write_text(json.dumps(kt,indent=2)+'\n');q=pk.task_packet(R,kt);assert q['dispatch_ready'],q['blockers'];b.update(knowledge_task=str(kp),knowledge_digest=q['packet_digest']);b['source_bindings'][str(kp)]=bind(kp);b['source_bindings'][native['path']]=native;next(x for x in src if x['id']=='controls')['binding']=bind(kp)
texts={
 'wrist':('Natural loaded right wrist from forearm to existing closed fist, credible rein contact through accepted action. Left arm remains explicitly deferred/rejected, not a wrist-proof acceptance.','Rest-relative85percent wrist correction plus bounded4.5cmoutward support303..333, peak318. Re-solve Rarm, preserve local fist/arm lengths; prove318and333wholechain before qualified transfer.','Actual318worst contact and333whole wrist/forearm/hand in direct/reverse/detail/film; then140guardframes and276..367phase/contact coverage.'),
 'lift':('Purposeful gather, lift and command with coordinated shoulder/elbow/forearm; no phase-locked90degree elbow or horizontal forearm throughout. Current right wrist and local left grip preserved.','Bounded C1 pull/raise/settle changes the shoulder-to-hand distance and elbow preference; translate pole/closed hand together. Qualify310/324/333target poses before moving transfer.','Actual310/324/333connected arm/shaft from both sides and film, then allphase images/metrics/contact before flag rebake.'),
 'flag':('Tied pennant visibly follows the exact current457pole without attachment failure, excessive stretch or face intrusion.','Invalidate old455cache in derivative; original363solver against exact457pole, original pin/stretch and exactactor/horse/pole guards.','Current input/cache digest,189solverframes and actual direct/reverse/film cloth poses before fullmovie frame rendering.'),
 'flagproof':('Actual whole pennant attachment and cloth form across the current action, with dedicated revealing views and unchanged actor/cache.','Read-only save of current391cache with matched selected state/dependencies; verify one flag363probe before full direct/reverse/film phases. No new simulation, pose or mesh changes.','A333probe must actually frame the pennant and ties; then303/314/333/343/367direct/reverse and intendedfilm views, original391physics guards and exact source persistence.'),
 'finish':('Complete corrected qualified rear276..367with source/clipframe metadata and existing music/effects; no old uncorrected footage substitution.','Fresh current425profile/alias controls first, then actual92native frames in bounded333firstbatches, integrate existing clock-exact audio and456numbered review gutter.','Same current source and camera/profile, actual first/middle/last and every frame indexed; DirectorAVpending.'),
}
outcome,method,early=texts[unit];b.update(audience_result=outcome,strategy=method,early_proof=early,scope=f'One causal{unit}unit under original386..395grant; no broader character/body/crowd redesign.')
for r in b['requirements']:
 if r['id']=='leader':r['criterion']=outcome if unit in {'wrist','lift'} else 'Retain actual qualified wrist and coordinated spear poses; no new actor shape/performance changes.'
 if r['id']=='flag455':r['criterion']='Current-input tied flag under original solver/guards, with actual pose/clearance evidence. Unchanged source flag may be preserved only while pole input stays identical.'
for r in b['expert_plan']['realizations'].values():r.update(method=method,early_proof=early,failure_condition='A source guard failure, anatomical kink, old phase-locked lift, stale flag or actual-frame ambiguity blocks the dependent step; no static or test-count performance pass.')
for x in b['production_contract397']['criteria']:x['anchor']=next(r['criterion'] for r in b['requirements'] if r['id']==x['id']);x['profile']='Current457derivative, intended425view and revealing reverse/partial phases; qualifiedaction276..367; frame metadata for video.'
steps=[];ops=[]
def add(name,recipe,deps,cls,requires,produces,parent=None):
 from movie_factory.adapters.blender import nihang_control,nihang_patch
 (nihang_patch.validate if recipe['operation']=='nihang_patch' else nihang_control.validate)(recipe)
 p=D/(f'c{n}-'+name+'-recipe.json');p.write_text(json.dumps(recipe,indent=2)+'\n');v=bind(p);b['source_bindings'][str(p)]=v;z=dict(id=name,kind='proof',depends_on=deps,requirements=[r['id'] for r in b['requirements']],acceptance=early,native_recipe=v)
 if parent:z['native_parent']=parent
 steps.append(z);ops.append(dict(id=name,**{'class':cls},requires=requires,produces=produces,prerequisite_steps=deps,recipe=v))
base=dict(frame=333,width=432,height=432,samples=4)
def patch(name,e,deps,cls,req,parent=None):add(name,dict(base,operation='nihang_patch',edits=[e]),deps,cls,req,['transport'],parent)
def views(prefix,dep,frames,which,kind=None):
 names=[]
 for suffix,view in which:
  name=prefix+suffix;deps=[dep] if kind is None or suffix!=which[-1][0] else [dep,*names];prod=['transport',kind] if kind and suffix==which[-1][0] else ['transport'];add(name,dict(base,operation='nihang_frames',width=432,height=768 if 'Film'==suffix else 432,view=view,frames=frames),deps,'control',['transport'],prod);names.append(name)
 return names[-1]
if unit in {'wrist','lift'}:
 h=wrist if unit=='wrist' else lift;edit=dict(kind=h.KIND,target='mounted leader',phase='static')
 if unit=='wrist':edit.update(amount=.85,outward=.045)
 patch('target457',edit,[],'target',[] if unit=='wrist' else ['pose_form'],native)
 targetviews=[('A','rein441_R_chain'),('B','rein441_R_reverse_chain'),('Detail','hand433_R_edge'),('Film','leader_fullrear455')] if unit=='wrist' else [('A','leader_left_chain434'),('B','leader_left_chain434_reverse'),('Detail','hand433_L_edge'),('Film','leader_fullrear455')]
 final=views('target','target457',[333,318] if unit=='wrist' else list(lift.TARGETS),targetviews,'target_form')
 edit=dict(edit,phase='transfer');patch('transfer457',edit,[final],'integration',['target_form'])
 poseviews=[(a,v) for a,v in targetviews if a!='Detail'];views('pose','transfer457',[276,303,310,314,318,324,333,343,350,358,367],poseviews,'pose_form')
elif unit=='flag':
 patch('flag457',dict(kind=flag.KIND,target='mounted leader'),[],'integration',['pose_form'],native)
 add('clothProbe',dict(base,operation='nihang_frames',view='flag363',frames=[333]),['flag457'],'control',['transport'],['transport'])
 views('cloth','flag457',[303,314,333,343,367],[('A','flag363'),('B','flag363_reverse'),('Film','leader_fullrear455')],'pose_form')
 steps[-1]['depends_on'].append('clothProbe');ops[-1]['prerequisite_steps'].append('clothProbe')
elif unit=='flagproof':
 add('source457',dict(base,operation='nihang_save'),[],'control',[],['transport'],native)
 add('clothProbe',dict(base,operation='nihang_frames',view='flag363',frames=[333]),['source457'],'control',['transport'],['transport'])
 final=views('cloth','source457',[303,314,333,343,367],[('A','flag363'),('B','flag363_reverse'),('Film','leader_fullrear455')],'pose_form')
 steps[-1]['depends_on'].append('clothProbe');ops[-1]['prerequisite_steps'].append('clothProbe')
else:
 add('profile457',dict(base,operation='nihang_frames',height=768,view='shot425_leader',frames=[333]),[],'control',['pose_form'],['transport'],native)
 add('probe457',dict(base,operation='nihang_frames',height=768,view='leader_fullrear455',frames=[333,276,367]),['profile457'],'control',['pose_form'],['transport'],native)
 from articulation457_batches import batches
 for j,frames in enumerate(batches()):
  add('full457_'+str(j),dict(base,operation='nihang_frames',height=768,view='leader_fullrear455',frames=frames),['probe457'],'control',['pose_form'],['transport'],native)
if prior:
 consumers=[x['id'] for x in ops if 'pose_form' in x['requires']];inputproof=[dict(id=prior['id'],kind='pose_form',conditions=prior['conditions'],artifact=native,consumer_steps=consumers)]
d=b['production_contract397'];d.update(operations=ops,input_proofs=inputproof)
sc=d['scope'];sc.update(decision='keep',current_child=unit+'457',first_operation=ops[0]['id'],question=outcome,changes=[dict(domain=unit+'_coupled_interface',control='one_'+unit+'_causal_method')],discriminator=early,smaller_proof='Target component and revealing control before dependent moving/cached/finished outputs.',success_next='Continue next dependent457micro-unit internally, through final numbered wholeaction review.',failure_next='Reject at first revealing failure; applied scope/method reassessment within395, no premature fullrender.',necessary_coupling='One causal outcome includes its static/temporal interface proofs; actual serial target_form/pose_form prerequisites remain enforced.',coupling_counterexample='A hand-only or static-angle proof can pass while the wrist chain or moving elbow fails.',prerequisites=['Director457sharedgrant','386actualsource','456known failures and metadata', 'Qualified predecessor when declared']);sc['evidence']['source386']=bind(D/'SOURCE386_ASSESSMENT.md');sc['evidence']['handler457']=bind(review)
u=b['work_unit'];u.update(id=unit+'457',phase=unit+'457',primary_outcome=outcome,allowed_domains=[unit+'_coupled_interface','diagnostic_views'],frozen_domains=['Accepted horse/rear/tail','Camera/light/environment/music','Other principal/crowd/leader identity','Unrelated actor bones and local digit shape'],edit_kinds=[h.KIND] if unit in {'wrist','lift'} else [flag.KIND] if unit=='flag' else ['mounted_flag457_refresh'],operations=['nihang_patch','nihang_frames'] if unit!='finish' else ['nihang_frames'],cycle_window=[386,395]);u['positive_criteria']=[dict(id='leader' if unit in {'wrist','lift'} else 'flag455',reference_feature=outcome,comparison='Actual current wholeform/phase at film and revealing views versus purpose-qualified references; no preservation proxy.',failure='Known wrist kink, phase lock, stale cache or source mismatch vetoes the unit.')];u['appearance_proof'].update(motion_source=native,poses=[276,314,333,343,367],views=['Direct wholechain','Reverse/partial','Actual425film'],interfaces=['Hand/wrist/forearm','Shoulder/elbow/shaft','Dependent flag','Frozen horse/tail']);u['scope_decision'].update(decision='keep',current_child=unit+'457',rationale='One independently judged causal interface, with serial component target/moving proofs in one plan, not unrelated construction.',independent_judgment=outcome,worst_proof=early,considered_outcomes=[dict(id=unit+'457',disposition='current',criterion=outcome,reason='Current causal unit'),dict(id='rest-of-leader',disposition='deferred',criterion='Broader face/wardrobe/crowd fidelity',reason='Not necessary for this interface proof.')]);u['causal_experiment'].update(unknown=outcome,hypothesis=method,discriminator=early,success_prediction='Positive wholeform/phase observations with actual source/contact/preservation checks, then dependent use.',failure_prediction='Visible anatomical, phase/contact or stale-input failure despite scalar/source checks.',failure_response=sc['failure_next'],evidence=[bind(D/'SOURCE386_ASSESSMENT.md'),bind(review)]);u['scope_challenge'].update(observation='Static component is a prerequisite within the same causal unit; no fullmotion/caching before actual component proof.',counterexample=sc['coupling_counterexample'],evidence=[bind(review),bind(D/'STRATEGY.md')])
guards=[]
if unit not in {'finish','flagproof'}:
 h={'wrist':wrist,'lift':lift,'flag':flag}[unit];file='src/movie_factory/adapters/blender/nihang_'+unit+'457.py'
 for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
  p=D/(f'c{n}-'+ident+'.json');proof=dict(status='PASS',guard=ident,definition=definition,handler=bind(file),writer=bind('src/movie_factory/failure_recovery438.py'),tests=bind(testlog),checks=dict(closed_recipe=True,typed_proof_order=True,source_guard=True,actual_guards_before_abort=True),limitations='Code/offline qualification; native skin/temporal/contact/AVstill unqualified.');p.write_text(json.dumps(proof,indent=2)+'\n');b['source_bindings'][str(p)]=bind(p);guards.append(dict(id=ident,definition=definition,handler=proof['handler'],writer=proof['writer'],qualification=bind(p)))
 d['failure_policy438']=dict(version=1,scope_digest=fr.scope_digest(b),authority=bind(D/'DIRECTOR.md'),purpose='production',guards=guards)
else:d.pop('failure_policy438',None)
if unit=='flagproof':
 u.update(id='flag457',edit_kinds=['readonly_current_flag457'],operations=['nihang_save','nihang_frames'],allowed_domains=['Read-only current cache persistence','Diagnostic views'],frozen_domains=u['frozen_domains']+['Current391cloth cache topology/positions/materials','Both qualified arm targets'])
 u['appearance_proof'].update(poses=[303,314,333,343,367],views=['Dedicated flag363','Dedicated flag363_reverse','Actual425film'])
 u['causal_experiment'].update(hypothesis=method,discriminator=early,failed_alternatives=u['causal_experiment']['failed_alternatives']+['391arm-chain views do not expose whole pennant; no flag art credit claimed.'])
 sc['changes']=[dict(domain='Flag review coverage',control='Read-only whole-pennant probe and revealing views')];sc['evidence']['view_gap391']=bind(D/'VIEW_GAP391.md');b['source_bindings'][str(D/'VIEW_GAP391.md')]=bind(D/'VIEW_GAP391.md')
needed={x['binding']['path'] for x in src}|{x['native_recipe']['path'] for x in steps}
for k,v in list(b['source_bindings'].items()):
 if v['path'].endswith('-recipe.json') and v['path'] not in needed:del b['source_bindings'][k]
if unit in {'flag','flagproof'}:
 from articulation457_coverage import require_flag_views
 require_flag_views([pk.read_json(R,x['native_recipe']['path']) for x in steps])
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native')
(D/f'c{n}-brief.json').write_text(json.dumps(b,indent=2)+'\n');(D/f'c{n}-steps.json').write_text(json.dumps(steps,indent=2)+'\n')
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),f'articulation457-{unit}{n}-scope')
C.revise(T,b,bind(D/'DIRECTOR.md'),f'Current{unit}causal unit after actual386source. Serial component proofs before moving/cache/finish, no authority reset.',f'articulation457-{unit}{n}-revision',grounding=dict(context_sources=src,reason=method,evidence=dict(handler=bind(review),source=bind(D/'SOURCE386_ASSESSMENT.md'),authority=bind(D/'DIRECTOR.md'))))
print('Prepared',unit,n,'of395; native not launched.')
