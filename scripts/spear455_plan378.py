"""One ordinary same-grant repair of read-only Curve ownership query."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep
R=Path.cwd();D=Path('results/nihang455-spear-arm');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert (s['cycle'],s['max_corrections'])==(377,385);bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=pk.read_json(R,D/'c377-brief.json');src=copy.deepcopy(s['direction']['context_sources']);changed='src/movie_factory/adapters/blender/nihang_spear455.py'
for key,v in b['source_bindings'].items():
 actual=pk.file_hash(R/v['path'])
 if actual!=v['sha256']:assert v['path']==changed,v['path'];b['source_bindings'][key]=bind(v['path'])
(D/'HANDLER_REVIEW378.md').write_text('''#378read-only repair\n\n377observed current shaft.type=CURVE, not Mesh. Use native object local bound-box corners rather than nonexistentdata.vertices. Closed recipe/source/hash/frame restrictions and query/math remain unchanged. No pose authoring. Source333actor/horse/pole restore passed even on failure.40focused tests pass after repair; no new target or artistic outcome inferred. Retain original377run and all385limits.\n''')
paths=[str(D/'HANDLER_REVIEW378.md'),str(D/'FAILURE377.md'),'.runtime/context-hygiene/runs/spear455-handler-test3/stdout.log']
for p in paths:b['source_bindings'][p]=bind(p)
kt=pk.read_json(R,b['knowledge_task']);kt['id']='spear455-ownership378';assert kt['phase']=='execution'
for p,sha in kt['inputs'].items():
 actual=pk.file_hash(R/p)
 if actual!=sha:assert p==changed,p;kt['inputs'][p]=actual
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
p=D/'knowledge-task378.json';p.write_text(json.dumps(kt,indent=2)+'\n');q=pk.task_packet(R,kt);assert q['dispatch_ready'];b['knowledge_task']=str(p);b['knowledge_digest']=q['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p)
b['work_unit']['causal_experiment']['evidence'].append(bind(D/'FAILURE377.md'));b['work_unit']['scope_challenge']['evidence'].append(bind(D/'HANDLER_REVIEW378.md'));b['production_contract397']['scope']['evidence']['actual_failure377']=bind(D/'FAILURE377.md');b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');steps=pk.read_json(R,D/'c377-steps.json');(D/'c378-brief.json').write_text(json.dumps(b,indent=2)+'\n');(D/'c378-steps.json').write_text(json.dumps(steps,indent=2)+'\n')
with C.connect() as con:g=gov.snapshot(con);progress=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
sc=b['production_contract397']['scope'];op=b['production_contract397']['operations'][0];C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'spear455-ownership378-scope')
with C.connect() as con:gov.validate_plan(con,s,b,R)
C.revise(T,b,bind(D/'DIRECTOR.md'),'Correct read-only shaft Curve handling after actual377failure; same source/question/targets, no artist or startup retry reset.','spear455-ownership378-revision',grounding=dict(context_sources=src,reason='Actual377representation evidence; type-agnostic read-only bounds, original source and restored333protected.',evidence=dict(failure=bind(D/'FAILURE377.md'),review=bind(D/'HANDLER_REVIEW378.md'))));print('378same-source read-only repair prepared; original385ceiling remains.')
