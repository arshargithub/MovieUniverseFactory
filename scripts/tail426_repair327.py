import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,production_governance as gov
R=Path.cwd();D=R/'results/tail426';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
def bind(p):return dict(path=p,sha256=pk.file_hash(R/p))
# This correction fixes the classification of the already closed no-edit diagnostic.
# No failed worker exists, no replay, no target-form proof is asserted.
kt=pk.read_json(R,b['knowledge_task'])
for p in list(kt['inputs']):kt['inputs'][p]=pk.file_hash(R/p)
for p in ['src/movie_factory/production_contracts.py','src/movie_factory/production_workflow.py']:kt['inputs'][p]=pk.file_hash(R/p)
(D/'knowledge-task.json').write_text(json.dumps(kt,indent=2)+'\n');packet=pk.task_packet(R,kt);(D/'knowledge-packet.json').write_text(json.dumps(packet,indent=2)+'\n');assert packet['dispatch_ready']
b['knowledge_digest']=packet['packet_digest']
for p in list(b['source_bindings']):b['source_bindings'][p]=bind(p)
for p in kt['inputs']:b['source_bindings'][p]=bind(p)
for x in src:x['binding']=bind(x['binding']['path'])
b['work_unit']['id']='tail426-c327'
b['production_contract397']['scope']['prerequisites'].append('Reviewed explicit read-only custom-diagnostic classification;93 regression tests pass.')
b=ep.seal_planner_response(b)
(D/'c327-brief.json').write_text(json.dumps(b,indent=2)+'\n');(D/'c327-steps.json').write_text((D/'c326-steps.json').read_text())
wf.validate_brief(R,b,'production','local_native')
c.revise(T,b,bind('results/tail426/DIRECTOR_FOLLOWUP.md'),'326 native admission correctly blocked broad custom-authoring classification. Handler is inspected read-only; reviewed closed diagnostic classification and93 tests permit ownership inspection without claiming target form. Preserve failed326 admission and finite grant.', 'tail426-c327-classification',grounding=dict(context_sources=src,reason='Only exact no-edit diagnostic and historical unmeasured meta-note transport corrected; no native attempt/candidate was produced in326.',evidence={'tests':bind('results/tail426/transport-tests.log'),'handler':bind('results/tail426/HANDLER_REVIEW.md')}))
with c.connect() as con:j=gov.snapshot(con);pr=gov.task_progress(j,T);old=j['reviews'].get(T,{})
c.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=b['production_contract397']['scope'],effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspect',next_operation_binding=b['production_contract397']['operations'][0]),'tail426-c327-scope')
print('327 prepared, 326 failure retained; no worker rerun')
