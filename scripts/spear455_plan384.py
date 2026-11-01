"""Complete source-reuse post-validation repair; no artist/source mutation."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep
R=Path.cwd();D=Path('results/nihang455-spear-arm');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert (s['cycle'],s['max_corrections'])==(383,385);bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=pk.read_json(R,D/'c383-brief.json');src=copy.deepcopy(s['direction']['context_sources']);changed={'src/movie_factory/native_admission.py','tests/test_render_parent455.py'}
(D/'RENDER_ROUNDTRIP384.md').write_text('''#384source roundtrip repair and applied reassessment

383Blenderworker returned valid image/manifest with exit0. Post-validatorstilllookedonlyinsame-cycledependenciesandthrewStopIteration. Failedrunremainsimmutable. Offlineactual383imageequalsthe381original425fresh333imagewithmaxRGB0; actualsnapshotanddependenciesmatchexactly. No artistfailureorstartupfailure. InitialhelpertestsdidnotcovercompleteBridgecallsite; this gap is captured, not blamed on reference/anatomy.

Two ineffective transport interventions trigger applied scope reassessment: do not broaden artistwork. Isolate complete source-roundtripcontrol first, pairedpixelcalibration second, denseframeslast. NewBridge carries the actual reviewed source record resolved at admission into post-return validation, requalifies it, and retains original snapshot/dependency equality checks. No second divergent lookup. Narrowhelper returns the native record rather than bool; all active canonical same-taskpose/native/consumer/binding/engine/review guards retained.87focused tests include mocked complete worker roundtrip and source resolver wiring plus original native/authoring/guard regressions; no actual alternativeDBexecution. Artist/horse/flag source remains exact381native, sameframes/profile/clock. No thresholdweakening, new resource/model authority or extra grant. Same385ceiling.

First actual384original425333native must complete whole admission/worker/postvalidator/review path, thenalias333firstprobe0RGB/0camera. Only then renderremaining130frameswith333firstsharedcontrol.383failureanditsvalid-butFAILEDimageareevidence, not reused as a passing run. No camera/body/clothpatch for tinycomparisonnoise. If full roundtrip or pairedcontrol stillfails, withholddensework and diagnose remaining failure under finiteauthority.
''')
for k,v in b['source_bindings'].items():
 actual=pk.file_hash(R/v['path'])
 if actual!=v['sha256']:assert v['path'] in changed,v['path'];b['source_bindings'][k]=bind(v['path'])
paths=[*changed,str(D/'RENDER_ROUNDTRIP384.md'),'.runtime/context-hygiene/runs/spear455-native-roundtrip-tests/stdout.log','results/nihang455-spear-arm/c383/profile425382-run.json']
for p in paths:b['source_bindings'][p]=bind(p)
b['strategy']='Complete full reviewed-source admission/worker/postvalidation roundtrip first; resolved source record carries through both guards. '+b['strategy'];b['work_unit']['causal_experiment']['evidence'].append(bind(D/'RENDER_ROUNDTRIP384.md'));b['work_unit']['scope_challenge'].update(observation='Two transport failures isolated from successful source pose. Test full roundtrip, thenpairedclock, thendenseframes; noartistchanges.',counterexample='A helper-onlytestmissedtheoldpostvalidatorlookup; requirecompleteworkerroundtripandactualsnapshot/dependencycheck.',evidence=[bind(D/'RENDER_ROUNDTRIP384.md')]);b['production_contract397']['scope']['evidence']['postvalidator_failure383']=bind(D/'RENDER_ROUNDTRIP384.md')
for q in b['expert_plan']['realizations'].values():q['method']=b['strategy']
kt=pk.read_json(R,b['knowledge_task']);kt['id']='spear455-finish384'
for p,sha in kt['inputs'].items():
 actual=pk.file_hash(R/p)
 if actual!=sha:assert p in changed,p;kt['inputs'][p]=actual
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
p=D/'knowledge-task384.json';p.write_text(json.dumps(kt,indent=2)+'\n');q=pk.task_packet(R,kt);assert q['dispatch_ready'];b['knowledge_task']=str(p);b['knowledge_digest']=q['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p);b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native')
with C.connect() as con:g=gov.snapshot(con);progress=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
sc=b['production_contract397']['scope'];op=b['production_contract397']['operations'][0];C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'spear455-finish384-scope')
with C.connect() as con:gov.validate_plan(con,s,b,R)
(D/'c384-brief.json').write_text(json.dumps(b,indent=2)+'\n');steps=pk.read_json(R,D/'c383-steps.json');(D/'c384-steps.json').write_text(json.dumps(steps,indent=2)+'\n');C.revise(T,b,bind(D/'DIRECTOR.md'),'383source-reuseprecheckpassedbutpostvalidatorassumedcurrent-cyclesource.87tests/actualsnapshot/imageevidence support completedroundtriprepair; samepose/source/limits.','spear455-finish384-revision',grounding=dict(context_sources=src,reason=b['strategy'],evidence=dict(review=bind(D/'RENDER_ROUNDTRIP384.md'),failed=bind(D/'c383/profile425382-run.json'))));print('384fullroundtripthenpairedcontrolprepared; same385ceiling.')
