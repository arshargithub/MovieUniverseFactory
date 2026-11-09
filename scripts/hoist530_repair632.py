import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');E=R/'results/hoist530/c632';E.mkdir(exist_ok=True)
with scope():
 s=C.state(T);assert s['cycle']==631;b=p.read_json(R,'results/hoist530/c631/brief.json');steps=p.read_json(R,'results/hoist530/c631/steps.json');sources=copy.deepcopy(s['direction']['context_sources']);bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));auth=bind('results/hoist530/DIRECTOR530.md')
 def save(n,v):
  q=E/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 b.update(scope='632actual donor/prop owner correction to631direct joint path; same three poses, no raw clasp/horse/head/drop changes.',strategy=b['strategy']+' Correct actual ownership: donor/pole/collar rigid orientation comes from actual endpoint pole-owner frames, not wrist-bone orientation. Rotate canonical301assembly about its wrist anchor and translate to the same solved wrist. Native wrist representation and actual rebuilt skin interface remain separate.',early_proof='High330side/palm-quarter/dorsal first: actual long shaft upright and true fist/wrist/arm/cuff natural; source-representation numbers cannot overrule image. Then314middle rises without dip,348recovers, same-side rear/intended context and140frame frozen/raw/rigid hand/closure guards. No sparse motion or stale flag promotion.')
 u=b['work_unit'];u['scope_decision'].update(rationale=b['strategy'],worst_proof='Actual330shaft/frame failure first, then314rise and348recovery.',integration_proof=b['early_proof']);u['causal_experiment'].update(hypothesis=b['strategy'],discriminator=b['early_proof'],unknown='Does preserving actual donor/prop orientation ownership close the631diagonal-shaft failure without changing the corrected upward joint path or accepted components?',failure_prediction='Diagonal/face-crossing pole, wrist collapse, wrong clasp, skin seam or frozen-domain change fails before motion.',failure_response='Applied causal/scope reassessment; no generic grip fitting or numerical art PASS.')
 b['expert_plan']['realizations']['hoist530'].update(method=b['strategy'],early_proof=b['early_proof']);b['learning_transfer517']['derivations'][-1]['mechanism']=b['strategy'];d=b['production_contract397'];d['scope'].update(discriminator=b['early_proof'],question=u['causal_experiment']['unknown'],changes=[dict(domain='Actual donor/prop orientation ownership',control='Same631joint target/path and exact301clasp; actual source pole orientation instead of wrist-bone proxy.')],evidence=dict(authority=auth,actual_failure=bind('results/hoist530/OBSERVATIONS631.md'),method=bind('results/hoist530/OWNERSHIP_CORRECTION632.md')))
 for k,v in list(b['source_bindings'].items()):
  now=bind(v['path'])
  if now!=v:assert v['path']=='src/movie_factory/adapters/blender/nihang_hoist530.py',('DRIFT',v['path'])
  b['source_bindings'][k]=now
 for x in [bind('results/hoist530/OBSERVATIONS631.md'),bind('results/hoist530/OWNERSHIP_CORRECTION632.md')]:b['source_bindings'][x['path']]=x
 kt=p.read_json(R,b['knowledge_task']);kt['id']='hoist530-c632-actual-owner';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kb=save('knowledge-task.json',kt);pkt=p.task_packet(R,kt);assert pkt['dispatch_ready'],pkt['blockers'];save('knowledge-packet.json',pkt);b.update(knowledge_task=kb['path'],knowledge_digest=pkt['packet_digest']);b['source_bindings'][kb['path']]=kb;next(x for x in sources if x['id']=='controls')['binding']=kb
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap['sources_digest']=p.digest(sources);cb=save('CONTEXT.json',cap)
 pp.source_context(R,dict(context_sources=sources,context_expansion528=cb));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.revise(T,b,auth,b['scope'],'hoist530-revise632',grounding=dict(context_sources=sources,context_expansion528=cb,reason=b['scope'],evidence=d['scope']['evidence']));print('Prepared632actual owner correction, same joint path/grant.')
