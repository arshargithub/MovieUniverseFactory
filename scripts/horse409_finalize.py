"""Reviewed one-time unused-extension source reconciliation; no native run."""
from pathlib import Path
import copy,json
from movie_factory import production_workflow as wf,production_knowledge as pk,production_allowance as pa,production_governance as gov,expert_planning as ep
r=Path(__file__).resolve().parents[1];o=r/'results/horse409';c=wf.Controller(r,'.runtime/factory-entry.sqlite3');task='sikh335-supporting-appearance';s=c.state(task);b=pk.read_json(r,'results/horse409/brief.json');bind=lambda p:dict(path=p,sha256=pk.file_hash(r/p))
def write(n,x):
 p=o/n;p.write_text(json.dumps(x,indent=2)+'\n');return bind(str(p.relative_to(r)))
for p in list(b['source_bindings']):
 if p.startswith('src/movie_factory/'):b['source_bindings'][p]=bind(p)
for p in ['src/movie_factory/production_allowance.py','scripts/horse409_finalize.py']:
 b['source_bindings'][p]=bind(p)
src=copy.deepcopy(s['direction']['context_sources']);kt=pk.read_json(r,b['knowledge_task']);kt['inputs']={p:x['sha256'] for p,x in b['source_bindings'].items() if p!=b['knowledge_task']};kb=write('knowledge-task.json',kt);kp=pk.task_packet(r,kt);assert kp['dispatch_ready'],kp['blockers'];write('knowledge-packet.json',kp);b.update(knowledge_digest=kp['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=kb
for x in src:b['source_bindings'][x['binding']['path']]=x['binding']
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b);write('brief.json',b);wf.validate_brief(r,b,'production','local_native')
pa.reconcile_unused_extension(c,task,bind('results/horse409/ALLOWANCE.json'),dict(context_sources=src,knowledge_task=kb['path'],knowledge_digest=kp['packet_digest'],evidence=dict(approval=bind('results/horse409/APPROVAL.md'),code=bind('src/movie_factory/production_governance.py'),tests=bind('tests/test_governance397.py'))),'Correct tested off-by-one at pristine authorized270: count this unreserved slot once. No limit/cycle/retirement change. Source/engine refresh before first planning packet.','horse409-unreserved-slot-reconcile')
c.governance(task,'task_allocation',dict(task=task,allocation=7,authority=bind('results/horse409/task-allocation.json')),'horse409-task-allocation')
steps=pk.read_json(r,'results/horse409/steps.json');assignment=dict(node='nihang-form',limit=1,operations=['native_transport','review'],recipes=[pk.digest(pk.read_json(r,x['native_recipe']['path'])) for x in steps],acknowledges_retirement=True,new_variants=False,renew_automatically=False)
a=write('exception.json',dict(decision='approve_governance_exception',task=task,assignment=assignment,human_source=bind('results/horse409/APPROVAL.md'),scope='Only fixed2sourceexports and4shape/posecases at270; all retired construction paths remain stopped.'))
c.governance(task,'exception',dict(assignment=assignment,authority=a),'horse409-diagnostic-exception')
c.route_request('horse409-native',dict(text='Run exact approved409diagnostic270on original horse; no repair.',operations=['native_inspect','edit','code','test','document'],authority=bind('results/horse409/APPROVAL.md'),rationale='Temporaryevaluation changes restored by closedhandler; two fixedsourceexports/fourcases only. Same task270/270, retiredfamily exception exactrecipes; no new task or spend.',continuation=True),continuation=task)
with c.connect() as con:v=gov.snapshot(con);p=gov.task_progress(v,task);old=v['reviews'].get(task,{})
effects={f:n+old.get('effect_counts',{}).get(f,0) for f,n in p['ineffective_interventions'].items()}
c.governance(task,'scope_review',dict(task=task,decision='keep',diagnostic=b['production_contract397']['scope'],effect_counts=effects,next_operation='old_export',next_operation_binding=b['production_contract397']['operations'][0]),'horse409-diagnostic-scope')
print(c.state(task)['cycle'],c.state(task)['max_corrections'],c.governance_status(task)['remaining'])
