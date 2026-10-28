"""Close the fixed diagnostic without conferring an artistic pass or new cycle."""
from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance'
bind=lambda q:{'path':q,'sha256':p.file_hash(r/q)}
ev={k:bind(v) for k,v in dict(diagnosis='results/horse409/DIAGNOSIS.md',measurements='results/horse409/MATCHED_MEASUREMENTS.json',fourcells='results/horse409/matched-four-controls.png',sources='results/horse409/EVIDENCE.json').items()}
with c.connect() as con:rs=rt.snapshot(con,t)
pending={k:v for k,v in rs['interventions'].items() if v['effect_required'] and 'result' not in v}
if pending:
 c.retrospective(t,'outcome',dict(role='diagnostic',attempt='270-completed-fourcase-diagnostic',observations=[dict(requirement=v['key'],status='NOT_TESTED',observation='Four controlled shape/pose datasets exported and explained; no repair or new continuous-form qualification attempted. Existing artistic blocker remains.') for v in pending.values()],evidence=ev),'horse409-final-diagnostic-outcome')
 for ident,v in pending.items():
  c.retrospective(t,'evaluate',dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event='horse409-final-diagnostic-outcome',result='inconclusive',observation='Diagnostic explanatory goal achieved, but no positive evidence for the tracked production-form feature; do not credit anatomy progress.',evidence=ev)),'horse409-final-effect-'+v['key'])
# The authorizing request was diagnosis only. Explicitly terminate native admission
# at its actual unchanged ceiling; no candidate or acceptance is invented.
s=c.state(t);c.revise(t,s['brief'],bind('results/horse409/APPROVAL.md'),'Approved409diagnostic is complete: four cells verified, source/rig/weights restored. No repair authorized, no form or AV pass. Retired production methods remain blocked; next method requires a material scoped decision.','horse409-diagnostic-complete')
s=c.state(t)
assert s['cycle']==s['max_corrections']==270 and s['stage']=='REPLAN_REQUIRED'
q=c.routing('horse409-diagnostic');c.create('horse409-report','engineering',q['request']['authority'],'horse409-report-create',admission='horse409-diagnostic')
c.complete_lightweight('horse409-report',dict(offline_only=True,verification='Read-only analysis of exact locally exported409controls; source restoration and invariants verified. Requested failed-asset audit only, no production-ready media or artistic pass.',artifacts=ev),'horse409-report-complete')
record=dict(task=t,cycle=s['cycle'],max_corrections=s['max_corrections'],stage=s['stage'],technical_recoveries=s['technical_recoveries'],diagnostic='COMPLETE',production_art='NOT_ACCEPTED',new_spend=0,aws='PARKED',new_artistic_variants=0,final_native_exports=2,failed_owner_preflight_retained=True,knowledge_gate=bind('.runtime/knowledge-pilot213/horse409-final-gate.json'))
(r/'results/horse409/CLOSURE.json').write_text(json.dumps(record,indent=2)+'\n');print(record)
