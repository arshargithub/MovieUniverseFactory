"""One source-bound representation repair; actual353fit/requested poses frozen."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender.nihang_spear436 import GUARD_DEFINITION
from movie_factory.adapters.blender.nihang_patch import validate
R=Path.cwd();O=R/'results/nihang429-leader';D=R/'results/workflow438-recovery';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==353
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
log='.runtime/context-hygiene/runs/grip438-reconstruction-tests/stdout.log';assert '343 passed' in (R/log).read_text()
# Historical implementation evidence must bind the frozen353source, not a mutable code path.
v=json.loads((D/'DIAGNOSIS353.json').read_text());old=v['evidence'].pop('handler');snap=bind('results/workflow438-recovery/spear436-before-reconstruction.py');assert snap['sha256']==old['sha256']
report=dict(scope='353native implementation source trace, not art',historical_handler=old,verified_snapshot=snap,actual_receipt=v['evidence']['actual'])
(D/'SOURCE_DIAGNOSIS353.json').write_text(json.dumps(report,indent=2));v['evidence']['source_inspection']=bind('results/workflow438-recovery/SOURCE_DIAGNOSIS353.json');(D/'DIAGNOSIS353-reviewed.json').write_text(json.dumps(v,indent=2))
q=dict(status='PASS',guard='SPEAR436_PRESERVATION',definition=GUARD_DEFINITION,handler=bind('src/movie_factory/adapters/blender/nihang_spear436.py'),writer=bind('src/movie_factory/failure_recovery438.py'),checks=dict(actual_matrix_failure_receipt=True,storage_failure_explicit=True,missing_evidence_unknown=True,unknown_not_repair=True,scope_guard=True,retirement_conserved=True,source_provenance=True,bridge_single_use=True,achieved_parent_channels=True,expected_fit_assertion=True),tests=bind(log),limits='343software/retrievalchecks. Native actual target reproduction, grasp anatomy and AV still required.')
(D/'GUARD_QUALIFICATION.json').write_text(json.dumps(q,indent=2));p=D/'HANDLER_REVIEW.md';p.write_text(p.read_text()+'''\n\n354representation repair: bake local channels in parent-before-child order against\nachieved reconstructed parent matrices, preserving every desired matrix. Source\n353fit-vector assertion is bounded and cannot alter the numeric search. Source,\nseed, algorithm, original1e-5guard and all frozen regions unchanged.343tests pass,\nincluding a parent-reconstruction discriminator and closed expected-fit fields.\nActual native guard then skin/thumb/arm images still veto this hypothesis.\n''')
b=copy.deepcopy(json.loads((O/'c353-brief.json').read_text()));scope=fr.scope_digest(b);changed=[]
for k,v in b['source_bindings'].items():
 if v['path']==b['knowledge_task']:continue
 h=pk.file_hash(R/v['path'])
 if h!=v['sha256']:changed.append(v['path']);b['source_bindings'][k]=bind(v['path'])
allowed={'src/movie_factory/adapters/blender/nihang_spear436.py','tests/test_spear436.py','results/workflow438-recovery/GUARD_QUALIFICATION.json','results/workflow438-recovery/HANDLER_REVIEW.md'};assert set(changed)<=allowed,changed
newpaths=['results/workflow438-recovery/DIAGNOSIS353-reviewed.json','results/workflow438-recovery/SOURCE_DIAGNOSIS353.json','.runtime/factory-native/leader429-c353-target438/failure-receipt438.json','.runtime/factory-native/leader429-c353-target438/skin436-checkpoint.json']
for p in newpaths:b['source_bindings'][p]=bind(p)
b['strategy']='Preserve exact353fit vector and requested matrices; reconstruct local channels against achieved parents. Original1e-5guard, frozen targets and actual grip/support images veto.'
b['early_proof']='Assert identical353fit; measure actual thumb/pose, frozen/pole and horse guards. Reject before images on any miss; then inspect skin/thumb/support phases.'
b['work_unit'].update(id='grip438-HL2b-c354',phase='same_target_representation_repair');b['work_unit']['causal_experiment'].update(hypothesis='Achieved-parent reconstruction removes propagated channel error without changing requested pose.',discriminator=b['early_proof']);
for x in b['expert_plan']['realizations'].values():x.update(method=b['strategy'],early_proof=b['early_proof'])
steps=copy.deepcopy(json.loads((O/'c353-steps.json').read_text()));ops=b['production_contract397']['operations'];fit=json.loads((R/newpaths[-1]).read_text())['vector']
for step,op in zip(steps,ops):
 r=pk.read_json(R,step['native_recipe']['path'])
 if step['id']=='target438':r['edits'][0]['expected_fit']=fit;validate(r)
 path=f"results/nihang429-leader/c354-{step['id']}-recipe.json";(R/path).write_text(json.dumps(r,indent=2));binding=bind(path);step['native_recipe']=binding;op['recipe']=binding;b['source_bindings'][path]=binding
current={x['native_recipe']['path'] for x in steps}
for k,v in list(b['source_bindings'].items()):
 if '-recipe.json' in v['path'] and v['path'] not in current:del b['source_bindings'][k]
policy=b['production_contract397']['failure_policy438'];policy.update(purpose='implementation_repair',diagnosis=bind('results/workflow438-recovery/DIAGNOSIS353-reviewed.json'),guards=[dict(id=q['guard'],definition=q['definition'],handler=q['handler'],writer=q['writer'],qualification=bind('results/workflow438-recovery/GUARD_QUALIFICATION.json'))]);policy['action']=dict(origin='leader429-c353-target438',purpose='implementation_repair',scope_digest=scope,question='Reproduce unchanged353requested matrices using achieved-parent local reconstruction with exact-fit assertion.',evidence=bind(newpaths[1]),origin_brief=bind('results/nihang429-leader/c353-brief.json'));assert fr.scope_digest(b)==scope
kt=pk.read_json(R,b['knowledge_task'])
for p in kt['inputs']:
 h=pk.file_hash(R/p)
 if h!=kt['inputs'][p]:assert p in changed,p
 kt['inputs'][p]=h
for p in newpaths:kt['inputs'][p]=pk.file_hash(R/p)
kt['id']='grip438-c354';(O/'knowledge-task.json').write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];(O/'knowledge-packet.json').write_text(json.dumps(packet,indent=2));b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][b['knowledge_task']]=bind(b['knowledge_task']);src=copy.deepcopy(s['direction']['context_sources']);next(x for x in src if x['id']=='controls')['binding']=bind(b['knowledge_task'])
for x in src:
 matches=[v for v in b['source_bindings'].values() if v['path']==x['binding']['path']]
 if matches:x['binding']=matches[0]
def refresh(value):
 if isinstance(value,dict):
  if set(value)=={'path','sha256'} and value['path'] in changed:return bind(value['path'])
  return {k:refresh(v) for k,v in value.items()}
 if isinstance(value,list):return [refresh(v) for v in value]
 return value
b=refresh(b)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/'c354-brief.json').write_text(json.dumps(b,indent=2));(O/'c354-steps.json').write_text(json.dumps(steps,indent=2))
C.revise(T,b,bind('results/workflow438-recovery/DIRECTOR.md'),'353actual evidence identifies thumb channel reproduction failure; frozen/pole0and horse exact. Apply reviewed same-target reconstruction hypothesis with exact353fit assertion and unchanged1e-5guard, then actual pictures; original355ceiling.', 'director438-grip354',grounding=dict(context_sources=src,reason='Reviewed implementation/qualification bytes and actual353diagnostic evidence; every original authority/status/reference preserved.',evidence=dict(authority=bind('results/workflow438-recovery/DIRECTOR.md'),diagnosis=bind('results/workflow438-recovery/DIAGNOSIS353-reviewed.json'),handler=bind('results/workflow438-recovery/HANDLER_REVIEW.md'))))
sc=b['production_contract397']['scope']
with C.connect() as con:g=gov.snapshot(con);p=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in p['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),'director438-grip354-investment')
print('354same-target representation repair prepared; no relaxed guards or hidden fitting variant.')
