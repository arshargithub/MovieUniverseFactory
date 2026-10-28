"""Second of existing three technical recoveries, before any270worker."""
from pathlib import Path
import copy,json
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,retrospective as rt
r=Path(__file__).resolve().parents[1];o=r/'results/horse409';c=wf.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);b=pk.read_json(r,'results/horse409/brief.json');bind=lambda p:dict(path=p,sha256=pk.file_hash(r/p))
ev=dict(failure=bind('results/horse409/ADMISSION_FAILURE.json'),priorpolicy=bind('results/horse409/contracts-before-registration.py'),classification=bind('src/movie_factory/production_contracts.py'),tests=bind('tests/test_causal409.py'),worker_guard=bind('.runtime/factory-native/horse409-old_export/worker-status.json'))
for p in list(b['source_bindings']):
 if p.startswith('src/movie_factory/'):b['source_bindings'][p]=bind(p)
b['source_bindings']['scripts/horse409_recover_owner.py']=bind('scripts/horse409_recover_owner.py')
for x in ev.values():b['source_bindings'][x['path']]=x
src=copy.deepcopy(s['direction']['context_sources']);kt=pk.read_json(r,b['knowledge_task']);kt['inputs']={p:x['sha256'] for p,x in b['source_bindings'].items() if p!=b['knowledge_task']};(o/'knowledge-task.json').write_text(json.dumps(kt,indent=2)+'\n');kp=pk.task_packet(r,kt);assert kp['dispatch_ready'],kp['blockers'];(o/'knowledge-packet.json').write_text(json.dumps(kp,indent=2)+'\n');b['knowledge_digest']=kp['packet_digest'];kb=bind(b['knowledge_task']);next(x for x in src if x['id']=='controls')['binding']=kb
for x in src:b['source_bindings'][x['binding']['path']]=x['binding']
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b);(o/'brief.json').write_text(json.dumps(b,indent=2)+'\n');wf.validate_brief(r,b,'production','local_native')
direction=copy.deepcopy(s['direction']);direction.update(context_sources=src,knowledge_task=kb['path'],knowledge_digest=kp['packet_digest'])
c.reconcile_recovery_planner(t,'horse409-native','Reviewed exact owner-preflight/technical-failure continuation registration. No artistic retry, same270counter and fixedpair, preserve failedrun.', 'horse409-owner-planner-reconcile',direction=direction)
print(c.state(t)['stage'])
