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
 s=C.state(T);assert s['cycle']==584;b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/drop523-initial-side/DIRECTOR523_524.md')
 b['strategy']='Create one coherent hand/bridge carrier by explicit501vertex cyclic topological stitch, copying accepted source hand coordinates/faces/UV/material. Keep original source objects unchanged. Pose only432bridge vertices; disable dynamic distal spatial merge, retain true48proximal body attachment. Same reference motion and strict every-frame guards.'
 b['early_proof']='Combined topology has exactly48open proximal vertices, no distal boundary. Every31frame zero wrist boundary, rigid/canonical accepted hand, sourceUV/material and other bones preserved; actual low full/reverse/palm evidence. Ground hover remains separately open.'
 strategy='results/drop523-initial-side/STRATEGY585.md';(R/strategy).write_text('# Failed low-pose diagnostic585\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n\nHand error11.07micrometres; final-fist error10.24micrometres;42open local edges, raw shape and other bones unchanged; actual low butt16.7–18.2cm above ground. Capturing failures before geometric patching prevents solving a wrong target. No new variant, full playback or guard weakening. Original20slot grant through591.\n')
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 b['work_unit']['allowed_domains']=['One derived coherent hand/bridge carrier with source-exact hand faces/UV/material and fixed501distal topology; only bridge shape keys bend. Replace sourceGNdistal spatial merge with this carrier. Original input objects preserved.','One nonrendered Boolean attachment-membership attribute on hand/bridge and corresponding local GNselection; no UV/normal/pigment/shape change.','Existing524support animation and bridge posing, plus reversible hand/bridge local-origin translation only; preserve canonical source shape within1e-7m. No sculpt, UV/material or raw body coordinate edit.']
 b['work_unit']['frozen_domains']=['Canonical accepted fist geometry/material/UV, raw body source coordinates, other bones/arm, horse/rear/tail, production cameras/world/audio/masters. Pole-ground fit remains next work, no hoist/flag finish.']
 b['source_bindings']['src/movie_factory/adapters/blender/nihang_drop524_stitch.py']=bind('src/movie_factory/adapters/blender/nihang_drop524_stitch.py')
 b['source_bindings']['results/drop523-initial-side/STITCH_STRATEGY585.md']=bind('results/drop523-initial-side/STITCH_STRATEGY585.md')
 b['source_bindings']['results/drop523-initial-side/DIAGNOSIS581.md']=bind('results/drop523-initial-side/DIAGNOSIS581.md')
 b['source_bindings']['.runtime/factory-native/grip508-c553-gripTarget/alignment508.json']=bind('.runtime/factory-native/grip508-c553-gripTarget/alignment508.json')
 b['source_bindings']['results/drop523-initial-side/HANDLER_REVIEW578.md']=bind('results/drop523-initial-side/HANDLER_REVIEW578.md')
 b['work_unit']['causal_experiment'].update(unknown='Does fixed one-to-one distal topology remove the per-frame merge instability while preserving the exact accepted fist?',hypothesis='One fixed coherent hand/bridge topology cannot develop distal cracks from changing merge clusters. Only the separated body-proximal48rim remains dynamically joined.',discriminator=b['early_proof'],success_prediction='Actual failed pose visible with strict failure preserved; no saved art.',failure_prediction='Missing views or false guard pass rejects diagnostic.',failure_response='Repair only the actual evidence gap, no broad artistic restart.')
 recipe=save('dropStitched-recipe585.json',dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='drop_stitched524')]))
 step=dict(id='dropStitched',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=recipe,native_parent=bind('.runtime/factory-native/grip521-c571-carryConnection/scene.blend'),acceptance=b['early_proof']);steps=[step]
 d=b['production_contract397'];d['operations']=[dict(id='dropStitched',recipe=recipe,requires=['target_form'],produces=['transport'],prerequisite_steps=[],**{'class':'binding'})];d['input_proofs'][0]['consumer_steps']=['dropStitched'];d['scope'].update(question=b['work_unit']['causal_experiment']['unknown'],first_operation='dropStitched',discriminator=b['early_proof'],success_next='Actual internal failed-image diagnosis then correction, not Director review.',failure_next='Keep failed pose internal; no artistic/ready claim.')
 b['output_review485']={'evidence_steps':{'dropStitched':dict(criteria=['leader','grasp_form475'],role='progress')}}
 changes=[]
 for k,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:changes.append(dict(before=v,after=q,reason='Reviewed closed precision normalization and actual boundary/digit inventory; all thresholds and canonical form remain unchanged.'))
  b['source_bindings'][k]=q
 for row in src:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 for q in [recipe,bind(strategy),bind('.runtime/factory-native/drop524-c575-dropTrial/drop524-trial.json')]:b['source_bindings'][q['path']]=q
 rec=save('SOURCE_RECONCILIATION585.json',dict(changes=changes,scope='Actual575failed readback before any geometry patch; exact571source, original budget/history and guards.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='drop524-c585';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/drop523-initial-side/c585-knowledge-task.json';save('c585-knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('c585-knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief585.json',b);save('steps585.json',steps)
 C.revise(T,b,auth,'Actual575strict failure retained;585captures failed low full/reverse/palm before choosing a physical correction. No guard relaxation or failed-source promotion.','drop524-revise585',grounding=dict(context_sources=src,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 print('585failed-endpoint diagnostic prepared.')
