"""Last original slot: focused grasp proof, preserved complete deferred history."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
R=Path.cwd();O=R/'results/nihang429-leader';D=R/'results/workflow438-recovery';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==354
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
b=copy.deepcopy(json.loads((O/'c354-brief.json').read_text()));scope=fr.scope_digest(b);sc=b['production_contract397']['scope'];archive=dict(scope=copy.deepcopy(sc),unit=copy.deepcopy(b['work_unit']['scope_decision']),status='Retained complete historical/future graph, not active proof or new allowance')
(D/'DEFERRED_GRAPH354.json').write_text(json.dumps(archive,indent=2));sc['children']=[x for x in sc['children'] if x['id'] in {'HL2b','HR','M3'}];next(x for x in sc['children'] if x['id']=='M3')['depends_on']=['HR'];sc['evidence']['complete_deferred_graph']=bind('results/workflow438-recovery/DEFERRED_GRAPH354.json')
b['source_bindings']['results/workflow438-recovery/DEFERRED_GRAPH354.json']=bind('results/workflow438-recovery/DEFERRED_GRAPH354.json')
u=b['work_unit'];u['id']='grip438-HL2b-c355';u['scope_decision']['considered_outcomes']=[dict(id='HL2b',disposition='current',criterion='Natural supported spear grasp with actual target reproduction and contact.',reason='One current perceptual outcome.'),dict(id='HR',disposition='deferred',criterion='Natural rein grasp.',reason='Independent opposite hand next.'),dict(id='M3',disposition='deferred',criterion='Integrated body response.',reason='Consumes both qualified grasps; later A/F/Igraph retained in428source.')]
u['scope_challenge'].update(observation='Current anatomy/support goal is HL2b, not old Entry0ownership. Rejected/past and distant appearance/flag/integration operations remain source-bound deferred history, not active requirements for this grasp.',counterexample='Focusing the graph cannot discard a current interface failure or reset effort; all old charged failures and positive/negative references remain.')
changed=[]
for k,v in b['source_bindings'].items():
 if v['path']==b['knowledge_task']:continue
 h=pk.file_hash(R/v['path'])
 if h!=v['sha256']:changed.append(v['path']);b['source_bindings'][k]=bind(v['path'])
assert set(changed)<={'src/movie_factory/production_contracts.py'},changed
kt=pk.read_json(R,b['knowledge_task'])
for p in kt['inputs']:
 h=pk.file_hash(R/p)
 if h!=kt['inputs'][p]:assert p in changed,p
 kt['inputs'][p]=h
kt['id']='grip438-c355';kt['inputs']['results/workflow438-recovery/DEFERRED_GRAPH354.json']=pk.file_hash(D/'DEFERRED_GRAPH354.json');(O/'knowledge-task.json').write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];(O/'knowledge-packet.json').write_text(json.dumps(packet,indent=2));b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][b['knowledge_task']]=bind(b['knowledge_task']);src=copy.deepcopy(s['direction']['context_sources']);next(x for x in src if x['id']=='controls')['binding']=bind(b['knowledge_task'])
for x in src:
 matches=[v for v in b['source_bindings'].values() if v['path']==x['binding']['path']]
 if matches:x['binding']=matches[0]
assert fr.scope_digest(b)==scope;b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/'c355-brief.json').write_text(json.dumps(b,indent=2));(O/'c355-steps.json').write_bytes((O/'c354-steps.json').read_bytes())
C.revise(T,b,bind('results/workflow438-recovery/DIRECTOR.md'),'354packet-only failure retained. Focus active causal graph on currentHL2b/nextHR/M3; archive full deferred graph. Source/reference/criteria/target unchanged, pure binding transport lossless, original355ceiling.', 'director438-grip355',grounding=dict(context_sources=src,reason='Current-unit scope challenge exposed stale Entry0current label and fifteen-unit baggage. Preserve complete deferred/source history, repair active causal graph and reviewed lossless transport only.',evidence=dict(authority=bind('results/workflow438-recovery/DIRECTOR.md'),preflight=bind('results/workflow438-recovery/focused-scope-preflight355.json'),archive=bind('results/workflow438-recovery/DEFERRED_GRAPH354.json'))))
ops=b['production_contract397']['operations']
with C.connect() as con:g=gov.snapshot(con);p=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in p['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),'director438-grip355-investment')
print('355focused graph and same-target repair ready; all original charged failures/deferred work preserved.')
