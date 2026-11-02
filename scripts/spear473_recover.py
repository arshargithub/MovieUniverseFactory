"""Exact Director473startup recovery, no artistic cycle/recipe change."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep
R=Path.cwd();O=R/'results/spear471-side-drop';D=O/'recovery1';D.mkdir(exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==413 and s['technical_recoveries']==4
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
auth=bind(O/'STARTUP_APPROVAL473.md');steps=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['steps']);b=copy.deepcopy(s['brief']);direction=copy.deepcopy(s['direction']);src=direction['context_sources']
a=dict(version=2,decision='approve_startup_recoveries',task=T,cycle=413,original_max_corrections=s['max_corrections'],starting_count=4,additional_recoveries=3,maximum_count=7,failed_run='spear471-c413-inspect471',recipe_sha256s=[q['native_recipe']['sha256'] for q in steps],human_source=auth,failure=bind(O/'STARTUP_FAILURE.json'),expires='Three exact413recipe startups maximum; no postPythonretry, artistic reset or later cycle carryover.');write(D/'startup-allowance.json',a);allow=bind(D/'startup-allowance.json')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='spear473-recovery1',execution_authority=dict(source=auth['path'],scope=a['expires']))
changed=['src/movie_factory/native_startup_recovery.py','tests/test_startup_allowance454.py',str((O/'STARTUP_APPROVAL473.md').relative_to(R)),str((O/'STARTUP_FAILURE.json').relative_to(R)),'.runtime/context-hygiene/runs/spear473-startup-tests/stdout.log',allow['path']]
for p in changed:kt['inputs'][p]=pk.file_hash(R/p);b['source_bindings'][p]=bind(p)
kp=D/'c413-knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write(D/'c413-knowledge-packet.json',packet)
b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
src.append(dict(id='startup473',binding=auth,lines=[2,3],category='direction',status='adopted',required=True,statement='Three exact413startup recoveries from retained4to7; same recipe set, no artistic cycle/spend or postPythonretry.',scope='Verified Metal failure only, new explicit473authority; historical454grant remains expired.'))
direction.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b=ep.seal_planner_response(b);write(D/'c413-brief.json',b);write(D/'c413-steps.json',steps)
C.recover_native_control(T,'spear473-startup',direction,'Verified prePythonMetal/WM_init failure; exact413unchanged recipes/handler/creative target, explicit473three-startup grant from4to7. Retry permitted launch environment; no artistic refund/limit or method change.','spear473-recover1',startup_allowance=allow)
print('Recovered413toGROUNDING; technical count',C.state(T)['technical_recoveries'])
