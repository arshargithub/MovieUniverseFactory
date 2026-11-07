"""One failed-endpoint image diagnostic; no failed-source/art consumption."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();D=R/'results/drop523-initial-side';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 s=C.state(T);assert s['cycle']==577;b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/drop523-initial-side/DIRECTOR523_524.md')
 b['strategy']='Map bridge proximal endpoints to actual existing521tagged body vertices, not any spatially coincident prejoin point. Retain canonical hand shape and pose, inspect actual boundary/nearby mesh owners. Merged-output numeric transport envelope is10um unchanged weld plus4native world-coordinate float32ULPs; independent rigid hand guard remains10um, canonical shape0.1um and zero open seams mandatory.'
 b['early_proof']='Actual31frame seam/frozen-bone/canonical-form checks, source tagged29point correspondence and300full/reverse/palm evidence. Physical hover and dark projections remain blockers until diagnosed and closed; no numeric art PASS.'
 strategy='results/drop523-initial-side/STRATEGY578.md';(R/strategy).write_text('# Failed low-pose diagnostic578\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n\nHand error11.07micrometres; final-fist error10.24micrometres;42open local edges, raw shape and other bones unchanged; actual low butt16.7–18.2cm above ground. Capturing failures before geometric patching prevents solving a wrong target. No new variant, full playback or guard weakening. Original20slot grant through591.\n')
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 b['work_unit']['allowed_domains']=['Existing524support animation and bridge posing, plus reversible hand/bridge local-origin translation only; preserve canonical source shape within1e-7m. No sculpt, UV/material or raw body coordinate edit.']
 b['work_unit']['frozen_domains']=['Canonical accepted fist geometry/material/UV, raw body source coordinates, other bones/arm, horse/rear/tail, production cameras/world/audio/masters. Pole-ground fit remains next work, no hoist/flag finish.']
 b['source_bindings']['results/drop523-initial-side/HANDLER_REVIEW578.md']=bind('results/drop523-initial-side/HANDLER_REVIEW578.md')
 b['work_unit']['causal_experiment'].update(unknown='Does restricting physical correspondence to actual source-tagged body rim resolve the live proximal seal, and what owns the dark nearby fragments?',hypothesis='Source-tagged physical membership avoids coincident but differently deforming body points; nearby evaluated source owners identify the dark fragments without speculative masking.',discriminator=b['early_proof'],success_prediction='Actual failed pose visible with strict failure preserved; no saved art.',failure_prediction='Missing views or false guard pass rejects diagnostic.',failure_response='Repair only the actual evidence gap, no broad artistic restart.')
 recipe=save('dropMatched-recipe578.json',dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='drop_matched524')]))
 step=dict(id='dropMatched',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=recipe,native_parent=bind('.runtime/factory-native/grip521-c571-carryConnection/scene.blend'),acceptance=b['early_proof']);steps=[step]
 d=b['production_contract397'];d['operations']=[dict(id='dropMatched',recipe=recipe,requires=['target_form'],produces=['transport'],prerequisite_steps=[],**{'class':'binding'})];d['input_proofs'][0]['consumer_steps']=['dropMatched'];d['scope'].update(question=b['work_unit']['causal_experiment']['unknown'],first_operation='dropMatched',discriminator=b['early_proof'],success_next='Actual internal failed-image diagnosis then correction, not Director review.',failure_next='Keep failed pose internal; no artistic/ready claim.')
 b['output_review485']={'evidence_steps':{'dropMatched':dict(criteria=['leader','grasp_form475'],role='progress')}}
 changes=[]
 for k,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:changes.append(dict(before=v,after=q,reason='Reviewed closed precision normalization and actual boundary/digit inventory; all thresholds and canonical form remain unchanged.'))
  b['source_bindings'][k]=q
 for row in src:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 for q in [recipe,bind(strategy),bind('.runtime/factory-native/drop524-c575-dropTrial/drop524-trial.json')]:b['source_bindings'][q['path']]=q
 rec=save('SOURCE_RECONCILIATION578.json',dict(changes=changes,scope='Actual575failed readback before any geometry patch; exact571source, original budget/history and guards.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='drop524-c578';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/drop523-initial-side/c578-knowledge-task.json';save('c578-knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('c578-knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief578.json',b);save('steps578.json',steps)
 C.revise(T,b,auth,'Actual575strict failure retained;578captures failed low full/reverse/palm before choosing a physical correction. No guard relaxation or failed-source promotion.','drop524-revise578',grounding=dict(context_sources=src,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 print('578failed-endpoint diagnostic prepared.')
