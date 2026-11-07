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
 s=C.state(T);assert s['cycle']==585;b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/drop523-initial-side/DIRECTOR523_524.md')
 b['strategy']='Preserve the successful fixed-topology fist/wrist and fit only a constant lower shaft endpoint extension below the clasp, using actual terrain rays and cap vertices. Keep upper shaft point, prop/hand transforms, identity and all other performance unchanged. Qualify initial276..300drop; record its outgoing299/300interface for separate hoist.'
 b['early_proof']='All25frames must pass zero wrist boundary, canonical hand/source UV/material and frozen-bone checks; cap-ground penetration<=3mm, terminal contact<=6mm and final rebound<=2cm. Actual full/reverse/palm images, then contiguous intended/reverse video compared with original film. No hoist/flag acceptance.'
 strategy='results/drop523-initial-side/STRATEGY586.md';(R/strategy).write_text('# Failed low-pose diagnostic586\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n\nHand error11.07micrometres; final-fist error10.24micrometres;42open local edges, raw shape and other bones unchanged; actual low butt16.7–18.2cm above ground. Capturing failures before geometric patching prevents solving a wrong target. No new variant, full playback or guard weakening. Original20slot grant through591.\n')
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 b['work_unit']['allowed_domains']=['Fixed lower shaft endpoint fit<=0.35m on copied curve data only, no animated length or upper-point/clasp change; outgoing299/300interface recorded.','One derived coherent hand/bridge carrier with source-exact hand faces/UV/material and fixed501distal topology; only bridge shape keys bend. Replace sourceGNdistal spatial merge with this carrier. Original input objects preserved.','One nonrendered Boolean attachment-membership attribute on hand/bridge and corresponding local GNselection; no UV/normal/pigment/shape change.','Existing524support animation and bridge posing, plus reversible hand/bridge local-origin translation only; preserve canonical source shape within1e-7m. No sculpt, UV/material or raw body coordinate edit.']
 b['work_unit']['frozen_domains']=['Canonical accepted fist geometry/material/UV, raw body source coordinates, other bones/arm, horse/rear/tail, production cameras/world/audio/masters. Pole-ground fit remains next work, no hoist/flag finish.']
 b['source_bindings']['src/movie_factory/adapters/blender/nihang_drop524_stitch.py']=bind('src/movie_factory/adapters/blender/nihang_drop524_stitch.py')
 b['source_bindings']['results/drop523-initial-side/GROUND_STRATEGY586.md']=bind('results/drop523-initial-side/GROUND_STRATEGY586.md')
 b['source_bindings']['results/drop523-initial-side/DIAGNOSIS581.md']=bind('results/drop523-initial-side/DIAGNOSIS581.md')
 b['source_bindings']['.runtime/factory-native/grip508-c553-gripTarget/alignment508.json']=bind('.runtime/factory-native/grip508-c553-gripTarget/alignment508.json')
 b['source_bindings']['results/drop523-initial-side/HANDLER_REVIEW578.md']=bind('results/drop523-initial-side/HANDLER_REVIEW578.md')
 b['work_unit']['causal_experiment'].update(unknown='Can a constant lower shaft fit achieve a physically credible terminal ground tap while keeping the successful hand/wrist performance unchanged?',hypothesis='One fixed coherent hand/bridge topology cannot develop distal cracks from changing merge clusters. Only the separated body-proximal48rim remains dynamically joined.',discriminator=b['early_proof'],success_prediction='Actual failed pose visible with strict failure preserved; no saved art.',failure_prediction='Missing views or false guard pass rejects diagnostic.',failure_response='Repair only the actual evidence gap, no broad artistic restart.')
 recipe=save('dropGround-recipe586.json',dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='drop_ground524')]))
 step=dict(id='dropGround',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=recipe,native_parent=bind('.runtime/factory-native/grip521-c571-carryConnection/scene.blend'),acceptance=b['early_proof']);steps=[step]
 d=b['production_contract397'];d['operations']=[dict(id='dropGround',recipe=recipe,requires=['target_form'],produces=['transport'],prerequisite_steps=[],**{'class':'binding'})];d['input_proofs'][0]['consumer_steps']=['dropGround'];d['scope'].update(question=b['work_unit']['causal_experiment']['unknown'],first_operation='dropGround',discriminator=b['early_proof'],success_next='Actual internal failed-image diagnosis then correction, not Director review.',failure_next='Keep failed pose internal; no artistic/ready claim.')
 for row in b['requirements']:
  if row['id']=='director_av':row['criterion']='Director reviews complete initial side-drop276..300with actual frame/FPS metadata and original reference; hoist/flag separate.'
 old=b['outcome_review463']['manifest'];manifest=copy.deepcopy(p.read_json(R,old['path']))
 for claim in manifest['claims']:
  if claim['id']=='drop_tap':claim['candidate_frames']=[298,299,300]
 mb=save('outcome586.json',manifest);ab=save('outcome586-amendment.json',dict(decision='approve_outcome_amendment463',old=old,new=mb,human_source=auth,reason='523/524initial-drop scope before separate hoist. All positive outcome assertions retained; tap evidence mapped to actual terminal298..300, not unqualified next-phase303/306.'))
 b['outcome_review463'].update(manifest=mb,amendment=ab)
 b['source_bindings'][mb['path']]=mb;b['source_bindings'][ab['path']]=ab
 b['quality511']['evidence_conditions']['leader']['drop_tap']=[dict(engine='BLENDER_EEVEE',frame=f,height=640,width=640,subject='MF coherent Nihang body',view=v) for f in [298,299,300] for v in ['connection519_drop_full','connection519_chain_reverse']]
 for criterion in b['production_contract397']['criteria']:
  if criterion['id']=='director_av':criterion['anchor']=next(x['criterion'] for x in b['requirements'] if x['id']=='director_av')
 b['output_review485']={'evidence_steps':{'dropGround':dict(criteria=['leader','grasp_form475'],role='progress')}}
 changes=[]
 for k,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:changes.append(dict(before=v,after=q,reason='Reviewed closed precision normalization and actual boundary/digit inventory; all thresholds and canonical form remain unchanged.'))
  b['source_bindings'][k]=q
 for row in src:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 for q in [recipe,bind(strategy),bind('.runtime/factory-native/drop524-c575-dropTrial/drop524-trial.json')]:b['source_bindings'][q['path']]=q
 rec=save('SOURCE_RECONCILIATION586.json',dict(changes=changes,scope='Actual575failed readback before any geometry patch; exact571source, original budget/history and guards.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='drop524-c586';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/drop523-initial-side/c586-knowledge-task.json';save('c586-knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('c586-knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief586.json',b);save('steps586.json',steps)
 C.revise(T,b,auth,'Actual575strict failure retained;586captures failed low full/reverse/palm before choosing a physical correction. No guard relaxation or failed-source promotion.','drop524-revise586',grounding=dict(context_sources=src,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 print('586failed-endpoint diagnostic prepared.')
