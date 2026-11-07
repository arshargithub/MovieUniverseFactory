"""Unreserved same-target diagnostic plan; no artistic promotion or new cycle."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,expert_planning as ep,planning_pipeline as pp,director_acceptance519 as accepted
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();T='sikh335-supporting-appearance';D=R/'results/grip521-connection-interface/c567';D.mkdir(exist_ok=True);C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
 def save(n,x):
  q=D/n;q.write_text(json.dumps(x,indent=2)+'\n');return bind(str(q.relative_to(R)))
 s=C.state(T);assert s['cycle']==567 and s['planning_step']=='GROUNDING' and not s.get('planning_artifacts')
 b=copy.deepcopy(p.read_json(R,'results/grip521-connection-interface/bootstrap-brief.json'));src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/grip521-connection-interface/DIRECTOR521.md');source=bind('.runtime/factory-native/grip508-c556-gripTarget/scene.blend')
 method='Reproduce the exact566carry without changing accepted local shape; export frame300boundary vertex/edge coordinates and donor/group ownership. Save a FAILED diagnostic derivative with no verified-motion marker. Only matched276/299/300diagnostic views may consume it. Inspect actual images before choosing any repair.'
 early='Reproduce48local open edges only at300, exact hand/bridge coordinates and other bones unchanged. Inspect actual boundary locations/nearest owners plus300palm/reverse first, then299/276controls and back/axial. Distinguish a genuine wrist gap from unrelated geometry crossing the spatial test; never lower the guard or claim art from transport.'
 strategy='results/grip521-connection-interface/c567/STRATEGY.md';(R/strategy).write_text('#567 boundary diagnosis\n\n'+method+'\n\n'+early+'\n')
 changes=[]
 for key,old in list(b['source_bindings'].items()):
  new=bind(old['path'])
  if old!=new:changes.append(dict(before=old,after=new,reason='521reviewed diagnostic-only closed handler/view extension and current source reconciliation. No verified marker on failed geometry.'))
  b['source_bindings'][key]=new
 for row in src:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 b.update(strategy=method,early_proof=early,scope='First failing300wrist-boundary diagnosis, same accepted-form moving connection goal; no repair or gesture qualification yet.')
 u=b['work_unit'];u.update(cycle_window=[567,576],phase='boundary521_diagnosis')
 # Keep allowed/frozen domains and typed criteria byte-equivalent to last executing target.
 u['scope_decision'].update(rationale=method,worst_proof=early,integration_proof='A diagnostic alone cannot finish the goal. After actual cause discrimination, repair only the failing connection and verify all276..300frames with intended/reverse continuous evidence.')
 u['causal_experiment'].update(unknown='Are the48boundary edges at300a true wrist opening or unrelated source geometry inside the seven-centimetre probe?',hypothesis='Actual edge coordinates and donor/vertex-group ownership, paired with revealing images, will distinguish the two causes before edits.',discriminator=early,success_prediction='Reproduce actual failure and preserve accepted source; cause supported by visible/control/ownership evidence.',failure_prediction='Cannot reproduce/locate edges or protected source changes: reject diagnostic, no repair/threshold relaxation.',failure_response='Fix evidence ownership first; no broad finger fitting.')
 for row in b['expert_plan']['realizations'].values():row.update(method=method,early_proof=early,failure_condition='Unproven boundary cause, modified hand shape/non-left bones, failed diagnostic represented as verified motion, or unknown/hidden images treated as naturalness PASS.')
 recipes=[('diagnoseConnection','nihang_patch',None,[276]),('palmFail','nihang_frames','connection521_palmar',[300]),('reverseFail','nihang_frames','connection521_chain_reverse',[300]),('palmControls','nihang_frames','connection521_palmar',[276,299]),('backControls','nihang_frames','connection521_dorsal',[276,299,300]),('axialFail','nihang_frames','connection521_axial',[300])]
 steps=[];ops=[]
 for name,op,view,frames in recipes:
  recipe=dict(operation=op,frame=frames[0],width=640,height=640,samples=4)
  if op=='nihang_patch':recipe['edits']=[dict(kind='mounted_connection519',target='mounted leader',phase='diagnose521')]
  else:recipe.update(view=view,frames=frames)
  binding=save(name+'-recipe.json',recipe);dep=[] if name=='diagnoseConnection' else ['diagnoseConnection']
  step=dict(id=name,kind='proof',depends_on=dep,requirements=[r['id'] for r in b['requirements']],native_recipe=binding,acceptance=early)
  if not dep:step['native_parent']=source
  steps.append(step);ops.append(dict(id=name,recipe=binding,requires=['target_form'] if not dep else ['transport'],produces=['transport'],prerequisite_steps=dep,**{'class':'binding' if not dep else 'control'}));b['source_bindings'][binding['path']]=binding
 contract=b['production_contract397'];contract['operations']=ops;contract['input_proofs']=[dict(id=accepted.ID,kind='target_form',conditions=accepted.CONDITIONS,artifact=source,director_acceptance519=bind(accepted.RECORD),consumer_steps=['diagnoseConnection'])]
 contract['scope'].update(question=u['causal_experiment']['unknown'],first_operation='diagnoseConnection',discriminator=early,success_next='Determine actual causal interface, then a separate same-task correction child; no full motion promotion.',failure_next='Reject unclear evidence and repair diagnosis rather than digits.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='revealing') for x in steps if x['id']!='diagnoseConnection'}}
 extras=[strategy,'results/grip521-connection-interface/DIRECTOR521.md','results/grip521-connection-interface/HANDLER_REVIEW.md','results/grip521-connection-interface/handler-tests.log','src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/adapters/blender/nihang_control.py','tests/test_connection519.py','.runtime/factory-native/grip520-c566-carryConnection/connection519-carry.json']
 for path in extras:b['source_bindings'][path]=bind(path)
 rec=save('SOURCE_RECONCILIATION.json',dict(changes=changes,scope='Closed failed-diagnostic export/views only; unchanged static509target and actual566failure remain binding. Preserve every required source role/status and counters.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='grip521-c567';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp=str(D.relative_to(R)/'knowledge-task.json');save('knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.refresh_unstarted_bindings438(T,b,src,auth,dict(authority=auth,reconciliation=rec,handler=bind('results/grip521-connection-interface/HANDLER_REVIEW.md')),'grip521-unstarted567')
 with C.connect() as con:z=g.snapshot(con);pr=g.task_progress(z,T);old=z['reviews'].get(T,{})
 C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=contract['scope'],effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='diagnoseConnection',next_operation_binding=ops[0]),'grip521-scope567')
 a=p.read_json(R,'results/grip520-continuation/c566/EXCEPTION566.json');a['human_source']=auth;a['assignment'].update(limit=1,expiry='End567exact failed-boundary diagnosis and matched diagnostic views only.',recipes=[p.digest(p.read_json(R,x['native_recipe']['path'])) for x in steps],scope='521first failing frame300connection interface only; preserve exact509hand, no broad fit.',reason='Director521explicit bounded10cycle scope; this first child diagnoses actual566failure without relaxing guard.',evidence=dict(authority=auth,failure=bind('.runtime/factory-native/grip520-c566-carryConnection/connection519-carry.json'),handler=bind('results/grip521-connection-interface/HANDLER_REVIEW.md')))
 ex=save('EXCEPTION567.json',a);C.governance(T,'exception',dict(authority=ex,assignment=a['assignment']),'grip521-exact567')
 print('567diagnostic prepared and unreserved bindings refreshed. Same target; no extra cycle or native execution.')
