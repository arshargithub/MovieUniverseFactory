"""Source-backed refinement within the unchanged Director474 three-slot exception."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,failure_recovery438 as fr,production_governance as gov
from movie_factory.adapters.blender import nihang_grip475 as h
R=Path.cwd();D=R/'results/grip475-enclosing';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle']+1;assert 421<=n<=424 and C.governance_status(T)['remaining']==425-n
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n');b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);ev=bind(D/f'c{n-1}-FAIL.json');test=bind(f'results/grip475-enclosing/tests{n}.log');assert 'passed' in (R/test['path']).read_text()
code=['src/movie_factory/adapters/blender/nihang_grip475.py'];changed=set(code)
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:
  assert v['path'] in changed,v['path'];b['source_bindings'][k]=bind(v['path'])
p=D/f'REFINEMENT{n}.md';p.write_text('#475alternate grasp orientation after421adjacent-regression rejection\nActual421passed contact but150.69degree additional forearm twist visibly distorted elbow/sleeve.422evaluates both undirected cross-axis grip orientations, with a forearm-torsion cost alongside actual skin/contact;48recorded candidates. Native palmar direction remains calibrated, hand/shaft still enclose. Do not preserve the bad sleeve or force any fixed elbow/wrist angle. No new grant, spending or old-guide restart.\n');src.append(dict(id=f'refine{n}',binding=bind(p),lines=[2,2],category='learnings',status='adopted',required=True,statement='Actual wrapping-contact failure drives palm/shaft and chord-flesh clearance; no threshold or authority reset.',scope='Same475five-slot enclosing-contact unit.'))
for pth in [p, D/f'c{n-1}-FAIL.json', R/test['path']]:b['source_bindings'][bind(pth)['path']]=bind(pth)
# Tail algorithms are historical frozen context, not current hand construction.
selection={'tail426_handler':[1,1],'tail426_build_handler':[1,1]}
for x in src:
 if x['id'] in selection:x['lines']=selection[x['id']]
write(D/f'SOURCE_SELECTION{n}.json',dict(selections=selection,reason='Retain full IDs/status/roles/hashes/acceptance and frozen tail source. Read old handlers previously; only historical method titles needed in current hand-packet. No authority or quality requirement dropped and no cap increase.'))
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id=f'grip475-c{n}',pending_review=None)
for pth in code+[str(p.relative_to(R)),ev['path'],test['path']]:kt['inputs'][pth]=pk.file_hash(R/pth)
kp=D/f'c{n}-knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write(D/f'c{n}-knowledge-packet.json',packet);b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
b['strategy']=b['strategy'].replace('24bounded','48bounded')+' Actual421contact passed but excessive forearm torsion distorted the sleeve. Evaluate both cross-axis grip orientations, favouring reduced torsion; retain calibrated palmar direction, actual skin and3mm veto.48recorded candidates; actual reverse/cloth image still vetoes.'
for r in b['expert_plan']['realizations'].values():r['method']=b['strategy']
u=b['work_unit'];u['cycle_window']=[n,424];u['causal_experiment'].update(hypothesis=b['strategy'],failure_response='Reject failed actual skin/view, preserve all24samples and original limits.');u['causal_experiment']['evidence'] += [ev,bind(p)];u['scope_challenge']['evidence']+=[ev];b['production_contract397']['scope'].update(question=b['audience_result'],changes=[dict(domain='Enclosing palm/shaft and finger chord contact',control=b['strategy'])]);b['production_contract397']['scope']['evidence'][f'refinement{n}']=bind(p)
steps=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['steps']);ops=b['production_contract397']['operations']
for st,op in zip(steps,ops):
 r=pk.read_json(R,st['native_recipe']['path']);q=D/f'c{n}-{st["id"]}-recipe.json';write(q,r);st['native_recipe']=op['recipe']=bind(q);b['source_bindings'][bind(q)['path']]=bind(q)
for guard in b['production_contract397']['failure_policy438']['guards']:
 guard['handler']=bind(code[0]);q=D/f'c{n}-guard-{guard["id"]}.json';write(q,dict(status='PASS',guard=guard['id'],definition=guard['definition'],handler=guard['handler'],writer=guard['writer'],tests=test,checks=dict(closed_payload=True,actual_skin_not_capsules=True,failed_contact_fatal=True),scope='Code/numerical fit tests only; no native/art qualification.'));guard['qualification']=bind(q);b['source_bindings'][bind(q)['path']]=bind(q)
b['production_contract397']['failure_policy438']['scope_digest']=fr.scope_digest(b)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write(D/f'c{n}-brief.json',b);write(D/f'c{n}-steps.json',steps)
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='change_method',diagnostic=b['production_contract397']['scope'],effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),f'grip475-scope{n}')
C.revise(T,b,bind(D/'DIRECTOR.md'),f'475same five-slot enclosing-contact exception: refine actual failed contact in{n}, not a new grant. Geometry and reverse/film veto unchanged.',f'grip475-revise{n}',grounding=dict(context_sources=src,reason=b['strategy'],evidence=dict(refinement=bind(p),failure=ev)))
print('prepared',n,C.state(T)['stage'])
