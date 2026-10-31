"""Source-bound codec reconciliation; original charged planning failures retained."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
R=Path.cwd();O=R/'results/nihang429-leader';D=R/'results/workflow438-recovery';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==352
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
b=copy.deepcopy(json.loads((O/'c352-brief.json').read_text()));kt=pk.read_json(R,b['knowledge_task']);changed=[]
for k,v in b['source_bindings'].items():
 if v['path']==b['knowledge_task']:continue
 h=pk.file_hash(R/v['path'])
 if h!=v['sha256']:changed.append(v['path']);b['source_bindings'][k]=bind(v['path'])
assert set(changed)<={'src/movie_factory/production_contracts.py'},changed
for p in kt['inputs']:
 h=pk.file_hash(R/p)
 if h!=kt['inputs'][p]:assert p in changed,p
 kt['inputs'][p]=h
kt['id']='grip438-c353';(O/'knowledge-task.json').write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];(O/'knowledge-packet.json').write_text(json.dumps(packet,indent=2));b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][b['knowledge_task']]=bind(b['knowledge_task']);src=copy.deepcopy(s['direction']['context_sources']);next(x for x in src if x['id']=='controls')['binding']=bind(b['knowledge_task'])
for x in src:
 matches=[v for v in b['source_bindings'].values() if v['path']==x['binding']['path']]
 if matches:x['binding']=matches[0]
b['work_unit']['id']='grip438-HL2b-c353';b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');assert fr.scope_digest(b)==fr.scope_digest(json.loads((O/'c350-brief.json').read_text()))
(O/'c353-brief.json').write_text(json.dumps(b,indent=2));(O/'c353-steps.json').write_bytes((O/'c352-steps.json').read_bytes())
C.revise(T,b,bind('results/workflow438-recovery/DIRECTOR.md'),'351/352packet-only failures retained. Reviewed lossless codec shares text only when metadata is smaller;633?actual63030byte probe and exact field restoration pass within unchanged65536cap. No omitted source/criteria, no changed native recipe/objective or cycle refund.', 'director438-grip353',grounding=dict(context_sources=src,reason='Only reviewed production_contracts lossless codec bytes changed. All actual source statuses/scopes/statements and guard/target preserved.',evidence=dict(authority=bind('results/workflow438-recovery/DIRECTOR.md'),codec=bind('results/workflow438-recovery/codec-roundtrip.json'))))
sc=b['production_contract397']['scope'];ops=b['production_contract397']['operations']
with C.connect() as con:g=gov.snapshot(con);p=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in p['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),'director438-grip353-investment')
print('353fresh codec/source reconciliation prepared; all prior failures charged, no target/guard/recipe change.')
