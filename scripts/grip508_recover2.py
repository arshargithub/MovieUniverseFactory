"""Preserve failed initialization; bind explicit recovery authority into plan."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt,expert_planning as ep
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip508-wrist-alignment';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda q:dict(path=q,sha256=p.file_hash(R/q));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==552 and s['technical_recoveries']==6
 ev=dict(failure=b('results/grip508-wrist-alignment/STARTUP_FAILURE552.json'),authority=b('results/grip508-wrist-alignment/STARTUP_APPROVAL.md'))
 with C.connect() as con:z=rt.snapshot(con,T)
 pending={k:v for k,v in z['interventions'].items() if v['plan']==p.digest(s['brief']) and v['effect_required'] and 'result' not in v};keys=sorted({v['key'] for v in pending.values()});eid='grip508-552-recovery1-unexecuted'
 C.retrospective(T,'outcome',dict(role='technical',attempt='552-recovery-plan-identical-fingerprint',observations=[dict(requirement=k,status='NOT_TESTED',observation='Supported dispatch stopped before reservation because recovery plan omitted new recovery-authority binding and retained original fingerprint. No native retry or artwork occurred; exact recipes unchanged.') for k in keys],evidence=ev),eid)
 for admission,row in pending.items():C.retrospective(T,'evaluate',dict(key=row['key'],evaluation=dict(admission_event=admission,outcome_event=eid,result='inconclusive',observation='No native retry reservation; retain previous startup failure, no art success/refund.',evidence=ev)),'grip508-552-r1-eval-'+row['key'])
 direction=copy.deepcopy(s['direction']);bb=copy.deepcopy(s['brief']);kt=copy.deepcopy(p.read_json(R,bb['knowledge_task']));kp='results/grip508-wrist-alignment/recovery552-knowledge.json';kt['id']='grip508-recovery552'
 for q in ['results/grip508-wrist-alignment/STARTUP_APPROVAL.md','results/grip508-wrist-alignment/STARTUP_FAILURE552.json','results/grip508-wrist-alignment/startup-allowance552.json']:
  kt['inputs'][q]=p.file_hash(R/q);bb['source_bindings'][q]=b(q)
 write('recovery552-knowledge.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];bb.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);bb['source_bindings'][kp]=b(kp);direction.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in direction['context_sources'] if x['id']=='controls')['binding']=b(kp);write('recovery552-brief.json',ep.seal_planner_response(bb))
 C.recover_native_control(T,'grip508-startup552',direction,'Second permitted technical recovery binds explicit startup authority in otherwise identical552plan to distinguish retained failed launch. No new native failure/artistic trial, recipe/source/handler change or counter refund.','grip508-recover552-2',startup_allowance=b('results/grip508-wrist-alignment/startup-allowance552.json'))
 print('Exact552recovery count7; new source-bound plan, same recipes')
