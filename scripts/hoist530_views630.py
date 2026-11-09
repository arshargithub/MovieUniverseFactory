import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');E=R/'results/hoist530/c630';E.mkdir(exist_ok=True)
with scope():
 s=C.state(T);assert s['cycle']==629;b=p.read_json(R,'results/hoist530/c629/brief.json');oldsteps=p.read_json(R,'results/hoist530/c629/steps.json');sources=copy.deepcopy(s['direction']['context_sources']);bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));auth=bind('results/hoist530/DIRECTOR530.md');parent=bind('.runtime/factory-native/hoist530-c629-pose/scene.blend')
 def save(n,v):
  q=E/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 b.update(scope='630read-only completion of629fixed hoist pose evidence; camera repair only, no pose variant or continuous motion.',strategy='Retain exact629three-pose scene. Repair530macro cameras to use actual donor-hand transform relative to accepted276rather than out-of-range527metadata. Render actual314/330/348side/reverse/macro/film controls; no pose authoring.',early_proof='First330palmar/dorsal checks plus already inspected330side, then314/348and original portrait. Same629140frameguard/source surfaces retained. Sparse scene cannot qualify continuous motion.')
 rb=save('source-read.json',dict(operation='nihang_save',frame=330,width=640,height=640,samples=4));req=[x['id'] for x in b['requirements']];steps=[dict(id='sourceRead',kind='proof',depends_on=[],requirements=req,native_recipe=rb,native_parent=parent,acceptance='Read-only629pose alias; no art promotion.')]
 for x in oldsteps:
  if x['id'] not in {'sourceRead','sourceContext','pose'}:
   y=copy.deepcopy(x);y['depends_on']=['sourceRead'];steps.append(y)
 d=b['production_contract397'];d['input_proofs']=[];d['operations']=[dict(id=x['id'],recipe=x['native_recipe'],requires=[] if i==0 else ['transport'],produces=['transport'],prerequisite_steps=x['depends_on'],**{'class':'control'}) for i,x in enumerate(steps)];d['scope'].update(decision='change_method',first_operation='sourceRead',question='Do the retained629fixed poses satisfy the revealing grasp/arm/reference controls once diagnostic cameras follow the actual hand?',discriminator=b['early_proof'],changes=[dict(domain='Diagnostic camera implementation only',control='No pose/mesh/production camera-track edits; same629pose/source guard.')],smaller_proof='330palmar/dorsal first, no new pose.',success_next='Complete pose review then continuous-motion work.',failure_next='Preserve actual visual failures; causal replan under original grant.',evidence=dict(authority=auth,observation=bind('results/hoist530/OBSERVATIONS629.md')))
 u=b['work_unit'];u['operations']=['nihang_save','nihang_frames'];u['allowed_domains']=['Read-only source save/reopen/render; new530macro camera follows actual rigid donor-hand frame. No native pose/geometry/material changes.'];u['frozen_domains']+=['All629sparse actor/prop/skin poses, not a new variant.'];u['appearance_proof']['motion_source']=parent
 b['output_review485']['evidence_steps']={x['id']:dict(criteria=['hoist530','grasp_form475'],role='intended' if x['id']=='context' else 'revealing') for x in steps[1:]}
 for k,v in list(b['source_bindings'].items()):
  now=bind(v['path'])
  if now!=v:assert v['path']=='src/movie_factory/adapters/blender/nihang_control.py',('DRIFT',v['path'])
  b['source_bindings'][k]=now
 for q in [parent,bind('results/hoist530/OBSERVATIONS629.md'),bind('.runtime/factory-native/hoist530-c629-pose/hoist530.json')]+[x['native_recipe'] for x in steps]:b['source_bindings'][q['path']]=q
 kt=p.read_json(R,b['knowledge_task']);kt['id']='hoist530-c630-camera-evidence';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kb=save('knowledge-task.json',kt);pkt=p.task_packet(R,kt);assert pkt['dispatch_ready'],pkt['blockers'];save('knowledge-packet.json',pkt);b.update(knowledge_task=kb['path'],knowledge_digest=pkt['packet_digest']);b['source_bindings'][kb['path']]=kb;next(x for x in sources if x['id']=='controls')['binding']=kb
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap['sources_digest']=p.digest(sources);cb=save('CONTEXT.json',cap)
 pp.source_context(R,dict(context_sources=sources,context_expansion528=cb));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.revise(T,b,auth,b['scope'],'hoist530-revise630',grounding=dict(context_sources=sources,context_expansion528=cb,reason=b['scope'],evidence=dict(authority=auth,observation=bind('results/hoist530/OBSERVATIONS629.md'))));print('Prepared630read-only camera proof, no pose variant.')
