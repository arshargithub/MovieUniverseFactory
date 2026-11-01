"""Final same-grant read-only rendering; reconcile unmeasured oldeffects truthfully."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,retrospective as rt
R=Path.cwd();D=Path('results/nihang455-spear-arm');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert (s['cycle'],s['max_corrections'])==(384,385);bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=pk.read_json(R,D/'c384-brief.json');src=copy.deepcopy(s['direction']['context_sources']);changed={'src/movie_factory/production_workflow.py'}
(D/'REVIEW_EFFECT_RECONCILIATION385.md').write_text('''#385oldtrialeffectbookkeeping, no qualitywaiver

384didnotlaunchnativework: six383TESTINGgatesstillboundto383briefblockedthejob. The383workerhadonlya__worker__FAILoutcome, withnoper-gateeffectmeasurement. Replanninghadpreservedthoseoldtrialsbutthehelperonlyhandled__requirements__. Extendexistinghistory-noteAPIwith explicitkeys: requireexactoldbrief,actualsame-planoutcome, allkeysunresolvedeffect-requiredoldtrials, noalreadymeasuredoverwrite; emitonlyNOT_TESTED. NeverPASS/FAIL, no supersession/deletion/limitreset. Preservelegacydefaultpayloadforidempotency. Existingnegative/current/missing/no-trialcontrolsplusmultiple-key/measured/duplicatecontrolspass. Actual383gatesareexplicitlyinconclusiveandopenagain; current385planmuststillrespond/challenge/admiteach. This istransport/bookkeepingrepair, not source/artist/model/referencefailure. Failure384andallpriorhistoryretained.

Artist381sourceandpositivearm/clothposesunchanged. Originalfresh425333image383alreadyhas0RGBrepeatand source/depsmatch; final384roundtriprepairremainsreviewed/tested. Samefinalrenderplan: completeoriginal425roundtrip, freshalias333first0RGB/camera, thenremainingactualframeswith333first. No thresholdrelaxation/unsafeparentfallback. Sameoriginal385ceiling, no386ornewgrant. Read-onlyrenderingonly; firstactualfailwithholdsfinishing. Internalhandoffrequirescurrentfullrearwithhandsandarm, Director313AVpending.
''')
for k,v in b['source_bindings'].items():
 actual=pk.file_hash(R/v['path'])
 if actual!=v['sha256']:assert v['path'] in changed,v['path'];b['source_bindings'][k]=bind(v['path'])
paths=[*changed,'tests/test_historical_scope426.py',str(D/'REVIEW_EFFECT_RECONCILIATION385.md'),str(D/'EFFECT_RECONCILIATION383.json'),'.runtime/context-hygiene/runs/spear455-effect-reconciliation-tests/stdout.log','.runtime/context-hygiene/runs/spear455-native384-profile/stderr.log']
for p in paths:b['source_bindings'][p]=bind(p)
b['work_unit']['scope_challenge']['evidence'].append(bind(D/'REVIEW_EFFECT_RECONCILIATION385.md'));b['production_contract397']['scope']['evidence']['historical_effects']=bind(D/'EFFECT_RECONCILIATION383.json');b['strategy']='383unmeasuredoldtrialsreconciledasNOT_TESTED/inconclusive; currentplanmustadmitfreshgates. '+b['strategy']
for q in b['expert_plan']['realizations'].values():q['method']=b['strategy']
kt=pk.read_json(R,b['knowledge_task']);kt['id']='spear455-finish385'
for p,sha in kt['inputs'].items():
 actual=pk.file_hash(R/p)
 if actual!=sha:assert p in changed,p;kt['inputs'][p]=actual
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
p=D/'knowledge-task385.json';p.write_text(json.dumps(kt,indent=2)+'\n');q=pk.task_packet(R,kt);assert q['dispatch_ready'];b['knowledge_task']=str(p);b['knowledge_digest']=q['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p);b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native')
with C.connect() as con:r=rt.snapshot(con,T)
note='384no nativejob; old383effectbindingsblockedlaunch. ExacthistoricaltrialsnowNOT_TESTED/inconclusive, no artpass/waiver. Currentfinal385control/renderplanpreservesqualified381sourceandalllimits.';obs=[dict(requirement=q['id'],status='NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='FAIL',observation=note)];covered={x['requirement'] for x in obs}
for x in r['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='spear455-c384-unlaunched-effect-block';ev=dict(failure=bind('.runtime/context-hygiene/runs/spear455-native384-profile/stderr.log'),reconciliation=bind(D/'EFFECT_RECONCILIATION383.json'));batch=[dict(id=eid,action='outcome',data=dict(role='technical',attempt='spear455-c384',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,x in r['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='ineffective' if lookup.get(x['key'])=='FAIL' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'TECHNICAL_FAILURE','spear455-c384-unlaunched-effects-failure')
with C.connect() as con:g=gov.snapshot(con);progress=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
sc=b['production_contract397']['scope'];op=b['production_contract397']['operations'][0];C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'spear455-finish385-scope')
with C.connect() as con:gov.validate_plan(con,s,b,R)
(D/'c385-brief.json').write_text(json.dumps(b,indent=2)+'\n');steps=pk.read_json(R,D/'c384-steps.json');(D/'c385-steps.json').write_text(json.dumps(steps,indent=2)+'\n');C.revise(T,b,bind(D/'DIRECTOR.md'),'Old383trialsreconciledtruthfullyafter384jobblock; freshfinal385admissionrequired, sameactor/source/renderplan, no386orlimitreset.','spear455-finish385-revision',grounding=dict(context_sources=src,reason=b['strategy'],evidence=ev));print('385finalsame-grantread-onlyrenderplanprepared; noautomatic386.')
