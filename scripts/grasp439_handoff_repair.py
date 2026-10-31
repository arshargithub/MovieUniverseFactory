"""Review/read-only Bridge draft fix; no native run, grant or criterion change."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep
R=Path.cwd();D=Path('results/nihang439-grasp');O=Path('results/nihang429-leader');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==362 and not s['planning_artifacts'];bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=json.loads((O/'c362-brief.json').read_text());src=copy.deepcopy(s['direction']['context_sources'])
(D/'HANDOFF_REPAIR.md').write_text('#439 handoff draft fix\n\nBridge.runsnowreturnsanemptyrunmaponlyforaBRIEFINGdraftwithnofingerprintandnoactualcurrentnativejob.AnEXECUTINGstateorcontradictoryexistingjobstillfailsclosed.ThisfixesKeyErrorinthehandoffcheckerwithoutnativepermission,cyclechangeorartisticPASS.91focusedtestspass;actualmediaunchanged.\n')
changed=[]
for key,item in b['source_bindings'].items():
 h=pk.file_hash(R/item['path'])
 if h!=item['sha256']:
  assert item['path']=='src/movie_factory/native_admission.py',item['path'];b['source_bindings'][key]=bind(item['path']);changed.append(item['path'])
for p in ['src/movie_factory/native_admission.py','tests/test_handoff439.py',str(D/'HANDOFF_REPAIR.md'),str(D/'native_admission-before439.py')]:b['source_bindings'][p]=bind(p)
kt=pk.read_json(R,b['knowledge_task']);kt['id']='grasp439-c362-handoff'
for p in changed:kt['inputs'][p]=pk.file_hash(R/p)
for p in ['src/movie_factory/native_admission.py','tests/test_handoff439.py',str(D/'HANDOFF_REPAIR.md'),str(D/'native_admission-before439.py')]:kt['inputs'][p]=pk.file_hash(R/p)
p=D/'c362-handoff-knowledge-task.json';p.write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];b['knowledge_task']=str(p);b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/'c362-brief.json').write_text(json.dumps(b,indent=2))
C.refresh_unstarted_bindings438(T,b,src,bind(D/'DIRECTOR.md'),dict(review=bind(D/'HANDOFF_REPAIR.md'),tests=bind('.runtime/context-hygiene/runs/grasp439-handoff-qualified2/stdout.log'),before=bind(D/'native_admission-before439.py')),'grasp439-c362-handoff-binding-refresh')
p=D/'EXCEPTION_PROPOSAL.json';old=p.read_bytes();(D/'EXCEPTION_PROPOSAL.before-handoff-repair.json').write_bytes(old);proposal=json.loads(old);proposal['assignment']['brief']=bind(O/'c362-brief.json');p.write_text(json.dumps(proposal,indent=2)+'\n')
C._fresh(C.state(T));h=C.handoff438(T,'method_stop',dict(report=bind(D/'REPORT.md'),decision=bind(p),accounting=bind(D/'ACCOUNTING.json'),failure=bind(D/'c361-judgment.json')),'grasp439-method-stop-handoff');(D/'HANDOFF.json').write_text(json.dumps(h,indent=2)+'\n')
print('Source-current method-stop receipt. No362admission/native run. No extra cycles or altered quality.')
