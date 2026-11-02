"""Existing explicit revise API: review-consumer rebase, no reserved/native cycle."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep
R=Path.cwd();D=R/'results/arms466-rein-response';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==408
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);allowed={'src/movie_factory/production_workflow.py','src/movie_factory/outcome_review463.py'};changed=[]
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:
  assert v['path'] in allowed,v['path'];b['source_bindings'][k]=bind(R/v['path']);changed.append(v['path'])
assert set(changed)==allowed
kt=pk.read_json(R,b['knowledge_task']);kt=copy.deepcopy(kt);kt.update(id='rein466-409-unreserved-review-rebase',pending_review='408phase AV judgment required before further construction.')
for p in allowed:kt['inputs'][p]=pk.file_hash(R/p)
kpath=D/'c409-knowledge-task.json';write(kpath,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write(D/'c409-knowledge-packet.json',packet)
b.update(knowledge_task=str(kpath.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kpath.relative_to(R))]=bind(kpath)
next(x for x in src if x['id']=='controls')['binding']=bind(kpath)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write(D/'c409-unreserved-rebased-brief.json',b)
reason='Reviewed42-line phase-review consumer integration and122structural tests. Existing explicit rebase preserves408native evidence, failed history, original outcome manifest and all limits.409is an unreserved planning draft only; no new native/cycle reservation before the pending408Director motion judgment.'
r=C.revise(T,b,bind(D/'DIRECTOR.md'),reason,'rein466-review-consumer-rebase409',grounding=dict(context_sources=src,reason=reason,evidence=dict(review=bind(D/'PHASE_REVIEW_INTEGRATION.md'),queue=bind(D/'PHASE_AV_QUEUE_V2.json'),tests=bind(R/'.runtime/context-hygiene/runs/rein466-final-regression/receipt.json'))))
# Source/engine freshness is explicitly checked without authorizing construction.
C._fresh(C.state(T));g=C.governance_status(T);assert g['remaining']==6
write(D/'REVIEW_CONSUMER_REBASE.json',dict(stage=r['stage'],cycle=r['cycle'],reserved=False,remaining=g['remaining'],changed_consumers=changed,pending_queue=bind(D/'PHASE_AV_QUEUE_V2.json'),reason=reason))
print('409unreserved planning draft; six remaining slots unchanged; engine/source freshness verified.')
