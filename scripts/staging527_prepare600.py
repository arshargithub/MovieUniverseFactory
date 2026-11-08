"""One lower-plant discriminator after actual599original-intent rejection."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep,director_acceptance519 as accepted
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();D=R/'results/staging527';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n');return bind('results/staging527/'+n)
 s=C.state(T);assert s['cycle']==599;b=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['brief']);sources=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/staging527/DIRECTOR527.md')
 old=b['outcome_review463']['manifest'];m=p.read_json(R,old['path']);active=b['outcome_review463']['claims'];targets=[];ids=[]
 original=next(a['assertion'] for a in m['anchors'] if a['id']=='director460')
 leader=next(c for c in b['production_contract397']['criteria'] if c['id']=='leader');leader['anchor']=original
 for c in copy.deepcopy(m['claims']):
  if c['id'] not in active:continue
  c['id']=c['id'].replace('527','600');c['cell']=c['id'];c['anchor']='director460'
  if c['phase']=='plant':c['positive_feature']='A low, nearly extended spear arm places the fist beside/below the hip at the ground tap, with a natural wrist; ground clearance, an upright shaft or sealed fingers cannot substitute for the opened arm.'
  m['claims'].append(c);ids.append(c['id']);leader['cells'].append(c['cell']);targets.append(dict(id=c['phase'],claim=c['id'],positive_target=c['positive_feature'],reference_phase='plant' if c['phase']=='exit' else c['phase'],observation_method='Original full-arm assertion, matched/reverse projected hand/elbow/hip and actual native upper/lower/wrist plus pole ground; inspect wrist first, then source/horse guards.',**{k:c[k] for k in ['criterion','cell','reference','reference_frames','candidate_frames','views']}))
 manifest=save('outcome600.json',m);am=save('outcome600-amendment.json',dict(decision='approve_outcome_amendment463',old=old,new=manifest,human_source=auth,reason='Restore original director460near-extension omitted by weaker599plant wording. Same527authorized work; original assertions and failures retained. No new creative direction.'))
 b['outcome_review463'].update(manifest=manifest,amendment=am,claims=ids);b['reference_staging527']['motion_phases']['targets']=targets;b['reference_staging527']['staging'].update(stage='correction')
 b['intent']=b['audience_result']='Test an actually lower, opened spear-arm plant with natural wrist, preserving exact accepted fist, mounted staging and horse.'
 b['strategy']='From exact571accepted form, retain592body/rein staging and598contact recipe. Lower only the terminal forearm direction; keep the same contact clock and world plant through301. Inspect low wrist/hip and reverse first. Reject an unnatural wrist even if arm extension improves. No hand sculpt or horse change.'
 b['early_proof']='Actual276/296/301matched/reverse/palmar/dorsal and full pole/ground. All26raw/form/horse/boundary/ground guards stay strict. A lowered fist must remain supported naturally; known frame defects block all readiness. Dense601only if static worst poses survive.'
 b['exclusions']='No accepted grip shape/horse/rearing/tail change, new identity, hoist/flag completion, calls/spend/model change, camera-edit or production acceptance.'
 b['expert_plan']['beat_intents']={'exchange':b['intent']}
 for beat in b['expert_plan']['beats']:beat['audience_read']=b['intent']
 for req in b['requirements']:
  if req['id']=='leader':req['criterion']=original
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 b['work_unit'].update(id='staging527-low-plant-discriminator',primary_outcome=b['intent'],operations=['nihang_patch','nihang_frames'])
 b['work_unit']['allowed_domains']=['Left arm pose276..301, existing articulated bridge and rigid unchanged fist/pole transform, fixed lower shaft endpoint adjustment within0.35m; retain tested592mounted frame. Temporary diagnostic cameras only.']
 b['work_unit']['frozen_domains']=['Exact accepted local fist/UV/material; horse geometry/placement/heading/local rearing/tail; pelvis, source masters, clothing identity, scenery/audio. No hoist/flag or whole-leader acceptance.']
 b['work_unit']['causal_experiment'].update(unknown='Can the accepted rigid clasp support a low near-extended plant with upright spear without an extreme wrist?',hypothesis='A steeper downward terminal forearm lowers the fist beside hip while source-exact clasp and bridge still permit a natural wrist.',discriminator=b['early_proof'],success_prediction='Low opened arm AND natural wrist in matched and reverse, accepted grasp and horse unchanged.',failure_prediction='An opened arm with bent/rolled wrist or torn junction falsifies this rigid-clasp configuration.',failure_response='Stop patching the connector; distinguish accepted static clasp from incompatible moving orientation and report concrete alternatives.')
 b['work_unit']['scope_decision'].update(rationale=b['strategy'],worst_proof='Low plant296wrist and301exit in reverse before dense motion.',integration_proof=b['early_proof'],independent_judgment='Original director460positive near-extension and reference462, no forward shelf or concealed wrist fold; numerical seal is not artistic readiness.')
 recipe=save('stageBody-recipe600.json',dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='lowplant_drop527')]))
 steps=[dict(id='stageBody',kind='proof',depends_on=[],requirements=[x['id'] for x in b['requirements']],native_recipe=recipe,native_parent=bind('.runtime/factory-native/grip521-c571-carryConnection/scene.blend'),acceptance=b['early_proof'])]
 for name,view in [('matched','connection519_stage_reference'),('reverse','connection519_stage_reverse'),('palm','connection519_palmar'),('dorsal','connection519_dorsal'),('film','connection519_drop_full')]:
  rb=save(name+'-recipe600.json',dict(operation='nihang_frames',frame=276,frames=[276,296,301],view=view,width=640,height=640,samples=4));steps.append(dict(id=name,kind='proof',depends_on=['stageBody'],requirements=[x['id'] for x in b['requirements']],native_recipe=rb,acceptance='Actual static discriminator and interfaces only; no motion/artistic acceptance.'))
 contract=b['production_contract397'];contract['operations']=[dict(id=x['id'],recipe=x['native_recipe'],requires=['target_form'] if i==0 else ['transport'],produces=['transport'],prerequisite_steps=[] if i==0 else ['stageBody'],**{'class':'binding' if i==0 else 'control'}) for i,x in enumerate(steps)];contract['input_proofs']=[dict(id=accepted.ID523,kind='target_form',conditions=accepted.CONDITIONS523,artifact=steps[0]['native_parent'],director_acceptance519=dict(path=accepted.RECORD523,sha256=accepted.RECORD523_SHA),consumer_steps=['stageBody'])];contract['scope'].update(first_operation='stageBody',question=b['work_unit']['causal_experiment']['unknown'],discriminator=b['early_proof'],changes=[dict(domain='Terminal forearm direction with existing coupled rigid grasp/prop/bridge',control='One finite near-extended plant hypothesis; strict unchanged form/horse and natural wrist veto.')],invariants=[dict(condition='Exact accepted local hand and horse preserved.',owner='director')],smaller_proof='Plant296then301reverse/palm before dense animation.',success_next='Read-only601dense original-rate evidence.',failure_next='Reject rigid-clasp support assumption and expose material tradeoff, no compensating sculpt.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='progress') for x in steps if x['id']!='stageBody'}}
 for target in targets:b['quality511']['evidence_conditions']['leader'][target['cell']]=copy.deepcopy(b['quality511']['evidence_conditions']['leader']['staging_support'])
 strategy='results/staging527/STRATEGY600.md';(R/strategy).write_text('#600low plant discriminator\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n')
 allowed={'src/movie_factory/reference_staging527.py','src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/adapters/blender/nihang_pose527.py','tests/test_staging527_native.py'};changes=[]
 for key,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:assert v['path'] in allowed,('Unreviewed drift',v['path']);changes.append(dict(before=v,after=q,reason='Reviewed finite600low-plant profile and coverage test; no generic authoring expansion.'))
  b['source_bindings'][key]=q
 for q in [manifest,am,auth,bind('results/staging527/599-INTERNAL-OBSERVATIONS.md'),bind('src/movie_factory/adapters/blender/nihang_pose527.py'),bind('src/movie_factory/reference_staging527.py'),bind('tests/test_staging527_native.py'),bind(strategy),bind('results/staging527/CAP_PROFILE.json')]:b['source_bindings'][q['path']]=q
 for step in steps:b['source_bindings'][step['native_recipe']['path']]=step['native_recipe']
 for row in sources:row['binding']=bind(row['binding']['path'])
 next(x for x in sources if x['id']=='strategy495')['binding']=bind(strategy)
 rec=save('SOURCE_RECONCILIATION600.json',dict(changes=changes,authority=auth,scope=b['strategy']))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='staging527-c600';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/staging527/knowledge-task600.json';save('knowledge-task600.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet600.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in sources if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=sources));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief600.json',b);save('steps600.json',steps)
 C.revise(T,b,auth,b['strategy'],'staging527-revise600',grounding=dict(context_sources=sources,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 print('600low plant prepared, same task/caps.')
