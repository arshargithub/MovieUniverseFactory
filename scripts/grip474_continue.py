"""Source-backed refinement within the unchanged Director474 three-slot exception."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,failure_recovery438 as fr,production_governance as gov
from movie_factory.adapters.blender import nihang_grip474 as h
R=Path.cwd();D=R/'results/grip474-low-arm';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle']+1;assert n in [418,419] and C.governance_status(T)['remaining']==420-n
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n');b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);ev=bind(D/f'c{n-1}-FAIL.json');test=bind(f'.runtime/context-hygiene/runs/grip474-tests{n}.log');assert 'passed' in (R/test['path']).read_text()
code=['src/movie_factory/adapters/blender/nihang_grip474.py'];changed=set(code)
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:
  assert v['path'] in changed,v['path'];b['source_bindings'][k]=bind(v['path'])
p=D/f'REFINEMENT{n}.md';p.write_text('# Source-backed refinement within474\nActual417failed skin contact;418contact passed but actual left/reverse images FAIL because non-index digits hang open like a released hand. Final419retains neutral wrist/shaft seating and folds non-index digits into the palmar side, using a compact guiding clasp rather than a dangling open hand.32recorded seating samples retained; numerical contact still cannot qualify enclosure. No temporal or whole-character acceptance. Correct diagnostic API to diagnostic_camera. Preserve native-neutral wrist, endpoints, source and all prior history. No failed native parent, no restart of old rigid grasp, no additional cycle/spend allowance. Actual left/reverse/film still veto after geometry.\n');src.append(dict(id=f'refine{n}',binding=bind(p),lines=[2,2],category='learnings',status='adopted',required=True,statement='Actual failed contact drives lateral shaft-seat fit around index, without tolerances/authority reset.',scope='Same474three-slot hand/wrist unit.'))
for pth in [p, D/f'c{n-1}-FAIL.json', R/test['path']]:b['source_bindings'][bind(pth)['path']]=bind(pth)
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id=f'grip474-c{n}',pending_review=None)
for pth in code+[str(p.relative_to(R)),ev['path'],test['path']]:kt['inputs'][pth]=pk.file_hash(R/pth)
kp=D/f'c{n}-knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write(D/f'c{n}-knowledge-packet.json',packet);b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
for k in ['strategy','early_proof']:
 b[k]=b[k].replace('Eight recorded seating probes','32 recorded angular seating probes').replace('Eight bounded seating','32 bounded angular seating')
b['strategy']+=' Actual417thumb-base/palm interference requires seating the staff beside the extended index instead of in its thumb web. Use32recorded angle/pad/thumb-height contact fits; no changed threshold. Actual diagnostic_camera API corrected; failed source never reused.'
if n==419:b['strategy']+=' Actual418source-bound left/reverse render rejects open hanging fingers, despite passing contact. Keep actual new neutral wrist but fold middle/ring/pinky palmar, distinguish guiding pinch from empty released hand. Final grant cycle; no motion claimed from303static.';b['early_proof']+=' Explicitly inspect actual enclosure of non-index digits, pinched thumb and reverse curl in both views before any transfer.'
u=b['work_unit'];u['cycle_window']=[n,419];u['causal_experiment'].update(hypothesis=b['strategy'],failure_response='Reject failed actual skin/view, preserve all32samples and original limits.');u['causal_experiment']['evidence'] += [ev,bind(p)];u['scope_challenge']['evidence']+=[ev];b['production_contract397']['scope'].update(question=b['audience_result'],changes=[dict(domain='Task-relative longitudinal clasp shaft seating',control=b['strategy'])]);b['production_contract397']['scope']['evidence'][f'refinement{n}']=bind(p)
steps=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['steps']);ops=b['production_contract397']['operations']
for st,op in zip(steps,ops):
 r=pk.read_json(R,st['native_recipe']['path']);q=D/f'c{n}-{st["id"]}-recipe.json';write(q,r);st['native_recipe']=op['recipe']=bind(q);b['source_bindings'][bind(q)['path']]=bind(q)
for guard in b['production_contract397']['failure_policy438']['guards']:
 guard['handler']=bind(code[0]);q=D/f'c{n}-guard-{guard["id"]}.json';write(q,dict(status='PASS',guard=guard['id'],definition=guard['definition'],handler=guard['handler'],writer=guard['writer'],tests=test,checks=dict(closed_payload=True,actual_skin_not_capsules=True,failed_contact_fatal=True),scope='Code/numerical fit tests only; no native/art qualification.'));guard['qualification']=bind(q);b['source_bindings'][bind(q)['path']]=bind(q)
b['production_contract397']['failure_policy438']['scope_digest']=fr.scope_digest(b)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write(D/f'c{n}-brief.json',b);write(D/f'c{n}-steps.json',steps)
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='change_method',diagnostic=b['production_contract397']['scope'],effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),f'grip474-scope{n}')
C.revise(T,b,bind(D/'DIRECTOR.md'),f'474same three-slot exception: refine actual failed contact in{n}, not a new grant. Geometry and reverse/film veto unchanged.',f'grip474-revise{n}',grounding=dict(context_sources=src,reason=b['strategy'],evidence=dict(refinement=bind(p),failure=ev)))
print('prepared',n,C.state(T)['stage'])
