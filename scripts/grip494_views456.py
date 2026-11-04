"""Preserve455contact candidate and admit its missing scoped view evidence."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt,expert_planning as ep,failure_recovery438 as fr
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native/c456';D.mkdir(exist_ok=True);T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==455
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/review492-astra-screen/DIRECTOR494.md');native=bind('.runtime/factory-native/grip494-c455-gripTarget/scene.blend');contact=bind('.runtime/factory-native/grip494-c455-gripTarget/power482.json')
note='455actual contact and preservation pass, including0.291mmmaximum shaft penetration. Artistic form remains NOT_TESTED: missing render evidence_steps metadata blocked views. Preserve candidate, correct render planning; do not claim visible progress.'
write('C455_REVIEW.json',dict(cycle=455,technical='PASS',artistic='NOT_TESTED',observation=note,evidence=contact))
ev=dict(assessment=bind('results/grip494-native/c456/C455_REVIEW.json'),contact=contact)
with C.connect() as con:z=rt.snapshot(con,T)
pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==pk.digest(s['brief'])}
eid='grip494-c455-result'
if pending:C.retrospective(T,'outcome',dict(role='diagnostic',attempt='455:'+s['fingerprint'],observations=[dict(requirement=k,status='NOT_TESTED',observation=note) for k in pending],evidence=ev),eid)
for k,v in pending.items():C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=eid,result='inconclusive',observation=note,evidence=ev)),eid+'-'+k)
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
method='Render-only evidence completion from returned455candidate: palmar, dorsal, axial, thumb-oblique and contextual views. No hand reconstruction or native pose change. Bind each view to grasp_form475under485before launch; technical contact is not anatomy acceptance.'
b.update(strategy=method,early_proof='Compare actual455thumb/web and finger enclosure against489positives and451negative in revealing views; reject fused, angular, crushed or anatomically wrong form.',scope='Static276grip views only; accepted motion remains frozen.')
for v in b['expert_plan']['realizations'].values():v.update(method=method,early_proof=b['early_proof'])
b['source_bindings'][native['path']]=native;b['source_bindings'][contact['path']]=contact;b['source_bindings'][ev['assessment']['path']]=ev['assessment']
u=b['work_unit'];u.update(operations=['nihang_frames'],edit_kinds=['diagnostic_view_only']);u['appearance_proof']['motion_source']=native
u['causal_experiment'].update(hypothesis='455native-thumb branch resolves numeric contact; actual shape may still fail.',unknown='Does455thumb/web look natural from revealing views?',discriminator=b['early_proof'],failure_response='Reject actual view and replan local anatomy within remaining original grant.',evidence=[native,contact,ev['assessment']])
u['scope_decision'].update(rationale=method,worst_proof=b['early_proof']);u['scope_challenge'].update(observation=note,counterexample='Numeric contact can still hide a fused or unnatural web; actual image/reference test is mandatory.')
kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt.update(id='grip494-c456');kt['inputs'][native['path']]=native['sha256'];kt['inputs'][ev['assessment']['path']]=ev['assessment']['sha256']
kp='results/grip494-native/c456/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
oldsteps=pk.read_json(R,'results/grip494-native/c455/steps.json');steps=[];ops=[]
for old in oldsteps:
 if old['id'] in {'inspectGrip','gripTarget'}:continue
 st=copy.deepcopy(old);st.update(depends_on=[],native_parent=native,acceptance=b['early_proof']);steps.append(st)
 ops.append(dict(id=st['id'],recipe=st['native_recipe'],**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[]))
b['output_review485']=dict(evidence_steps={x['id']:dict(criteria=['grasp_form475'],role='intended' if x['id']=='context' else 'revealing') for x in steps})
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];sc.update(first_operation='palmar',changes=[dict(domain='View-evidence metadata only',control=method)],discriminator=b['early_proof']);next(x for x in sc['children'] if x['id']=='grip_form')['operation_ids']=[x['id'] for x in steps]
d['failure_policy438']['scope_digest']=fr.scope_digest(b)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'Preserve455candidate and complete scoped static images; repair missing485view metadata, no reconstruction, limits unchanged.','grip494-revise456',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,**ev)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);prior=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='palmar',next_operation_binding=ops[0]),'grip494-scope456')
for name in ['stage','dispatch','transport']:
 text=(R/f'scripts/grip494_{name}455.py').read_text().replace('c455/','c456/').replace("s['cycle']==455","s['cycle']==456").replace('cycle=455','cycle=456').replace('grip494-c455-','grip494-c456-').replace('grip494-455-','grip494-456-').replace("'455; no native","'456; no native")
 if name=='stage':
  text=text.replace("strategy='results/grip494-native/c456/STRATEGY.md'","strategy='results/grip494-native/c455/STRATEGY.md'")
  text=text.replace("failure='results/grip494-native/C454_REVIEW.json'","failure='results/grip494-native/c456/C455_REVIEW.json'")
  text=text.replace("'Native outside branch before mesh edits; inherited pose rejected.'","'Reuse455candidate; no reconstruction for metadata repair.'")
  text=text.replace("'Nine slots remain through463; one worker; max2critics; no spend.'","'Eight original slots remain through463; one worker; max2critics; no spend.'")
 (R/f'scripts/grip494_{name}456.py').write_text(text)
print('456render-only plan prepared;455candidate preserved')

