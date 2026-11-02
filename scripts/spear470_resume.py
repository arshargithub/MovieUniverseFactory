"""Apply Director470five-cycle grant and exact prepared-path exception once."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_allowance as pa,production_governance as gov,expert_planning as ep
R=Path.cwd();D=R/'results/spear470-continuation';O=R/'results/spear469-opening-fix';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==412 and s['stage']=='BRIEFING' and not s['planning_artifacts']
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
auth=bind(D/'DIRECTOR.md');approval=dict(decision='approve_additional_corrections',task=T,additional_corrections=5,prior_cycle=412,prior_max_corrections=415,director_reply='approving 5 more cycles. the no-progress stop seems to be working as expected. but we only noticed the spear arm stuff, so in my mind there\'s progress, we just have more work to do than we thought',question='Pending exact closer-carry trial exception after469internal rejection and historical stop; Director authorizes five additional cycles for identified spear work.',human_source=auth)
ap=D/'ALLOWANCE.json';write(ap,approval);ab=bind(ap)
C.route_request('spear470-allowance-route',dict(text='Apply Director470five additional spear-correction cycles on original task.',operations=['code','document'],amendment_task=T,authority=ab,rationale='Administrative exact additional grant, no native execution authority inferred.'))
pa.extend(C,T,'spear470-allowance-route',ab,'spear470-extend-five')
for node in ['release01','trailer01','nihang-form','leader-finish429']:
 with C.connect() as con:z=gov.snapshot(con)
 old=z['nodes'][node]['limit'];p=D/('allocation-'+node+'.json');write(p,dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+5,human_source=auth));C.governance(T,'allocation',dict(node=node,limit=old+5,authority=bind(p)),'spear470-limit-'+node)
with C.connect() as con:z=gov.snapshot(con);old=z['tasks'][T]['remaining_allocation']
p=D/'task-allocation.json';write(p,dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+5,human_source=auth));C.governance(T,'task_allocation',dict(task=T,allocation=old+5,authority=bind(p)),'spear470-task-allocation')
b=copy.deepcopy(pk.read_json(R,str((O/'c412-brief.json').relative_to(R))));src=copy.deepcopy(C.state(T)['direction']['context_sources'])
src.append(dict(id='director470',binding=auth,lines=[1,7],category='direction',status='adopted',required=True,statement='Five additional spear-correction cycles and scoped restart of the prepared closer-carry path; discovery of spear work does not erase rein progress. No blanket reset or full AV acceptance.',scope='Same opening spear unit/history, no new spend/model/remote operation.'))
b['source_bindings'][auth['path']]=auth;b['source_bindings'][ab['path']]=ab
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='spear470-c412',pending_review=None,execution_authority=dict(source=auth['path'],scope='Director470five additional cycles and exact spear-opening exception. Rein/horse source preserved; no other authority.'))
for p in [auth['path'],ab['path']]:kt['inputs'][p]=pk.file_hash(R/p)
kp=D/'c412-knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write(D/'c412-knowledge-packet.json',packet)
b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
b['work_unit']['cycle_window']=[412,416]
b=ep.seal_planner_response(b);write(D/'c412-brief.json',b);write(D/'c412-steps.json',pk.read_json(R,str((O/'c412-steps.json').relative_to(R))))
# No target/quality/source algorithm change; refresh only untouched412bindings.
C.refresh_unstarted_bindings438(T,b,src,C.state(T)['revision_authority'],dict(director470=auth,allowance=ab,method=bind(O/'STRATEGY_B.md')),'spear470-refresh-unreserved412')
assignment=copy.deepcopy(pk.read_json(R,str((O/'EXCEPTION_PROPOSAL412.json').relative_to(R)))['assignment']);assignment.update(limit=5,scope='Director470up to five charged cycles for the fixed prepared closer-carry recipe path/necessary integration proof on the existing task. Original409source and accepted rein/horse/303+inputs preserved. No unrelated method restart or new spend.',expiry='Five charges maximum from this approval, or completed scoped proof. No automatic renewal/new recipe variants; stop for a different method decision if fixed path fails.',reason='470explicitly resumes identified additional spear work after the no-progress explanation. Historical stop, prior failures and pending AV remain preserved.')
ep_=D/'EXCEPTION_APPROVAL.json';write(ep_,dict(decision='approve_governance_exception',task=T,human_source=auth,director_reply=approval['director_reply'],assignment=assignment));C.governance(T,'exception',dict(authority=bind(ep_),assignment=assignment),'spear470-exception-five')
write(D/'RESUME_RECEIPT.json',dict(cycle=C.state(T)['cycle'],max_corrections=C.state(T)['max_corrections'],governance=C.governance_status(T),no_native_started=True,history_retained=True,exception=bind(ep_)))
print('470grant applied once;412unchanged/unreserved. Remaining',C.governance_status(T)['remaining'],'; historical stop retained, exact exception active.')
