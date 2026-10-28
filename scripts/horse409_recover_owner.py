"""Second of existing three technical recoveries, before any270worker."""
from pathlib import Path
import copy,json
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,retrospective as rt
r=Path(__file__).resolve().parents[1];o=r/'results/horse409';c=wf.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);b=pk.read_json(r,'results/horse409/brief.json');bind=lambda p:dict(path=p,sha256=pk.file_hash(r/p))
ev=dict(failure=bind('results/horse409/ADMISSION_FAILURE.json'),priorpolicy=bind('results/horse409/contracts-before-registration.py'),classification=bind('src/movie_factory/production_contracts.py'),tests=bind('tests/test_causal409.py'),worker_guard=bind('.runtime/factory-native/horse409-old_export/worker-status.json'))
with c.connect() as con:rs=rt.snapshot(con,t)
pending={k:v for k,v in rs['interventions'].items() if v['effect_required'] and 'result' not in v}
if pending:
 c.retrospective(t,'outcome',dict(role='technical',attempt='270-owner-preflight-failure',observations=[dict(requirement=v['key'],status='NOT_TESTED',observation='Worker stopped in owner preflight before the diagnostic handler or any mesh mutation. No artistic or causal result exists.') for v in pending.values()],evidence=ev),'horse409-owner-final-outcome')
 for ident,v in pending.items():c.retrospective(t,'evaluate',dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event='horse409-owner-final-outcome',result='inconclusive',observation='Ownerpreflight failure, no actual data/candidate. Technicalreadmission retains samecycle/recipes.',evidence=ev)),'horse409-owner-final-effect-'+v['key'])
for p in list(b['source_bindings']):
 if p.startswith('src/movie_factory/'):b['source_bindings'][p]=bind(p)
b['source_bindings']['scripts/horse409_recover_owner.py']=bind('scripts/horse409_recover_owner.py')
for x in ev.values():b['source_bindings'][x['path']]=x
src=copy.deepcopy(s['direction']['context_sources']);kt=pk.read_json(r,b['knowledge_task']);kt['inputs']={p:x['sha256'] for p,x in b['source_bindings'].items() if p!=b['knowledge_task']};(o/'knowledge-task.json').write_text(json.dumps(kt,indent=2)+'\n');kp=pk.task_packet(r,kt);assert kp['dispatch_ready'],kp['blockers'];(o/'knowledge-packet.json').write_text(json.dumps(kp,indent=2)+'\n');b['knowledge_digest']=kp['packet_digest'];kb=bind(b['knowledge_task']);next(x for x in src if x['id']=='controls')['binding']=kb
for x in src:b['source_bindings'][x['binding']['path']]=x['binding']
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b);(o/'brief.json').write_text(json.dumps(b,indent=2)+'\n');wf.validate_brief(r,b,'production','local_native')
direction=copy.deepcopy(s['direction']);direction.update(context_sources=src,knowledge_task=kb['path'],knowledge_digest=kp['packet_digest'])
c.recover_native_control(t,'horse409-native',direction,'Reviewed/tested diagnostic exporter transport registration repair; no native launch or artwork occurred. Same exact two recipes and one270slot.','horse409-recover-owner',registration_evidence=ev)
with c.connect() as con:v=gov.snapshot(con);p=gov.task_progress(v,t);old=v['reviews'].get(t,{})
effects={f:n+old.get('effect_counts',{}).get(f,0) for f,n in p['ineffective_interventions'].items()}
c.governance(t,'scope_review',dict(task=t,decision='keep',diagnostic=b['production_contract397']['scope'],effect_counts=effects,next_operation='old_export',next_operation_binding=b['production_contract397']['operations'][0]),'horse409-owner-scope')
print('Recovered same270, technicalcount',c.state(t)['technical_recoveries'])
