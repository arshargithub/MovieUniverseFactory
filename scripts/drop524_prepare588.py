"""Read-only full-window evidence, preserving original task/authority and failed history."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();D=R/'results/drop523-initial-side';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 s=C.state(T);assert s['cycle']==587;b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/drop523-initial-side/DIRECTOR523_524.md');parent=bind('.runtime/factory-native/drop524-c587-dropCompact/scene.blend')
 b['strategy']='Freeze587compact opening carry and initial forearm-led side drop; reopen/save unchanged native, render all25frames at actual24fps in fixed full-shot and revealing whole-arm reverse plus hand endpoint/axial controls. Independently ray-test actual reopened shaft cap. No new pose/art changes.'
 b['early_proof']='Preserved exact source/UV/material and zero wrist boundaries already measured587; actual588reopen outputs must hash/decode, cover276..300without gaps and preserve ground clearance. Inspect entire claimed arm/drop and blast radius, compare438..462reference. Known frame-visible defects block handoff; Director313normal-speed judgment remains pending.'
 strategy='results/drop523-initial-side/STRATEGY588.md';(R/strategy).write_text('# Initial drop temporal proof588\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n\nAccepted fist stays frozen. Source587was not promoted as accepted art: read-only evidence only. Hoist, flag simulation, whole leader, opposite arm and broader appearance remain excluded. Original524grant through591, no new resources.\n')
 for x in b['expert_plan']['realizations'].values():x.update(method=b['strategy'],early_proof=b['early_proof'])
 b['work_unit']['allowed_domains']=['Read-only save/reopen and evidence cameras; no geometry, pose, material, lighting or source master edits. Review derivatives may crop/annotate actual frames without retiming.']
 b['work_unit']['frozen_domains']=['All587native authoring and accepted523/509hand form, horse/rear/tail, other arm, production cameras/world/audio/masters; no hoist or flag acceptance.']
 if 'nihang_save' not in b['work_unit']['operations']:b['work_unit']['operations'].append('nihang_save')
 b['work_unit']['causal_experiment'].update(unknown='Does587initial side-drop read as compact forearm-led downward ground tap without a wrist/hand/interface regression across every frame?',hypothesis='Fixed coherent501distal stitch and48body-rim join plus compact raised opening preserve exact grip throughout initial descent.',discriminator=b['early_proof'],success_prediction='All25reopened full/reverse frames and ground checks support scoped handoff with Director AV pending.',failure_prediction='Forward reach/shelf, kink/crack, float/penetration or snap remains FAIL/internal.',failure_response='Use remaining original slots only for the exposed causal defect, preserving accepted hand.')
 b['source_bindings'][parent['path']]=parent
 for q in ['src/movie_factory/adapters/blender/nihang_control.py','.runtime/factory-native/drop524-c587-dropCompact/drop524-trial.json','results/drop523-initial-side/587-dropCompact-transport.json','results/drop523-initial-side/COMPACT_STRATEGY587.md',strategy]:b['source_bindings'][q]=bind(q)
 steps=[]
 def step(name,recipe,first=False):
  rb=save(name+'-recipe588.json',recipe);item=dict(id=name,kind='proof',depends_on=[] if first else ['saveWindow'],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,acceptance=b['early_proof'])
  if first:item['native_parent']=parent
  steps.append(item)
 step('saveWindow',dict(operation='nihang_save',frame=276,width=640,height=640,samples=4),True)
 for name,view,frames in [('fullA','connection519_drop_full',list(range(276,292))),('fullB','connection519_drop_full',list(range(292,301))),('reverseA','connection519_chain_reverse',list(range(276,292))),('reverseB','connection519_chain_reverse',list(range(292,301))),('palm','connection519_palmar',[300]),('axial','connection519_axial',[276,288,300])]:step(name,dict(operation='nihang_frames',frame=frames[0],frames=frames,view=view,width=640,height=640,samples=4))
 d=b['production_contract397'];d['input_proofs']=[];d['operations']=[dict(id=x['id'],recipe=x['native_recipe'],requires=[] if i==0 else ['transport'],produces=['transport'],prerequisite_steps=[] if i==0 else ['saveWindow'],**{'class':'control'}) for i,x in enumerate(steps)]
 d['scope'].update(question=b['work_unit']['causal_experiment']['unknown'],first_operation='saveWindow',discriminator=b['early_proof'],success_next='Scoped Director initial-drop review with actual reference and technical metadata; no new artist acceptance.',failure_next='Keep visible failures internal and correct only their causal domain within original slots.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='progress') for x in steps if x['id']!='saveWindow'}}
 changes=[]
 for k,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:changes.append(dict(before=v,after=q,reason='Reviewed587successful exact source/contact report;588adds independent reopened ground-cap probe and current524status, without art or authority expansion.'))
  b['source_bindings'][k]=q
 for x in src:x['binding']=bind(x['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 for x in steps:b['source_bindings'][x['native_recipe']['path']]=x['native_recipe']
 rec=save('SOURCE_RECONCILIATION588.json',dict(changes=changes,scope=b['strategy']))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='drop524-c588';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/drop523-initial-side/c588-knowledge-task.json';save('c588-knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('c588-knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief588.json',b);save('steps588.json',steps)
 C.revise(T,b,auth,'Read-only dense initial-drop proof from actual587native; original limits/history and hand authority retained.', 'drop524-revise588',grounding=dict(context_sources=src,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 print('588read-only temporal evidence prepared.')
