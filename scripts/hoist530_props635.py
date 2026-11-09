"""One exact-source prop dependency inspection, preserving the original task."""
import copy,json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
N=int(sys.argv[1]) if len(sys.argv)>1 else 635
assert N in {635,636}
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');E=R/f'results/hoist530/c{N}';E.mkdir(exist_ok=True)
with scope():
 s=C.state(T);assert s['cycle']==N-1
 b=p.read_json(R,'results/hoist530/c634/brief.json');sources=copy.deepcopy(s['direction']['context_sources']);bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));auth=bind('results/hoist530/DIRECTOR530.md');parent=bind('.runtime/factory-native/hoist530-c634-motion/scene.blend')
 def save(n,v):
  q=E/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 b.update(scope='635read-only actual spearhead/shaft/tie/cloth ownership and visibility inspection on634motion. No arm/hand/horse/prop pose, geometry, visibility, material or simulation changes.',strategy='Read13actual source poses in pole coordinates, preserving raw data and original frame; distinguish a disappearing spearhead caused by animation/visibility/ownership from edge-on geometry and establish cloth attachment coordinates before construction.',early_proof='Actual source-bound props530.json with per-frame geometry bounds, matrices, visibility, parent inverses, constraints and driver paths plus matching before/after raw hashes. No render or art claim; use existing634intended/crop evidence to interpret readback.')
 b['scope']=b['scope'].replace('635read',str(N)+'read')
 b['exclusions']='No native artistic corrections, accepted hand/drop/head/horse/rearing/tail changes, new camera/style/audio, spending, calls or uploads.'
 b['diagnostic_package528']['guard_reports528']=['props530.json']
 u=b['work_unit'];u.update(id='hoist530-prop-study',phase='hoist_source_study530',primary_outcome='Identify the actual cause of the disappearing spearhead and exact current-input flag attachment before a bounded complete-spear repair.',operations=['nihang_patch'],allowed_domains=['Read-only evaluated prop ownership/geometry/visibility export and diagnostic metadata.'],frozen_domains=['All634poses and surfaces, grip/drop/head/horse/rearing/tail, materials, cameras and accepted masters.'])
 u['appearance_proof'].update(motion_source=parent,poses=[301,317,330,348,376]);u['scope_decision'].update(current_child=u['id'],rationale=b['strategy'],worst_proof='Actual301visible head versus330bare shaft; pole-local actual head/shaft bounds and hide state.',integration_proof=b['early_proof']);u['causal_experiment'].update(unknown='Is the apparent loss of the spearhead caused by visibility/animation, transform ownership, or edge-on projection, and do inherited flag attachment coordinates still fit?',hypothesis='Actual evaluated prop geometry and hide/parent data in one pole frame distinguish these causes without disturbing the useful moving gesture.',discriminator=b['early_proof'],success_prediction='Complete unchanged-source geometry/visibility readback supports one cause-specific prop integration.',failure_prediction='Unknown source, missing/empty geometry or inconsistent restoration blocks construction.',failure_response='Repair readback only; no guessed hand, spearhead or flag fitting.')
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 rb=save('inspect.json',dict(operation='nihang_patch',frame=330,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='inspect_props530')]))
 req=[x['id'] for x in b['requirements']];steps=[dict(id='props',kind='proof',depends_on=[],requirements=req,native_recipe=rb,native_parent=parent,acceptance=b['early_proof'])]
 d=b['production_contract397'];d['input_proofs']=[];d['operations']=[dict(id='props',recipe=rb,requires=[],produces=['transport'],prerequisite_steps=[],**{'class':'control'})];d['scope'].update(decision='change_method',first_operation='props',question=u['causal_experiment']['unknown'],discriminator=b['early_proof'],changes=[dict(domain='Read-only current prop evidence',control='Exact634motion and all accepted actor/hand/horse domains frozen.')],smaller_proof='Actual pole-frame geometry and visibility before any prop change.',success_next='Cause-specific spear assembly and current-pole cloth rebake, retaining the useful arm path.',failure_next=u['causal_experiment']['failure_response'],evidence=dict(authority=auth,observations=bind('results/hoist530/OBSERVATIONS634.md'),method=bind('results/hoist530/PROPS_METHOD_REVIEW635.md')))
 if N==636:
  d['scope']['evidence'].update(implementation_failure=bind('results/hoist530/OBSERVATIONS635.md'),correction=bind('results/hoist530/PROPS_METHOD_REVIEW636.md'))
 b['reference_staging527']['motion_phases']['unit_phase']=u['phase'];b['output_review485']['evidence_steps']={}
 changed={'src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/production_contracts.py','tests/test_hoist530.py'}
 for key,old in list(b['source_bindings'].items()):
  now=bind(old['path'])
  if old!=now:assert old['path'] in changed,('UNREVIEWED_DRIFT',old['path'])
  b['source_bindings'][key]=now
 for x in [parent,rb,bind('src/movie_factory/adapters/blender/nihang_props530.py'),bind('results/hoist530/OBSERVATIONS634.md'),bind('results/hoist530/PROPS_METHOD_REVIEW635.md'),bind('results/hoist530/c634/spearhead330.png')]:b['source_bindings'][x['path']]=x
 for x in d['scope']['evidence'].values():b['source_bindings'][x['path']]=x
 kt=p.read_json(R,b['knowledge_task']);kt.update(id=f'hoist530-c{N}-prop-ownership',query='Read-only current spearhead/shaft/flag geometry ownership, actual visibility and parent frame, changed pole invalidates cloth, preserve accepted moving hand/actor/horse.');kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kb=save('knowledge-task.json',kt);pkt=p.task_packet(R,kt);assert pkt['dispatch_ready'],pkt['blockers'];save('knowledge-packet.json',pkt);b.update(knowledge_task=kb['path'],knowledge_digest=pkt['packet_digest']);b['source_bindings'][kb['path']]=kb;next(x for x in sources if x['id']=='controls')['binding']=kb
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap['sources_digest']=p.digest(sources);cb=save('CONTEXT.json',cap)
 pp.source_context(R,dict(context_sources=sources,context_expansion528=cb));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.revise(T,b,auth,b['scope'],f'hoist530-revise{N}',grounding=dict(context_sources=sources,context_expansion528=cb,reason=b['scope'],evidence=d['scope']['evidence']));print(f'Prepared{N}read-only prop dependency inspection; no artist corrections or authority reset.')
