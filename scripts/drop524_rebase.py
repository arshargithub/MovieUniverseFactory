"""Same task and scope, explicit source/handler reconciliation after blocked admission."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/drop523-initial-side';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 s=C.state(T);b=copy.deepcopy(s['brief']);q=bind('.runtime/factory-native/grip521-c571-carryConnection/scene.blend');b['source_bindings'][q['path']]=q;src=copy.deepcopy(s['direction']['context_sources']);changes=[];N=s['cycle']+1
 for key,old in list(b['source_bindings'].items()):
  new=bind(old['path'])
  if new!=old:changes.append(dict(before=old,after=new,reason='Read-only524phase now correctly classified as inspection; no artistic prerequisite bypass for carry. No geometry/runtime result or acceptance changed.'))
  b['source_bindings'][key]=new
 for row in src:row['binding']=bind(row['binding']['path'])
 rec=save(f'SOURCE_RECONCILIATION{N}.json',dict(changes=changes,reason='573blocked before native reservation: exact source571was present as parent but omitted from flat input pins. Add exact source binding; no substitute/artistic promotion.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']=f'drop524-source-{N}';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp=f'results/drop523-initial-side/c{N}-knowledge-task.json';save(f'c{N}-knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save(f'c{N}-knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b)
 auth=bind('results/drop523-initial-side/DIRECTOR523_524.md');C.revise(T,b,auth,'572pre-native contract mismatch retained. Read-only inspection phase classified explicitly; original source/scope/allowance preserved.',f'drop524-revise{N}',grounding=dict(context_sources=src,reason='Reviewed closed read-only phase contract integration.',evidence=dict(authority=auth,reconciliation=rec)))
 print('Revised',C.state(T)['cycle'])
