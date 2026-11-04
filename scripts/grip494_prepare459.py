"""Same-grant thumb terminal-contact correction after actual458image failure."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native/c459';D.mkdir(exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==458
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/review492-astra-screen/DIRECTOR494.md');b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip479-c435-opposition/scene.blend')
method='Positive thumb-cap placement: add a soft target over the middle of index phalanx,13mm above its bone along shaft axis, while retaining actual terminal skin contact and all collision guards. This is a reference-informed craft hypothesis, not a universal pose angle. Four fingers, wrist, shaft and accepted motion remain frozen.'
early='Palmar/dorsal/axial and thumb-oblique images must show a naturally folded thumb resting across fingers, with distinct index/web. Protruding straight thumb, fused skin or crossing rejects regardless of numeric contact.'
sp='results/grip494-native/c459/STRATEGY.md';(R/sp).write_text('# Thumb terminal-pad correction459\n\nPlace thumb across index rather than minimize proximity alone; retain458failed control and unchanged other joints.\n\n'+method+'\n\nActual458palmar image remains nearly identical despite terminal contact passing. Negative contact constraints do not prescribe natural opposition. Add a positive soft placement target instead of another arbitrary fixed angle.33existing tests preserve previous constraints. These are hypotheses about why the image fails, not proof that the next pose is natural. Actual images and all contact/preservation guards veto. Five logical slots459..463remain in the original grant; no new spend or reviewer calls.\n')
tests=bind('.runtime/context-hygiene/runs/grip494-c459-handler-tests-corrected/stdout.log');changed=['src/movie_factory/adapters/blender/nihang_joint481.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','tests/test_grip494.py'];extra=[sp,tests['path'],'results/grip494-native/C458_REVIEW.json','results/grip490-reference-led/requirement-amendment.json']
for k,v in list(b['source_bindings'].items()):
 now=bind(v['path'])
 if now!=v:
  assert v['path'] in changed,('UNREVIEWED_DRIFT',v['path'])
  b['source_bindings'][k]=now
for p in changed+extra:b['source_bindings'][p]=bind(p)
src.append(dict(id='strategy459',binding=bind(sp),lines=[3,3],category='constraints',status='adopted',required=True,statement='Add positive thumb-cap target after458contact-only correction failed visibly.',scope='Same490grip allocation,459..463; no other joint or motion change.'))
b.update(strategy=method,early_proof=early,scope='Thumb terminal pad and natural flexion only, canonical276source form.')
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=early,failure_condition='Image-visible wrong grasp, invalid contact or protected-domain change rejects; deferred choreography remains unqualified.')
u=b['work_unit'];u.update(operations=['nihang_patch','nihang_frames'],edit_kinds=[h.KIND]);u['appearance_proof']['motion_source']=native
u['scope_decision'].update(rationale=method,worst_proof=early)
u['causal_experiment'].update(hypothesis=method,unknown='Can a positive index-cap target fold the thumb naturally while retaining actual contact?',discriminator=early,success_prediction='Thumb rests naturally across the finger enclosure instead of protruding between knuckles.',failure_prediction='Actual pad contact fails, skin deforms, or visible hand remains unnatural.',failure_response='Reject actual candidate and reassess thumb representation within remaining grant.',evidence=[auth,bind(sp),bind('results/grip494-native/C458_REVIEW.json')])
u['scope_challenge'].update(observation='458terminal contact passed but thumb remained protruding. Negative constraints lack a positive pose target.',counterexample='Changing a numerical metric may merely move the defect; positive references and revealing images retain veto.')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip494-c459',query='natural thumb opposition terminal pad contact joint flexion grip reference anatomy');
for p in changed+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip494-native/c459/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
prior=pk.read_json(R,'results/grip494-native/c455/brief.json');ops=copy.deepcopy(prior['production_contract397']['operations']);steps=pk.read_json(R,'results/grip494-native/c455/steps.json')
for st in steps:st['acceptance']=early
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Thumb constraint semantics and terminal-pad fit',control=method)],discriminator=early);next(x for x in sc['children'] if x['id']=='grip_form')['operation_ids']=[o['id'] for o in ops]
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 path=f'results/grip494-native/c459/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,unchanged_source=True,unchanged_collision_distances=True,unchanged_protected_domains=True,bent_thumb_height_counterexample=True,ip_only_contact_counterexample=True),scope='33software tests and inspected code; no artistic qualification. New distal-pad6mmguard strengthens contact; gesture check implements478curled-thumb meaning.')
 (R/path).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][path]=bind(path);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(path)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'458actual form rejection: add positive index-cap placement target. Preserve other joints and accepted motion, no new allocation.','grip494-revise459',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),failure=bind('results/grip494-native/C458_REVIEW.json'),tests=tests)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior_review=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior_review.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip494-scope459')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=5,recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Original490/494grip grant459..463only: thumb positive index-cap placement correction, no broader motion or spending.',reason='Actual458image failure shows contact alone does not establish natural opposition; preserve evidence and exact remaining scope.')
write('EXCEPTION459.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip494-native/c459/EXCEPTION459.json'),assignment=a),'grip494-exact459')
for name in ['stage','dispatch','transport']:
 text=(R/f'scripts/grip494_{name}458.py').read_text().replace('c458/','c459/').replace("s['cycle']==458","s['cycle']==459").replace('cycle=458','cycle=459').replace('grip494-c458-','grip494-c459-').replace('grip494-458-','grip494-459-').replace("'455; no native","'459; no native").replace('C457_REVIEW.json','C458_REVIEW.json')
 if name=='stage':
  text=text.replace('one used.478','four planning cycles used.478').replace('Nine slots remain','Five logical slots remain').replace('454through-shaft failure requires455thumb-cap/seed control.','458protruding thumb requires459terminal-pad/gesture correction.')
  marker="    eid='grip494-459-'+key;"
  text=text.replace(marker,"    response.update(cause='458images expose protruding straight thumb despite numerical contact; height-only gesture and IP-end proximity proxies do not establish natural thumb placement.')\n    response['causal_assessment'].update(category='representation',changed_prediction=b['strategy'],previous_result='455contact passed but458actual multiview grasp form failed.')\n"+marker)
 text=text.replace("D=R/'results/grip494-native/c455'","D=R/'results/grip494-native/c459'").replace('Six logical slots remain','Five logical slots remain')
 text=text.replace('height-only gesture and IP-end proximity proxies do not establish natural thumb placement.','actual terminal contact did not change the protruding form; add positive index-cap target.').replace('455contact passed but457actual multiview grasp form failed.','458contact passed but actual form still failed.')
 (R/f'scripts/grip494_{name}459.py').write_text(text)
print('459prepared within original remaining scope')
