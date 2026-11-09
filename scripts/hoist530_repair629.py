import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');D=R/'results/hoist530';E=D/'c629';E.mkdir(exist_ok=True)
with scope():
 s=C.state(T);assert s['cycle']==628
 b=p.read_json(R,'results/hoist530/c628/brief.json');steps=p.read_json(R,'results/hoist530/c628/steps.json');sources=copy.deepcopy(s['direction']['context_sources']);bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));auth=bind('results/hoist530/DIRECTOR530.md')
 def save(n,v):
  q=E/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 b['scope']=b['scope'].replace('proof628','proof629')+' Repairs628source binding and source-neighbor shape-key preservation only; same fixed pose-family hypothesis.'
 for k,v in list(b['source_bindings'].items()):
  now=bind(v['path'])
  if now!=v:assert v['path']=='src/movie_factory/adapters/blender/nihang_hoist530.py',('DRIFT',v['path'])
  b['source_bindings'][k]=now
 for st in steps:
  if st.get('native_parent'):b['source_bindings'][st['native_parent']['path']]=st['native_parent']
 x=bind('results/hoist530/OBSERVATIONS628.md');b['source_bindings'][x['path']]=x
 kt=copy.deepcopy(p.read_json(R,b['knowledge_task']));kt['id']='hoist530-c629-source-binding-repair';kt['inputs']={x['path']:x['sha256'] for x in b['source_bindings'].values() if not x['path'].endswith('knowledge-task.json')};kb=save('knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet.json',packet);b.update(knowledge_task=kb['path'],knowledge_digest=packet['packet_digest']);b['source_bindings'][kb['path']]=kb
 next(x for x in sources if x['id']=='controls')['binding']=kb
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap['sources_digest']=p.digest(sources);cb=save('CONTEXT.json',cap)
 pp.source_context(R,dict(context_sources=sources,context_expansion528=cb));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.revise(T,b,auth,'628rejected before native execution: bind exact626read-only native parent and preserve source-neighbor shape keys. Same fixed pose hypothesis, original grant/history and protected assets.','hoist530-revise629',grounding=dict(context_sources=sources,context_expansion528=cb,reason=b['scope'],evidence=dict(authority=auth,failure=x)))
 print('Prepared629; all explicit native parents bound.')
