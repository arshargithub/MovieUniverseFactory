"""Same-task455 causal solver-bound correction; no new allocation or launch."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native/c455';D.mkdir(exist_ok=True)
T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==454
bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p))
write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
auth=bind('results/review492-astra-screen/DIRECTOR494.md')
method='Separate native-thumb rotation bound from wrist bound: retain wrist28degree cap, permit thumb85degree norm to reach measured67.266degree outside-pole direction. Seed shortest-arc first-thumb direction only; native roll and distal joint bases remain restored. Preserve exact450four fingers/wrist/shaft and unchanged actual skin/contact/appearance vetoes.'
early='Reject thumb crossing the shaft, confluent thumb/index or triangular web in actual palmar/dorsal/axial views. Numeric contact alone cannot pass; source435 and original accepted domains remain fixed.'
sp=D/'STRATEGY.md';sp.write_text('# Cycle455 native thumb branch control\n\n'+method+'\n\n454failed actual skin penetration17.527mm and visible through-pole thumb. The shared wrist28degree norm prevented native thumb reaching the previous outside branch, measured67.266degrees. This trial tests that concrete implementation constraint, not another blind pose variant. Native roll may still distort or contact may fail; either rejects. Nine of490ten cycles remain; no allocation extension, no advisory review call yet.\n')
tests=bind('.runtime/context-hygiene/runs/grip494-c455-handler-tests/stdout.log')
changed=['src/movie_factory/adapters/blender/nihang_joint481.py','tests/test_grip494.py']
extra=[str(sp.relative_to(R)),'results/grip494-native/C454_REVIEW.json',tests['path']]
with scope():
 for k,v in list(b['source_bindings'].items()):
  now=bind(v['path'])
  if now!=v:
   assert v['path'] in changed,('UNREVIEWED_DRIFT',v['path'])
   b['source_bindings'][k]=now
 for p in changed+extra:b['source_bindings'][p]=bind(p)
src.append(dict(id='strategy455',binding=bind(str(sp.relative_to(R))),lines=[3,3],category='constraints',status='adopted',required=True,statement='454native origin could not reach outside branch under inherited wrist cap; isolate thumb cap and direction seed.',scope='Same490grip grant,455..463remaining; preserve anatomy and protection thresholds.'))
b.update(strategy=method,early_proof=early)
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=early)
u=b['work_unit'];u['causal_experiment'].update(hypothesis=method,unknown='Does native thumb outside-branch initialization avoid the through-pole local solution and preserve rounded web?',discriminator=early,evidence=[auth,bind(str(sp.relative_to(R))),bind('results/grip494-native/C454_REVIEW.json')]);u['scope_decision'].update(rationale=method,worst_proof=early);u['scope_challenge'].update(observation='454failed actual contact; native thumb reach was constrained by wrist cap.',counterexample='Outside direction can still produce fused skin or an unnatural thumb roll; actual image remains veto.')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip494-c455',query='thumb native rest axial roll shaft contact local optimization branch constraint')
for p in changed+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp=str((D/'knowledge-task.json').relative_to(R));write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet)
b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
ops=b['production_contract397']['operations'];sc=b['production_contract397']['scope'];sc.update(changes=[dict(domain='Thumb native rotation bound and outside-direction seed',control=method)],discriminator=early)
guards=b['production_contract397']['failure_policy438']['guards']
for g in guards:
 q=copy.deepcopy(pk.read_json(R,g['qualification']['path']));q['tests']=tests;q['checks']['thumb_and_wrist_caps_separate']=True;q['scope']='31scoped handler tests; cap separation and seed reviewed. No art qualification.'
 name='guard-'+g['id']+'.json';write(name,q);g['qualification']=bind(str((D/name).relative_to(R)));b['source_bindings'][g['qualification']['path']]=g['qualification']
b['production_contract397']['failure_policy438']['scope_digest']=fr.scope_digest(b)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',pk.read_json(R,'results/grip494-native/steps.json'))
C.revise(T,b,auth,'Within490ten-cycle grant:454image/contact rejection and measured solver-bound diagnosis; separate thumb and wrist caps, no increased limits.', 'grip494-revise455',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(str(sp.relative_to(R))),failure=bind('results/grip494-native/C454_REVIEW.json'),tests=tests)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip494-scope455')
# Same finite exception has exactly the same recipes and original10limit. No renewal.
print('455 revised; original exception and allocation retained')
