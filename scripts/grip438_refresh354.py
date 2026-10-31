"""Correct unreserved354draft evidence versions; never replay a started cycle."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,production_governance as gov
R=Path.cwd();O=R/'results/nihang429-leader';D=R/'results/workflow438-recovery';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==354 and not s['planning_artifacts']
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
b=json.loads((O/'c354-brief.json').read_text());kt=pk.read_json(R,b['knowledge_task']);changes=[]
for k,v in b['source_bindings'].items():
 if v['path']==b['knowledge_task']:continue
 h=pk.file_hash(R/v['path'])
 if h!=v['sha256']:changes.append(v['path']);b['source_bindings'][k]=bind(v['path'])
allowed={'src/movie_factory/production_workflow.py','tests/test_failure_recovery438.py','results/workflow438-recovery/GUARD_QUALIFICATION.json','results/workflow438-recovery/HANDLER_REVIEW.md'};assert set(changes)<=allowed,changes
newpaths=['results/workflow438-recovery/GUARD_QUALIFICATION354.json','results/workflow438-recovery/HANDLER_REVIEW354.md','results/workflow438-recovery/IMMUTABLE_EVIDENCE_REPAIR.json']
for p in newpaths:b['source_bindings'][p]=bind(p)
b['production_contract397']['failure_policy438']['guards'][0]['qualification']=bind(newpaths[0])
for p in kt['inputs']:
 h=pk.file_hash(R/p)
 if h!=kt['inputs'][p]:assert p in changes,p
 kt['inputs'][p]=h
for p in newpaths:kt['inputs'][p]=pk.file_hash(R/p)
kt['id']='grip438-c354-versioned';(O/'knowledge-task.json').write_text(json.dumps(kt,indent=2));p=pk.task_packet(R,kt);assert p['dispatch_ready'],p['blockers'];(O/'knowledge-packet.json').write_text(json.dumps(p,indent=2));b['knowledge_digest']=p['packet_digest'];b['source_bindings'][b['knowledge_task']]=bind(b['knowledge_task'])
def refresh(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'} and v['path'] in changes:return bind(v['path'])
  return {k:refresh(x) for k,x in v.items()}
 if isinstance(v,list):return [refresh(x) for x in v]
 return v
b=refresh(b);b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/'c354-brief.json').write_text(json.dumps(b,indent=2));src=s['direction']['context_sources']
for x in src:
 matches=[v for v in b['source_bindings'].values() if v['path']==x['binding']['path']]
 if matches:x['binding']=matches[0]
C.refresh_unstarted_bindings438(T,b,src,bind('results/workflow438-recovery/DIRECTOR.md'),dict(versioning=bind(newpaths[2]),qualification=bind(newpaths[0])),'director438-unreserved354-binding-refresh-'+str(len(s.get('unstarted_binding_repairs438',[]))+1))
sc=b['production_contract397']['scope'];ops=b['production_contract397']['operations']
with C.connect() as con:g=gov.snapshot(con);p=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in p['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),'director438-grip354-versioned-investment')
print('Unreserved354draft corrected. No cycle/refund/recovery-count change; old immutable evidence restored.')
