"""Qualify narrow cross-cycle read-only source reuse, retain same render plan/limits."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,retrospective as rt
R=Path.cwd();D=Path('results/nihang455-spear-arm');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert (s['cycle'],s['max_corrections'])==(382,385);bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=pk.read_json(R,D/'c382-brief.json');src=copy.deepcopy(s['direction']['context_sources'])
with C.connect() as con:assert con.execute('SELECT COUNT(*) FROM native_runs WHERE task=? AND cycle=382',(T,)).fetchone()[0]==0
(D/'RENDER_ADMISSION383.md').write_text('''#383narrow existing-source renderer integration

382dispatch blocked before any native job: old334guard required a same-cycle saved native even though397canonical381pose_form and its actual native were already fully qualified. No raw Blender/copy/alternateDBfallback. Add reviewed read-only Bridge reuse path: only nihang_render/nihang_frames may consume exactly one active canonical same-taskpose_form, conditions/native/artifact/evidenceexact, named consumerstep, same-taskoldernativeartifactexactlyone, actual native reviewPASS/handlerdigest/dependencies/bindingsfresh. Original routedoperations, current typedcontract, budget/retirement/source guards and worker validations all run first and remain unchanged. No authoring exception or transport/target-form substitute. Closed native must still have actual positive review. Invalid/other-task/stale/wrong-kind/wrong-consumer/duplicate/future/unreviewed controls reject.53focused tests pass; mockedfixtures do not execute alternateDBnativework. Actual381source helperqualificationsucceedswithoutlaunch. No artistapproval or worker/model/spendclaim.

Same unchanged381native, same planned333firstcomparison and140actualframes. Keep control IDs382as method names, actualrun/cycle383historydistinct.382unlaunchedfailure retained/charged, not a startup crash or allowance reset. Same455max385. Before finaldense render require actual0RGB/cameraprobe, then repeat333firstinallchunks. No known defect waiver, no tinyimageproxyrelaxation. No global native capability claimed beyond tested same-taskcross-cycleread-onlysource reuse.
''')
paths=['src/movie_factory/native_admission.py','tests/test_render_parent455.py',str(D/'RENDER_ADMISSION383.md'),'.runtime/context-hygiene/runs/spear455-final-all-tests/stdout.log','.runtime/context-hygiene/runs/spear455-native382-profile/stderr.log']
for p in paths:b['source_bindings'][p]=bind(p)
b['strategy']='Qualified381source unchanged. Reviewed canonical same-task pose/native reuse through existing Bridge; no current-cycle resave needed. '+b['strategy'];b['work_unit']['causal_experiment']['evidence'].append(bind(D/'RENDER_ADMISSION383.md'));b['work_unit']['scope_challenge']['evidence'].append(bind(D/'RENDER_ADMISSION383.md'));b['production_contract397']['scope']['evidence']['read_only_admission383']=bind(D/'RENDER_ADMISSION383.md')
for q in b['expert_plan']['realizations'].values():q['method']=b['strategy']
kt=pk.read_json(R,b['knowledge_task']);kt['id']='spear455-finish383'
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
p=D/'knowledge-task383.json';p.write_text(json.dumps(kt,indent=2)+'\n');q=pk.task_packet(R,kt);assert q['dispatch_ready'];b['knowledge_task']=str(p);b['knowledge_digest']=q['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p);b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native')
with C.connect() as con:r=rt.snapshot(con,T)
note='382plannedreadonlyrendercouldnotenteroldsame-cyclenativeguard, despitevalid381pose/source. No nativeattempt or newartistcandidate.383reviewed/testednarrowcanonicalsame-tasksourcepath preservesallotherguards. Actualpixelcontrolstillpending.';obs=[dict(requirement=q['id'],status='NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='FAIL',observation=note)];covered={x['requirement'] for x in obs}
for x in r['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='spear455-c382-predispatch-failure';ev=dict(failure=bind('.runtime/context-hygiene/runs/spear455-native382-profile/stderr.log'),integration=bind(D/'RENDER_ADMISSION383.md'));batch=[dict(id=eid,action='outcome',data=dict(role='technical',attempt='spear455-c382',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,x in r['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='ineffective' if lookup.get(x['key'])=='FAIL' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'TECHNICAL_FAILURE','spear455-c382-unlaunched-admission-failure')
with C.connect() as con:g=gov.snapshot(con);progress=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
sc=b['production_contract397']['scope'];op=b['production_contract397']['operations'][0];C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'spear455-finish383-scope')
with C.connect() as con:gov.validate_plan(con,s,b,R)
(D/'c383-brief.json').write_text(json.dumps(b,indent=2)+'\n');steps=pk.read_json(R,D/'c382-steps.json');(D/'c383-steps.json').write_text(json.dumps(steps,indent=2)+'\n');C.revise(T,b,bind(D/'DIRECTOR.md'),'Reviewedintegrationofsame-taskcanonicalpose/nativesourcereuseafter382prelaunchguardfailure; unchangedsource/rendercontrolmethodand385limit.','spear455-finish383-revision',grounding=dict(context_sources=src,reason=b['strategy'],evidence=ev));print('383readonlyrenderpathprepared; same385ceiling, noartistdatachange.')
