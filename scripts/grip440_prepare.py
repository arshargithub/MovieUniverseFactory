"""Bind Director440's finite stop exception; preserve the existing task/ceiling."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep
R=Path.cwd();D=Path('results/nihang440-grip');O=Path('results/nihang429-leader');T='sikh335-supporting-appearance'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==362 and s['stage']=='BRIEFING'
bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p))
(D/'SCOPE.md').write_text('''# Director440: scoped five-cycle continuation

The Director approved five cycles in response to the exact residual static spear-grip exception. These consume existing authority, at most corrections362–366, not five extra cycles beyond375. Preserve the cumulative feature stop and all failures. The first trial is the already prepared362 cavity widening; fixed source339, handler439, static333, unchanged contact/reconstruction/frozen-scene vetoes. Further exact recipes may be registered only within the remaining five-cycle total after evidence-led review; no automatic renewal or outside method variants.

Success means a credible opposed-thumb, inward grouped-finger spear grasp across contact/palm/dorsal/edge and supported-arm views, not merely numerical clearance. Static success is not motion/leader acceptance. No new resources, spending or model change. Accepted horse/rearing, tail, camera, music and other actor domains remain frozen.

Pending separate arm requirement: the Director observes that the spear-arm elbow is not at90degrees. Remaining Nihang arm work must restore an approximately right-angle elbow bend in the intended gesture, with credible wrist/shoulder and actual shot/reference review. No exact tolerance is invented here. This is recorded, not completed or silently waived by grip qualification.

Review ledger: starts at96charged canonical cycles, first correction362, maximum five newly charged cycles under this approval. Each later exact assignment must subtract all cycles already charged since this start, never reset the five-cycle cap.
''')
proposal=json.loads((R/'results/nihang439-grasp/EXCEPTION_PROPOSAL.json').read_text());a=copy.deepcopy(proposal['assignment']);a.pop('task',None);a.update(limit=5,last_cycle=366,scope='Director440 five-cycle residual static grip exception; first exact362 recipes only. Further evidence-led exact recipes need a new exact assignment against the SAME cumulative five-cycle cap, not new Director permission or renewal. Elbow90degree work remains separate.')
approval=dict(decision='approve_governance_exception',task=T,assignment=a,human_source=bind(D/'DIRECTOR.md'),interpretation=bind(D/'SCOPE.md'))
p=D/'exception362.json';p.write_text(json.dumps(approval,indent=2)+'\n')
C.governance(T,'exception',dict(authority=bind(p),assignment=a),'grip440-exact362-five-total')
b=json.loads((O/'c362-brief.json').read_text());src=copy.deepcopy(s['direction']['context_sources'])
for ident,p in [('director440',D/'DIRECTOR.md'),('scope440',D/'SCOPE.md')]:
 b['source_bindings'][str(p)]=bind(p)
 if ident=='director440':src.append(dict(id=ident,binding=bind(p),lines=[3,3],category='direction',status='adopted',required=True,statement='Five-cycle exact static grasp exception within existing375ceiling; pending separate ninety-degree spear elbow. No grasp pass implies arm/motion acceptance.',scope='Current static grasp continuation and deferred arm interface.'))
kt=pk.read_json(R,b['knowledge_task']);kt['id']='grip440-c362';
for p in [D/'DIRECTOR.md',D/'SCOPE.md']:kt['inputs'][str(p)]=pk.file_hash(R/p)
p=D/'c362-knowledge-task.json';p.write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers']
b['knowledge_task']=str(p);b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/'c362-brief.json').write_text(json.dumps(b,indent=2))
C.refresh_unstarted_bindings438(T,b,src,s['revision_authority'],dict(approval=bind(D/'exception362.json'),scope=bind(D/'SCOPE.md')),'grip440-bind-existing-draft')
(D/'GRANT.json').write_text(json.dumps(dict(task=T,start_spent=96,first_cycle=362,maximum_cycles=5,original_ceiling=375,current_exact_assignment=bind(D/'exception362.json'),pending_elbow='Approximately90degree spear-arm bend; later arm task, not this grip proof.'),indent=2)+'\n')
print('Bound five-cycle total; exact362 recipes admitted for stop exception. Original375 ceiling unchanged. Pending elbow recorded.')
