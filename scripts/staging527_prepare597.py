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
 s=C.state(T);assert s['cycle']==596;b=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['brief']);sources=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/staging527/DIRECTOR527.md')


 b['intent']=b['audience_result']='Audit the retained595initial spear-drop motion and actual boundary/blast-radius behavior before any phase-readiness claim.'
 b['expert_plan']['beat_intents']={'exchange':b['intent']}
 b['strategy']='Save/reopen the exact595derivative without authoring. Reuse exact596dense frames; read252..324boundary controls from the true camera and matched diagnostic view. Compare original reference and check contact, pose snaps and old flag/cache dependencies. No art promotion from transport.'
 b['early_proof']='Exact595input, admitted no-edit save, native images/actual24fpsclock; all25phase frames plus both actual boundaries. Any visible snap, detached interface or stale flag blocks affected readiness. Director owns fullspeedAV; frame review is not a fabricated motion pass.'
 b['exclusions']='No pose/mesh/cloth edits, accepted-master changes, new calls/spending or production acceptance.'
 b['reference_staging527']=p.read_json(R,'results/staging527/CORRECTION_REGISTRATION593.json');b['reference_staging527']['staging']['stage']='preservation_only'
 b['work_unit'].update(id='staging527-drop-motion-audit',phase='initial_side_drop_evidence',primary_outcome=b['intent'],operations=['nihang_save','nihang_frames'])
 for beat in b['expert_plan']['beats']:beat['audience_read']=b['intent']

 strategy='results/staging527/STRATEGY597.md';(R/strategy).write_text('#527 body-frame proof597\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n\nSource589found unrigged eyes/crown/beard and world rein curves. Their transforms/curves must accompany bone posing. This is a finite30degreehypothesis chosen from40degreecamera/bike offset, not a copied3Dreference angle. Keep horse world position/heading/local rear/tail unchanged. Reference approximate camera and original production camera both shown, no image-flip of final scene. Source original arm/drop remains unaccepted; torso plane first. No calls/spend/model change.\n')
 b['work_unit']['allowed_domains']=['Read-only save/reopen and bounded diagnostic cameras/frames; no pose/geometry/cache authoring.']
 b['work_unit']['frozen_domains']=['All actor/hand/horse/source geometry, UV/material, animation, prop/cloth/scenery/audio and accepted masters.']
 b['work_unit']['causal_experiment'].update(unknown='After the actual592body checkpoint, can the projected steep carry and side plant coexist with an upright prop, natural wrist and unchanged accepted fist? Can opening the torso independently of the gaze establish the reference mounted frame without detaching the head kit/hand/reins or altering approved horse performance?',hypothesis='Reference-facing high carry and low plant are achievable through actual arm depth and joint motion while the local fist stays fixed and the shaft upright.',discriminator=b['early_proof'],success_prediction='Carry forearm projects steeply, then wrist descends beside hip; forearm depth and cap-angle are exposed in reverse. Exact fist/shaft joins, upright fixed-length spear/ground and tested body/horse support survive.',failure_prediction='Any detached head kit, fist tear, false gaze, rigid ugly torso or bad saddle/rein interface rejects the candidate regardless of source hashes.',failure_response='Inspect actual worst owner/interface and revise only its causal control inside original13slots.',evidence=[auth,bind('.runtime/factory-native/staging527-c589-inspectStage/staging527-inspection.json'),bind('results/drop525-review-analysis/REJECTION_AND_MEASUREMENTS.json')])
 b['work_unit']['scope_decision'].update(rationale=b['strategy'],worst_proof='Actual276torso/seat/head/wrist reverse before full film/context view; all25frame geometry and frozen-horse controls.',integration_proof='Only after coherent mounted-frame method checkpoint, correct carry/near-extended plant/path; preserve source hand and all phase boundaries.',independent_judgment=b['early_proof'])
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])

 recipe=save('source-recipe597.json',dict(operation='nihang_save',frame=276,width=640,height=640,samples=4))
 parent=bind('.runtime/factory-native/staging527-c595-stageBody/scene.blend')
 steps=[dict(id='stageBody',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=recipe,native_parent=parent,acceptance=b['early_proof'])]
 for name,view,frames in [('handlesFilm','connection519_audit_handles527',[252,264,275,276,300,301,303,312,324]),('handlesReference','connection519_audit_reference527',[275,276,299,300,301,302,303,306,312])]:
  rb=save(name+'-recipe597.json',dict(operation='nihang_frames',frame=(276 if 276 in frames else frames[0]),frames=frames,view=view,width=640,height=640,samples=4));steps.append(dict(id=name,kind='proof',depends_on=['stageBody'],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,acceptance='Actual bounded diagnostic footage, including unqualified surrounding phases; no expanded pose/art acceptance.'))
 contract=b['production_contract397'];contract['operations']=[dict(id=x['id'],recipe=x['native_recipe'],requires=[] if i==0 else ['transport'],produces=['transport'],prerequisite_steps=[] if i==0 else ['stageBody'],**{'class':'control'}) for i,x in enumerate(steps)];contract['input_proofs']=[];contract['scope'].update(first_operation='stageBody',question='Do the actual595phase and boundaries retain believable support/contact/continuity?',discriminator=b['early_proof'],changes=[dict(domain='Evidence only',control='No native edits; named finite audit views do not expand artistic authority.')],invariants=[dict(condition='All original595authored data and accepted masters unchanged.',owner='director')],smaller_proof='Worst actual boundary images before any new whole-sequence render.',success_next='Scoped AVqueue only after all affected criteria actually closed.',failure_next='Repair the actual causal boundary or interface; no false all-performance pass.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='progress') for x in steps if x['id']!='stageBody'}}
 # Bind the inspected handler change, exact rejection and new source report; no unreviewed drift refresh.
 allowed={'src/movie_factory/adapters/blender/nihang_staging527.py','src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/adapters/blender/nihang_control.py','tests/test_staging527_native.py','src/movie_factory/adapters/blender/nihang_pose527.py','src/movie_factory/production_workflow.py','src/movie_factory/reference_staging527.py','tests/test_reference_staging527.py'};changes=[]
 for key,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:
   assert v['path'] in allowed,('Unreviewed drift',v['path']);changes.append(dict(before=v,after=q,reason='Reviewed597closed torso/head/owner pose and bounded named diagnostic cameras, no source shape or horse authoring.'))
  b['source_bindings'][key]=q
 for q in [parent,bind('results/staging527/596-INTERNAL-OBSERVATIONS.md'),bind('src/movie_factory/adapters/blender/nihang_pose527.py'),bind('results/staging527/BODY_CHECKPOINT592.json'),bind('results/staging527/CORRECTION_REGISTRATION593.json'),bind(strategy),bind('src/movie_factory/adapters/blender/nihang_control.py'),bind('src/movie_factory/adapters/blender/nihang_drop524_stitch.py'),bind('tests/test_staging527_native.py'),bind('tests/test_staging527_controller.py'),*b['work_unit']['causal_experiment']['evidence']]:b['source_bindings'][q['path']]=q
 for step in steps:b['source_bindings'][step['native_recipe']['path']]=step['native_recipe']
 for row in sources:row['binding']=bind(row['binding']['path'])
 next(x for x in sources if x['id']=='strategy495')['binding']=bind(strategy)
 rec=save('SOURCE_RECONCILIATION597.json',dict(changes=changes,scope=b['strategy'],authority=auth))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='staging527-c597';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/staging527/knowledge-task597.json';save('knowledge-task597.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet597.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in sources if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 b['work_unit']['causal_experiment'].update(unknown='Do actual source and matched cameras expose a discontinuity at the595pose boundary?',hypothesis='A disposable copy of the actual camera can reveal missing boundaries without modifying the saved source.',discriminator=b['early_proof'],success_prediction='All declared real boundary frames return for image comparison, with source595unchanged.',failure_prediction='A camera/attachment/pose defect remains explicit and blocks affected readiness.',failure_response='Repair only the actual causal interface; no claim from missing data.')
 pp.source_context(R,dict(context_sources=sources));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief597.json',b);save('steps597.json',steps)
 C.revise(T,b,auth,'594paired views improved carry/plant but exposed inherited7.3degreepole tilt and body-occluded palm camera.597levels actual shaft and narrows diagnostic camera distance; same accepted shape, body strategy, source571and grant. No resets.','staging527-revise597',grounding=dict(context_sources=sources,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 print('597mounted-body proof prepared.')
