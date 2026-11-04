"""Preserve459contact candidate and admit its missing scoped view evidence."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt,expert_planning as ep,failure_recovery438 as fr
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native/c460';D.mkdir(exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==459
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/review492-astra-screen/DIRECTOR494.md');native=bind('.runtime/factory-native/grip494-c459-gripTarget/scene.blend');contact=bind('.runtime/factory-native/grip494-c459-gripTarget/power482.json')
note='459positive thumb-cap target visibly improves placement. Fresh Astra advisory call accepts enclosure/wrist but marks thumb NOT_RUN because the oblique view is blocked by cloth. Preserve exact459pose; move inspection camera to existing thumb-over angle. No grip or other native pose change. One of two critic calls consumed.'
write('C459_REVIEW.json',dict(cycle=459,technical='PASS',artistic='NOT_RUN',observation=note,evidence=contact))
ev=dict(assessment=bind('results/grip494-native/c460/C459_REVIEW.json'),contact=contact)
with C.connect() as con:z=rt.snapshot(con,T)
pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==pk.digest(s['brief'])}
eid='grip494-c459-result'
if pending:C.retrospective(T,'outcome',dict(role='diagnostic',attempt='459:'+s['fingerprint'],observations=[dict(requirement=k,status='NOT_TESTED',observation=note) for k in pending],evidence=ev),eid)
for k,v in pending.items():C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=eid,result='inconclusive',observation=note,evidence=ev)),eid+'-'+k)
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
method='Render-only evidence completion from returned459candidate: palmar, dorsal, axial, elevated thumb-over and contextual views. No hand reconstruction or native pose change. Bind each view to grasp_form475under485before launch; technical contact is not anatomy acceptance.'
b.update(strategy=method,early_proof='Compare actual459thumb/web and finger enclosure against489positives and451negative in revealing views; reject fused, angular, crushed or anatomically wrong form.',scope='Static276grip views only; accepted motion remains frozen.')
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=b['early_proof'])
b['source_bindings'][native['path']]=native;b['source_bindings'][contact['path']]=contact;b['source_bindings'][ev['assessment']['path']]=ev['assessment']
u=b['work_unit'];u.update(operations=['nihang_save','nihang_frames'],edit_kinds=['diagnostic_view_only']);u['appearance_proof']['motion_source']=native
u['causal_experiment'].update(hypothesis='459shows visible thumb-cap improvement; a clear elevated view must resolve opposition before acceptance.',unknown='Does the unchanged459thumb show credible opposition when the occluding cloth is cleared by camera angle?',discriminator=b['early_proof'],failure_response='Reject actual view and replan local anatomy within remaining original grant.',evidence=[native,contact,ev['assessment']])
u['scope_decision'].update(rationale=method,worst_proof=b['early_proof']);u['scope_challenge'].update(observation=note,counterexample='Numeric contact can still hide a fused or unnatural web; actual image/reference test is mandatory.')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip494-c460');kt['inputs'][native['path']]=native['sha256'];kt['inputs'][ev['assessment']['path']]=ev['assessment']['sha256']
kp='results/grip494-native/c460/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
oldsteps=pk.read_json(R,'results/grip494-native/c459/steps.json');steps=[];ops=[]
for old in oldsteps:
 if old['id'] in {'inspectGrip','gripTarget'}:continue
 st=copy.deepcopy(old)
 if st['id']=='thumb':
  recipe=pk.read_json(R,st['native_recipe']['path']);recipe['view']='grip482_thumb_over';write('thumb-over-recipe.json',recipe);p='results/grip494-native/c460/thumb-over-recipe.json';st['native_recipe']=bind(p);b['source_bindings'][p]=bind(p)
 st.update(depends_on=['sourceSave'],acceptance=b['early_proof']);st.pop('native_parent',None);steps.append(st)
 ops.append(dict(id=st['id'],recipe=st['native_recipe'],**{'class':'control'},requires=['transport'],produces=['transport'],prerequisite_steps=['sourceSave']))
save_recipe=dict(operation='nihang_save',frame=276,width=432,height=768,samples=4)
save_path='results/grip494-native/c460/sourceSave-recipe.json';write('sourceSave-recipe.json',save_recipe);save_bind=bind(save_path);b['source_bindings'][save_path]=save_bind
steps.insert(0,dict(id='sourceSave',kind='proof',depends_on=[],requirements=[q['id'] for q in b['requirements']],acceptance='No-edit reopen/save, scripts/dependencies and exact pose preserved; transport only.',native_recipe=save_bind,native_parent=native))
ops.insert(0,dict(id='sourceSave',recipe=save_bind,**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[]))
b['output_review485']=dict(evidence_steps={x['id']:dict(criteria=['grasp_form475'],role='intended' if x['id']=='context' else 'revealing') for x in steps if x['id']!='sourceSave'})
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];sc.update(first_operation='sourceSave',changes=[dict(domain='View-evidence metadata only',control=method)],discriminator=b['early_proof']);next(x for x in sc['children'] if x['id']=='grip_form')['operation_ids']=[x['id'] for x in steps]
d['failure_policy438']['scope_digest']=fr.scope_digest(b)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'Preserve459candidate and complete scoped static images; clear occluded thumb evidence with existing elevated camera, no reconstruction, limits unchanged.','grip494-revise460',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,**ev)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='sourceSave',next_operation_binding=ops[0]),'grip494-scope460')
assignment=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);assignment.update(limit=4,recipes=[pk.digest(pk.read_json(R,o['recipe']['path'])) for o in ops],scope='Remainder of original490/494grant,460..463only. Retain459candidate, add no-edit native verification and static views; no pose variant or new spend.',reason='459critic withheld thumb judgment due occlusion; preserve native source and use elevated view, preserving original grant ceiling.')
write('EXCEPTION460.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=assignment));C.governance(T,'exception',dict(authority=bind('results/grip494-native/c460/EXCEPTION460.json'),assignment=assignment),'grip494-exact460')
for name in ['stage','dispatch','transport']:
 text=(R/f'scripts/grip494_{name}459.py').read_text().replace('c459/','c460/').replace("s['cycle']==459","s['cycle']==460").replace('cycle=459','cycle=460').replace('grip494-c459-','grip494-c460-').replace('grip494-459-','grip494-460-').replace("'459; no native","'460; no native")
 text=text.replace('C459_REVIEW.json','C459_REVIEW.json')
 if name=='stage':
  text=text.replace('two used.478','three planning cycles used.478').replace('Eight original slots remain','Four original slots remain')
  text=text.replace('459renders retained459candidate with485evidence scope.','460verifies saved459candidate then renders it with485scope.')
  text=text.replace('missing485render-evidence metadata blocked images.459reuses exact459native candidate','459requires current-unit source verification.460reopens exact459native candidate')
 text=text.replace("D=R/'results/grip494-native/c459'","D=R/'results/grip494-native/c460'").replace("R/'results/grip494-native/c455'","R/'results/grip494-native/c460'").replace('Five logical slots remain','Four logical slots remain')
 text=text.replace('C458_REVIEW.json','c460/C459_REVIEW.json').replace('scope-only source', 'scope-only source')
 (R/f'scripts/grip494_{name}460.py').write_text(text)
print('460source-verified render-only plan prepared;459candidate preserved')

