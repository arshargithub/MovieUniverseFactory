"""Replan one existing-task cycle with retained failures and explicit causal input."""
import copy,json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
R=Path.cwd();D=Path('results/nihang439-grasp');O=Path('results/nihang429-leader');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);old=s['cycle'];n=old+1;spec=json.loads((D/f'next{n}.json').read_text());bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=copy.deepcopy(s['brief']);steps=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['steps']);src=copy.deepcopy(s['direction']['context_sources'])
assert n<=s['max_corrections']
newsteps=[];ops=[]
for step in steps:
 recipe=pk.read_json(R,step['native_recipe']['path']);name=step['id']
 if recipe['operation']=='nihang_render':recipe.update(operation='nihang_frames',frames=[333])
 if name=='target439':
  recipe['edits'][0].update(spec.get('parameters',{}))
 p=D/f'c{n}-{name}-recipe.json';p.write_text(json.dumps(recipe,indent=2)+'\n');step['native_recipe']=bind(p);
 if name=='chain439':step['depends_on']=['target439','contact439','palm439','dorsal439','edge439']
 b['source_bindings'][str(p)]=bind(p);newsteps.append(step)
 op=copy.deepcopy(next(x for x in b['production_contract397']['operations'] if x['id']==name));op['recipe']=bind(p);op['prerequisite_steps']=step['depends_on'];ops.append(op)
b['production_contract397']['operations']=ops;b['work_unit']['operations']=['nihang_patch','nihang_frames']
b['work_unit']['id']=f'grasp439-c{n}';b['work_unit']['causal_experiment'].update(unknown=spec['question'],hypothesis=spec['hypothesis'],discriminator=spec['test'],failure_response=spec['failure_response'],evidence=[bind(D/f'c{old}-judgment.json'),bind(D/'STRATEGY.md')])
b['work_unit']['scope_challenge'].update(observation=spec['scope_rationale'],counterexample=spec['counterexample'],evidence=[bind(D/f'c{old}-judgment.json')]);b['production_contract397']['scope'].update(question=spec['question'],discriminator=spec['test'],failure_next=spec['failure_response']);b['source_bindings'][str(D/f'c{old}-judgment.json')]=bind(D/f'c{old}-judgment.json');b['source_bindings'][str(D/f'next{n}.json')]=bind(D/f'next{n}.json')
kt=pk.read_json(R,b['knowledge_task']);kt['id']=f'grasp439-c{n}';kt['inputs'][str(D/f'c{old}-judgment.json')]=pk.file_hash(D/f'c{old}-judgment.json');p=D/f'c{n}-knowledge-task.json';p.write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];b['knowledge_task']=str(p);b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p)
b['production_contract397']['failure_policy438']['scope_digest']=fr.scope_digest(b)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/f'c{n}-brief.json').write_text(json.dumps(b,indent=2));(O/f'c{n}-steps.json').write_text(json.dumps(newsteps,indent=2))
C.revise(T,b,bind(D/'DIRECTOR.md'),spec['reason'],f'grasp439-c{n}-revision',grounding=dict(context_sources=src,reason=spec['reason'],evidence=dict(prior=bind(D/f'c{old}-judgment.json'),strategy=bind(D/'STRATEGY.md'))))
with C.connect() as con:g=gov.snapshot(con);p=gov.task_progress(g,T);previous=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='split',diagnostic=b['production_contract397']['scope'],effect_counts={k:v+previous.get('effect_counts',{}).get(k,0) for k,v in p['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),f'grasp439-c{n}-scope')
print('Replanned',n,'remaining',p['remaining'])
