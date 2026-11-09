import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');E=R/'results/hoist530/c633';E.mkdir(exist_ok=True)
with scope():
 s=C.state(T);assert s['cycle']==632;b=p.read_json(R,'results/hoist530/c632/brief.json');steps=p.read_json(R,'results/hoist530/c632/steps.json');sources=copy.deepcopy(s['direction']['context_sources']);bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));auth=bind('results/hoist530/DIRECTOR530.md')
 def save(n,v):
  q=E/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 b.update(scope='633accepted-source posed wrist corrective on the current hoist joint/prop path; no new fist sculpt or raw geometry/material change.',strategy=b['strategy']+' Restore actual accepted301/276/286posed hand/bridge carpal correctives in normalized prop/wrist-anchor coordinates. Interpolate those source surfaces on the same direct path, retaining source clasp and actual prop orientation. Fist form is preserved; wrist support is allowed to articulate. No raw sculpt.',early_proof='Actual330dorsal cuff first: reject carpal flap, fold or detached cuff despite numeric enclosure. Then palm/side,314middle and348recovery with source-based hand/wrist corrective and revealing same-side/film controls.140frame frozen-domain and expected posed source/raw/rigid-transform/closure guards; no motion qualification from sparse poses.')
 u=b['work_unit'];u['allowed_domains']=['Same three Larm/hand/pole/bridge/carrier poses, including interpolation of accepted301/276/286posed wrist support; preserve source closing fist, no new finger construction or raw geometry/material/UV edit.'];u['scope_decision'].update(rationale=b['strategy'],worst_proof='330dorsal wrist/cuff is the actual failing interface; then full arm and other poses.',integration_proof=b['early_proof']);u['causal_experiment'].update(hypothesis=b['strategy'],discriminator=b['early_proof'],unknown='Does restoring the accepted source posed wrist support remove the rigid301carpal flap while preserving the corrected hand path, enclosing grip and upright pole?',failure_prediction='Carpal flap/gap, wrong fist, wrist kink, pole/frame or protected-domain regression fails before motion.',failure_response='Applied causal review of actual wrist/skin ownership; no generic finger fitting or quality waiver.')
 b['expert_plan']['realizations']['hoist530'].update(method=b['strategy'],early_proof=b['early_proof']);b['learning_transfer517']['derivations'][-1]['mechanism']=b['strategy'];d=b['production_contract397'];d['scope'].update(first_operation='pose',discriminator=b['early_proof'],question=u['causal_experiment']['unknown'],changes=[dict(domain='Accepted posed wrist support',control='Only original301/276/286posed hand/bridge corrective surfaces; source clasp is preserved and actor/prop path unchanged.')],evidence=dict(authority=auth,actual_failure=bind('results/hoist530/OBSERVATIONS632.md'),method=bind('results/hoist530/WRIST_CORRECTION633.md'),localized_source=bind('results/hoist530/WRIST_CORRECTIVE_LOCALIZATION.png')))
 # Exact source is already inspected; first binding operation uses its explicit
 # same-package diagnostic target-form input, not another redundant source save.
 steps=[x for x in steps if x['id']!='sourceRead'];pose=next(x for x in steps if x['id']=='pose');pose['depends_on']=[];pose['acceptance']=b['early_proof'];recipe=p.read_json(R,pose['native_recipe']['path']);recipe['edits'][0]['phase']='corrective_pose_hoist530';pose['native_recipe']=save('pose-recipe.json',recipe)
 d['operations']=[dict(id=x['id'],recipe=x['native_recipe'],requires=['target_form'] if x['id']=='pose' else ['transport'],produces=['transport'],prerequisite_steps=x['depends_on'],**{'class':'binding' if x['id']=='pose' else 'control'}) for x in steps];u['operations']=['nihang_patch','nihang_frames']
 changed={'src/movie_factory/adapters/blender/nihang_hoist530.py','src/movie_factory/adapters/blender/nihang_connection519.py'}
 for k,v in list(b['source_bindings'].items()):
  now=bind(v['path'])
  if now!=v:assert v['path'] in changed,('DRIFT',v['path'])
  b['source_bindings'][k]=now
 for x in [pose['native_recipe'],bind('results/hoist530/OBSERVATIONS632.md'),bind('results/hoist530/WRIST_CORRECTION633.md'),bind('results/hoist530/WRIST_CORRECTIVE_LOCALIZATION.png')]:b['source_bindings'][x['path']]=x
 kt=p.read_json(R,b['knowledge_task']);kt['id']='hoist530-c633-source-wrist-corrective';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kb=save('knowledge-task.json',kt);pkt=p.task_packet(R,kt);assert pkt['dispatch_ready'],pkt['blockers'];save('knowledge-packet.json',pkt);b.update(knowledge_task=kb['path'],knowledge_digest=pkt['packet_digest']);b['source_bindings'][kb['path']]=kb;next(x for x in sources if x['id']=='controls')['binding']=kb
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap['sources_digest']=p.digest(sources);cb=save('CONTEXT.json',cap)
 pp.source_context(R,dict(context_sources=sources,context_expansion528=cb));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.revise(T,b,auth,b['scope'],'hoist530-revise633',grounding=dict(context_sources=sources,context_expansion528=cb,reason=b['scope'],evidence=d['scope']['evidence']));print('Prepared633source wrist corrective; direct admitted authoring, no redundant source save.')
