"""Explicit closure-state reconciliation and exact original-task grant, no native work."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep,production_allowance as a,production_governance as g
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip521-connection-interface';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
 def save(n,x):
  f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 auth=bind(str(D.relative_to(R)/'DIRECTOR521.md'));s=C.state(T);assert s['cycle']==566 and s['max_corrections']==566
 b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);changes=[]
 for key,old in list(b['source_bindings'].items()):
  new=bind(old['path'])
  if old!=new:changes.append(dict(before=old,after=new,reason='Actual520closure/521authority status reviewed; failed300guard and protected accepted form remain unchanged.'))
  b['source_bindings'][key]=new
 for row in src:row['binding']=bind(row['binding']['path'])
 rec=save('SOURCE_RECONCILIATION.json',dict(changes=changes,scope='Only current source bytes/knowledge input pins; no target, threshold, operation, accepted-art or history change.',evidence=dict(authority=auth,failure=bind('.runtime/factory-native/grip520-c566-carryConnection/connection519-carry.json'),closure=bind('results/grip520-continuation/CLOSURE.md'))))
 for item in [auth,rec]:b['source_bindings'][item['path']]=item
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='grip521-source-reconciliation';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')}
 kp=str(D.relative_to(R)/'bootstrap-knowledge-task.json');save('bootstrap-knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('bootstrap-knowledge-packet.json',packet)
 b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('bootstrap-brief.json',b)
 C.revise(T,b,auth,'Preserve actual566failed native guard; reconcile520closure/521grant status before exact allowance. No construction or correction reserved by this exhausted-state rebase.','grip521-close-rebase566',grounding=dict(context_sources=src,reason='Reviewed status/knowledge closure drift, not a fresh artistic approval.',evidence=dict(reconciliation=rec,authority=auth)))
 s=C.state(T);assert s['stage']=='REPLAN_REQUIRED' and s['cycle']==566
 approval=save('ALLOWANCE.json',dict(decision='approve_additional_corrections',task=T,additional_corrections=10,prior_cycle=566,prior_max_corrections=566,director_reply='approved for 10 cycles',question='Continue the bounded frame300wrist-connection diagnosis/repair and full276..300regression; preserve accepted hand. Ten additional567..576, no calls/spending/model change.',human_source=auth,logical_window=[567,576]))
 C.route_request('grip521-allowance-entry',dict(text='Apply exact521ten additional cycles to the original moving connection task.',operations=['code','document'],amendment_task=T,authority=approval,rationale='Finite administrative extension after explicit Director approval. No new task or history reset.'))
 a.extend(C,T,'grip521-allowance-entry',approval,'grip521-extend-ten')
 for node in ['release01','trailer01','nihang-form','leader-finish429']:
  with C.connect() as con:z=g.snapshot(con)
  old=z['nodes'][node]['limit'];new=old+10
  ap=save('allocation-'+node+'.json',dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=new,human_source=auth,reason='521tenadditional, original lineage and effort preserved.'))
  C.governance(T,'allocation',dict(node=node,limit=new,authority=ap),'grip521-cap-'+node)
 with C.connect() as con:z=g.snapshot(con)
 old=z['tasks'][T]['remaining_allocation'];ap=save('task-allocation.json',dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+10,human_source=auth,reason='289spent+10new521slots; pristine first extension slot counted once, no refund/reset.'))
 C.governance(T,'task_allocation',dict(task=T,allocation=old+10,authority=ap),'grip521-allocation-ten')
 C.route_request('grip521-entry',p.read_json(R,str(D.relative_to(R)/'request.json')),T)
 save('ENTRY_STATE.json',dict(cycle=C.state(T)['cycle'],max_corrections=C.state(T)['max_corrections'],remaining=C.governance_status(T)['remaining'],native_run=False))
 print('521ten slots567..576 applied; fresh original-task production continuation registered. No native execution.')
