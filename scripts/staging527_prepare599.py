"""One bounded torso/head/owner staging proof, same accepted source and limits."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep,director_acceptance519 as accepted
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();D=R/'results/staging527';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 s=C.state(T);assert s['cycle']==598;b=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['brief']);sources=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/staging527/DIRECTOR527.md')



 b['intent']=b['audience_result']='Reference-led initial spear carry, lowering, planted contact and closed301exit from tested body staging; preserve accepted fist and horse.'
 b['expert_plan']['beat_intents']={'exchange':b['intent']}
 b['strategy']='Save/reopen exact598without authoring. Acquire all26phase frames and real1sbefore/after footage; reuse verified598reverse/hand/film controls of the same no-edit subject. Judge carry, descent, plant and exit separately; body proof is a prerequisite. No automated or Director pass is inferred.'
 b['early_proof']='Actual276..301at24fps, reference30fps, all26source/horse/wrist/world-plant guards; true252..324context and matched boundary frames. Mark302+hoist/flag unqualified. Automated485profile remains unqualified; no artistic promotion.'
 b['exclusions']='No native authoring, hand shape/horse changes, whole-hoist/flag acceptance, new calls/spending or release.'
 ph=p.read_json(R,'results/staging527/PHASE599.json');b['outcome_review463']=dict(version=1,manifest=ph['manifest'],amendment=ph['amendment'],claims=ph['claims'],level='target')
 leader=next(c for c in b['production_contract397']['criteria'] if c['id']=='leader');manifest=p.read_json(R,ph['manifest']['path']);leader['anchor']=next(a['assertion'] for a in manifest['anchors'] if a['id']=='drop523');leader['cells']=list(dict.fromkeys(leader['cells']+['drop527_'+x for x in ['carry','descent','plant','exit']]))
 b['reference_staging527']=p.read_json(R,'results/staging527/CORRECTION_REGISTRATION593.json');b['reference_staging527']['staging']['stage']='preservation_only';b['reference_staging527']['motion_phases']=ph['motion_phases']
 from staging527_readiness599 import apply
 b=apply(R,b,save)
 b['work_unit'].update(id='staging527-initial-drop',phase='initial_side_drop527',primary_outcome=b['intent'],operations=['nihang_save','nihang_frames'])
 b['work_unit']['appearance_proof'].update(poses=[276,296,301],views=['connection519_stage_reference','connection519_stage_reverse','connection519_drop_full','connection519_palmar','connection519_dorsal'])
 for beat in b['expert_plan']['beats']:beat['audience_read']=b['intent']

 strategy='results/staging527/STRATEGY599.md';(R/strategy).write_text('#527 body-frame proof599\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n\nSource589found unrigged eyes/crown/beard and world rein curves. Their transforms/curves must accompany bone posing. This is a finite30degreehypothesis chosen from40degreecamera/bike offset, not a copied3Dreference angle. Keep horse world position/heading/local rear/tail unchanged. Reference approximate camera and original production camera both shown, no image-flip of final scene. Source original arm/drop remains unaccepted; torso plane first. No calls/spend/model change.\n')
 b['work_unit']['allowed_domains']=['Read-only save/reopen and bounded diagnostic cameras/frames; no pose/geometry/cache authoring.']
 b['work_unit']['frozen_domains']=['All actor/hand/horse/source geometry, UV/material, animation, prop/cloth/scenery/audio and accepted masters.']
 b['work_unit']['causal_experiment'].update(unknown='After the actual592body checkpoint, can the projected steep carry and side plant coexist with an upright prop, natural wrist and unchanged accepted fist? Can opening the torso independently of the gaze establish the reference mounted frame without detaching the head kit/hand/reins or altering approved horse performance?',hypothesis='Reference-facing high carry and low plant are achievable through actual arm depth and joint motion while the local fist stays fixed and the shaft upright.',discriminator=b['early_proof'],success_prediction='Carry forearm projects steeply, then wrist descends beside hip; forearm depth and cap-angle are exposed in reverse. Exact fist/shaft joins, upright fixed-length spear/ground and tested body/horse support survive.',failure_prediction='Any detached head kit, fist tear, false gaze, rigid ugly torso or bad saddle/rein interface rejects the candidate regardless of source hashes.',failure_response='Inspect actual worst owner/interface and revise only its causal control inside original13slots.',evidence=[auth,bind('.runtime/factory-native/staging527-c589-inspectStage/staging527-inspection.json'),bind('results/drop525-review-analysis/REJECTION_AND_MEASUREMENTS.json')])
 b['work_unit']['scope_decision'].update(rationale=b['strategy'],worst_proof='Actual276torso/seat/head/wrist reverse before full film/context view; all25frame geometry and frozen-horse controls.',integration_proof='Only after coherent mounted-frame method checkpoint, correct carry/near-extended plant/path; preserve source hand and all phase boundaries.',independent_judgment=b['early_proof'])
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])

 recipe=save('source-recipe599.json',dict(operation='nihang_save',frame=276,width=640,height=640,samples=4))
 parent=bind('.runtime/factory-native/staging527-c598-stageBody/scene.blend')
 steps=[dict(id='stageBody',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=recipe,native_parent=parent,acceptance=b['early_proof'])]
 specs=[('denseA','connection519_stage_reference',list(range(276,292))),('denseB','connection519_stage_reference',list(range(292,302))),('reverseA','connection519_stage_reverse',list(range(276,292))),('reverseB','connection519_stage_reverse',list(range(292,302))),('handlesReference','connection519_audit_reference527',[275,276,295,296,300,301,302,303])]
 for name,view in [('palm','connection519_palmar'),('dorsal','connection519_dorsal'),('axial','connection519_axial'),('medium','connection519_shotMedium')]:specs.append((name,view,[276,288,300]))
 for i,start in enumerate(range(252,325,16)):specs.append(('handles'+str(i),'connection519_audit_handles527',list(range(start,min(start+16,325)))))
 for name,view,frames in specs:
  rb=save(name+'-recipe599.json',dict(operation='nihang_frames',frame=(276 if 276 in frames else frames[0]),frames=frames,view=view,width=640,height=640,samples=4));steps.append(dict(id=name,kind='proof',depends_on=['stageBody'],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,acceptance='Actual bounded diagnostic footage, including unqualified surrounding phases; no expanded pose/art acceptance.'))
 contract=b['production_contract397'];contract['operations']=[dict(id=x['id'],recipe=x['native_recipe'],requires=[] if i==0 else ['transport'],produces=['transport'],prerequisite_steps=[] if i==0 else ['stageBody'],**{'class':'control'}) for i,x in enumerate(steps)];contract['input_proofs']=[];contract['scope'].update(first_operation='stageBody',question='Do the actual595phase and boundaries retain believable support/contact/continuity?',discriminator=b['early_proof'],changes=[dict(domain='Evidence only',control='No native edits; named finite audit views do not expand artistic authority.')],invariants=[dict(condition='All original595authored data and accepted masters unchanged.',owner='director')],smaller_proof='Worst actual boundary images before any new whole-sequence render.',success_next='Scoped AVqueue only after all affected criteria actually closed.',failure_next='Repair the actual causal boundary or interface; no false all-performance pass.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='progress') for x in steps if x['id']!='stageBody'}}
 # Bind the inspected handler change, exact rejection and new source report; no unreviewed drift refresh.
 allowed={'src/movie_factory/adapters/blender/nihang_staging527.py','src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/adapters/blender/nihang_control.py','tests/test_staging527_native.py','src/movie_factory/adapters/blender/nihang_pose527.py','src/movie_factory/production_workflow.py','src/movie_factory/reference_staging527.py','src/movie_factory/expert_planning.py','docs/knowledge/REFERENCE_REGISTRATION_527.md','docs/planning/RELEASE_01_STATUS.json','tests/test_reference_staging527.py'};changes=[]
 for key,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:
   assert v['path'] in allowed,('Unreviewed drift',v['path']);changes.append(dict(before=v,after=q,reason='Reviewed599closed torso/head/owner pose and bounded named diagnostic cameras, no source shape or horse authoring.'))
  b['source_bindings'][key]=q
 for q in [ph['manifest'],ph['amendment'],bind('results/staging527/PHASE599.json'),bind('src/movie_factory/reference_staging527.py'),bind('tests/test_reference_staging527.py'),parent,bind('results/staging527/598-INTERNAL-OBSERVATIONS.md'),bind('src/movie_factory/adapters/blender/nihang_pose527.py'),bind('results/staging527/BODY_CHECKPOINT592.json'),bind('results/staging527/CORRECTION_REGISTRATION593.json'),bind(strategy),bind('src/movie_factory/adapters/blender/nihang_control.py'),bind('src/movie_factory/adapters/blender/nihang_drop524_stitch.py'),bind('tests/test_staging527_native.py'),bind('tests/test_staging527_controller.py'),*b['work_unit']['causal_experiment']['evidence']]:b['source_bindings'][q['path']]=q
 for step in steps:b['source_bindings'][step['native_recipe']['path']]=step['native_recipe']
 for row in sources:row['binding']=bind(row['binding']['path'])
 next(x for x in sources if x['id']=='strategy495')['binding']=bind(strategy)
 rec=save('SOURCE_RECONCILIATION599.json',dict(changes=changes,scope=b['strategy'],authority=auth))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='staging527-c599';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/staging527/knowledge-task599.json';save('knowledge-task599.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet599.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in sources if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 b['work_unit']['causal_experiment'].update(unknown='Do final598motion and301exit satisfy the distinct original drop targets at actual rates?',hypothesis='Dense timed phase/actual context plus retained revealing controls distinguish a valid gesture from a staging-only or contact-only false pass.',discriminator=b['early_proof'],success_prediction='Carry/descent/plant/exit each have paired evidence with no known scoped defects; human AVand artistic acceptance remain explicitly pending.',failure_prediction='A phase mismatch or new interface defect blocks affected readiness, regardless of old body checkpoint or tests.',failure_response='Repair the exact failed phase; do not relax image qualification or promote another task.')
 pp.source_context(R,dict(context_sources=sources));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief599.json',b);save('steps599.json',steps)
 C.revise(T,b,auth,'Read-only599collects exact598dense matched/reverse and actual424/425camera context. Reconcile inspected phase contracts, clocks and engine changes; preserve prior failures/limits. No posing, readiness waiver or new reviewer calls.','staging527-revise599',grounding=dict(context_sources=sources,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 print('599mounted-body proof prepared.')
