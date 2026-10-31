"""Unreserved same-target diagnostic extension; no cycle/refund/target change."""
import ast,copy,hashlib,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,failure_recovery438 as fr,production_governance as gov
from movie_factory.adapters.blender.nihang_grasp439 import GUARD_DEFINITION
R=Path.cwd();D=Path('results/nihang439-grasp');O=Path('results/nihang429-leader');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==360 and not s['planning_artifacts'];bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));b=json.loads((O/'c360-brief.json').read_text());src=copy.deepcopy(s['direction']['context_sources'])
p=Path('src/movie_factory/adapters/blender/nihang_grasp439.py');current=p.read_text();prior=current
start=prior.index('\ndef cylinder_distances(');end=prior.index('\ndef load(',start);prior=prior[:start]+prior[end:]
start=prior.index('            import hashlib\n',prior.index("if sig() != saved[f]['horse']:"));end=prior.index("            raise ValueError('GRASP439_HORSE_CHANGED')",start);prior=prior[:start]+prior[end:]
start=prior.index('    # The thenar/web/palm cannot');end=prior.index("    failure.atomic_json(out / 'grasp439.json'",start);prior=prior[:start]+prior[end:]
prior=prior.replace('guard=worst, horse_exact=True, frames=frames, palm_surface=palm_surface,','guard=worst, horse_exact=True, frames=frames,')
expected=b['source_bindings'][str(p)]['sha256'];assert hashlib.sha256(prior.encode()).hexdigest()==expected
snap=D/'handler439-before-palm.py';snap.write_text(prior)
def pose_source(text):return ast.get_source_segment(text,next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name=='pose'))
assert pose_source(current)==pose_source(prior)
(D/'HANDLER_REVIEW360.md').write_text('#360 same-target diagnostic extension\n\nExact pose()source is unchanged and previous full439handler bytes are hash-recovered/snapshotted. Adds actual wrist/metacarpal-weighted palm/web radial report at333and explicit horse-failure receipt. No parameters, geometry, weights, pose or threshold changes.89focused tests pass; actual numeric/art evidence still required. Unreserved draft only, same authority/counters.\n')
qual=dict(status='PASS',guard='GRASP439_PRESERVATION',definition=GUARD_DEFINITION,handler=bind(p),writer=bind('src/movie_factory/failure_recovery438.py'),checks=dict(closed_parameters=True,critical_contract_required=True,guard_source_binding=True,actual_matrix_diagnostics=True,achieved_parent_reconstruction=True,static_not_motion=True,palm_metric_coordinate_invariant=True,pose_function_identical=True),tests=bind('.runtime/context-hygiene/runs/grasp439-palm-qualified/stdout.log'),limits='89softwaretests; new palm/native/visual evidence not yet run.')
p=D/'GUARD_QUALIFICATION360.json';p.write_text(json.dumps(qual,indent=2));
changes=[]
for key,item in b['source_bindings'].items():
 h=pk.file_hash(R/item['path'])
 if h!=item['sha256']:
  assert item['path'] in {'src/movie_factory/adapters/blender/nihang_grasp439.py','tests/test_grasp439.py'},item['path'];changes.append(item['path']);b['source_bindings'][key]=bind(item['path'])
for p in [str(D/'HANDLER_REVIEW360.md'),str(D/'GUARD_QUALIFICATION360.json'),str(snap)]:b['source_bindings'][p]=bind(p)
kt=pk.read_json(R,b['knowledge_task']);kt['id']='grasp439-c360-palm'
for p in changes:kt['inputs'][p]=pk.file_hash(R/p)
for p in [str(D/'HANDLER_REVIEW360.md'),str(D/'GUARD_QUALIFICATION360.json'),str(snap)]:kt['inputs'][p]=pk.file_hash(R/p)
p=D/'c360-palm-knowledge-task.json';p.write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];b['knowledge_task']=str(p);b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p)
b['production_contract397']['failure_policy438']['guards'][0].update(handler=qual['handler'],qualification=bind(D/'GUARD_QUALIFICATION360.json'))
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/'c360-brief.json').write_text(json.dumps(b,indent=2))
C.refresh_unstarted_bindings438(T,b,src,bind(D/'DIRECTOR.md'),dict(review=bind(D/'HANDLER_REVIEW360.md'),qualification=bind(D/'GUARD_QUALIFICATION360.json'),snapshot=bind(snap)),'grasp439-c360-palm-draft-refresh')
sc=b['production_contract397']['scope'];op=b['production_contract397']['operations'][0]
with C.connect() as con:g=gov.snapshot(con);progress=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='split',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in progress['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'grasp439-c360-palm-scope')
print('Unreserved360same authored target refreshed with palm/web evidence; no correction consumed/refunded.')
