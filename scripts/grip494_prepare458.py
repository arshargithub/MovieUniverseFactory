"""Same-grant thumb terminal-contact correction after actual457image failure."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native/c458';D.mkdir(exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==457
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/review492-astra-screen/DIRECTOR494.md');b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip479-c435-opposition/scene.blend')
method='Thumb terminal-pad placement: seed retained455native-thumb parameters, require actual distal55percent thumb skin near index-middle surface, and detect a straight upward gesture from thumb articulation rather than root-to-tip height. All450four-finger/wrist/shaft parameters, source protection and existing collision distances stay fixed. Native thumb bound85degrees remains unchanged.'
early='Palmar/dorsal/axial and thumb-oblique images must show a naturally folded thumb resting across fingers, with distinct index/web. Protruding straight thumb, fused skin or crossing rejects regardless of numeric contact.'
sp='results/grip494-native/c458/STRATEGY.md';(R/sp).write_text('# Thumb terminal-pad correction458\n\nCorrect gesture semantics and actual terminal-pad contact; retain455control and unchanged other joints.\n\n'+method+'\n\nActual457views reject the straight protruding thumb. The old10mmroot-height proxy can forbid a bent thumb above its base, contradicting478. The previous minimum over the whole distal skin can be satisfied near the IP joint while the terminal pad remains away.33tests include both counterexamples. These are hypotheses about why the image fails, not proof that the next pose is natural. Actual images and all contact/preservation guards veto. Six logical slots458..463remain in the original grant; no new spend or reviewer calls.\n')
tests=bind('.runtime/context-hygiene/runs/grip494-c458-handler-tests/stdout.log');changed=['src/movie_factory/adapters/blender/nihang_joint481.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','tests/test_grip494.py'];extra=[sp,tests['path'],'results/grip494-native/C457_REVIEW.json','results/grip490-reference-led/requirement-amendment.json']
for k,v in list(b['source_bindings'].items()):
 now=bind(v['path'])
 if now!=v:
  assert v['path'] in changed,('UNREVIEWED_DRIFT',v['path'])
  b['source_bindings'][k]=now
for p in changed+extra:b['source_bindings'][p]=bind(p)
src.append(dict(id='strategy458',binding=bind(sp),lines=[3,3],category='constraints',status='adopted',required=True,statement='Correct stale height proxy and require terminal pad contact after457actual-image rejection.',scope='Same490grip allocation,458..463; no other joint or motion change.'))
b.update(strategy=method,early_proof=early,scope='Thumb terminal pad and natural flexion only, canonical276source form.')
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=early,failure_condition='Image-visible wrong grasp, invalid contact or protected-domain change rejects; deferred choreography remains unqualified.')
u=b['work_unit'];u.update(operations=['nihang_patch','nihang_frames'],edit_kinds=[h.KIND]);u['appearance_proof']['motion_source']=native
u['scope_decision'].update(rationale=method,worst_proof=early)
u['causal_experiment'].update(hypothesis=method,unknown='Can an anatomically folded thumb achieve actual terminal-pad contact without the stale height constraint?',discriminator=early,success_prediction='Thumb rests naturally across the finger enclosure instead of protruding between knuckles.',failure_prediction='Actual pad contact fails, skin deforms, or visible hand remains unnatural.',failure_response='Reject actual candidate and reassess thumb representation within remaining grant.',evidence=[auth,bind(sp),bind('results/grip494-native/C457_REVIEW.json')])
u['scope_challenge'].update(observation='455reached outside shaft but457images expose nearly straight protruding thumb. Contact proxy and gesture proxy were insufficient.',counterexample='Changing a numerical metric may merely move the defect; positive references and revealing images retain veto.')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip494-c458',query='natural thumb opposition terminal pad contact joint flexion grip reference anatomy');
for p in changed+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip494-native/c458/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
prior=pk.read_json(R,'results/grip494-native/c455/brief.json');ops=copy.deepcopy(prior['production_contract397']['operations']);steps=pk.read_json(R,'results/grip494-native/c455/steps.json')
for st in steps:st['acceptance']=early
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Thumb constraint semantics and terminal-pad fit',control=method)],discriminator=early);next(x for x in sc['children'] if x['id']=='grip_form')['operation_ids']=[o['id'] for o in ops]
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 path=f'results/grip494-native/c458/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,unchanged_source=True,unchanged_collision_distances=True,unchanged_protected_domains=True,bent_thumb_height_counterexample=True,ip_only_contact_counterexample=True),scope='33software tests and inspected code; no artistic qualification. New distal-pad6mmguard strengthens contact; gesture check implements478curled-thumb meaning.')
 (R/path).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][path]=bind(path);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(path)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'457actual form rejection: correct478gesture semantics and require actual terminal thumb contact. Preserve other joints and accepted motion, no new allocation.','grip494-revise458',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),failure=bind('results/grip494-native/C457_REVIEW.json'),tests=tests)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior_review=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior_review.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip494-scope458')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=6,recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Original490/494grip grant458..463only: thumb terminal-pad and gesture-semantics correction, no broader motion or spending.',reason='Actual457image failure exposes contact/gesture proxy errors; preserve evidence and exact remaining scope.')
write('EXCEPTION458.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip494-native/c458/EXCEPTION458.json'),assignment=a),'grip494-exact458')
for name in ['stage','dispatch','transport']:
 text=(R/f'scripts/grip494_{name}455.py').read_text().replace('c455/','c458/').replace("s['cycle']==455","s['cycle']==458").replace('cycle=455','cycle=458').replace('grip494-c455-','grip494-c458-').replace('grip494-455-','grip494-458-').replace("'455; no native","'458; no native").replace('C454_REVIEW.json','C457_REVIEW.json')
 if name=='stage':
  text=text.replace('one used.478','four planning cycles used.478').replace('Nine slots remain','Six logical slots remain').replace('454through-shaft failure requires455thumb-cap/seed control.','457protruding thumb requires458terminal-pad/gesture correction.')
  marker="    eid='grip494-458-'+key;"
  text=text.replace(marker,"    response.update(cause='457images expose protruding straight thumb despite numerical contact; height-only gesture and IP-end proximity proxies do not establish natural thumb placement.')\n    response['causal_assessment'].update(category='representation',changed_prediction=b['strategy'],previous_result='455contact passed but457actual multiview grasp form failed.')\n"+marker)
 (R/f'scripts/grip494_{name}458.py').write_text(text)
print('458prepared within original remaining scope')
