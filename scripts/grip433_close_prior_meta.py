"""Audited factual closure of missing342meta observations, no native/quality authority."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();D=R/'results/nihang431-grip';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');old=json.loads((R/'results/nihang429-leader/c342-brief.json').read_text());old_digest=pk.digest(old)
evidence={k:dict(path=p,sha256=pk.file_hash(R/p)) for k,p in {'actual_failure':'results/nihang431-grip/R_pose_A-342-review.json','findings':'results/nihang431-grip/BILATERAL_FINDINGS.md','old_brief':'results/nihang429-leader/c342-brief.json'}.items()}
with c.connect() as con:v=rt.snapshot(con,T)
assert any(x['plan']==old_digest and x['event']=='native-review:leader429-c342-R_pose_A' for x in v['outcomes'])
assert all(v['interventions']['leader429-c342-'+k+'-response-admit']['plan']==old_digest for k in ['__allowance__','__requirements__'])
data=dict(role='technical',attempt='historical342-missing-meta',observations=[dict(requirement=k,status='NOT_TESTED',observation='Actual342source controls produced diagnoses, not a corrected grip or whole-actor result. Allocation preserved but efficacy unmeasured; no artistic credit or new authority.') for k in ['__allowance__','__requirements__']],evidence=evidence)
def apply(con):
 state=c._state(con,T);assert state['cycle']==345
 scoped=copy.deepcopy(state);scoped['brief']=old
 rt.outcome(con,scoped,'grip433-historical342-meta:observation',data)
 return state
c._change(T,'grip433-historical342-meta','historical_fact_reconciliation',dict(data,old_plan=old_digest),apply)
for key,outcome in [('__allowance__','grip433-historical342-meta:observation'),('__requirements__','grip433-historical342-meta:observation'),('director_av','native-review:leader429-c342-L_pose_edge')]:
 c.retrospective(T,'evaluate',dict(key=key,evaluation=dict(admission_event='leader429-c342-'+key+'-response-admit',outcome_event=outcome,result='inconclusive',observation='342was a technical diagnostic only; no repaired anatomy or AV was produced. Old scope closed honestly as unmeasured, no successful artist credit.',evidence=evidence)),'grip433-close342-'+key)
(D/'HISTORICAL_META_RECONCILIATION.md').write_text('342omitted meta observations before343planning. Verified exact342brief digest and actual native-review event, appended scoped technical NOT_TESTED observations for allocation and requirements using canonical retrospective event function. Three unresolved342trials evaluated inconclusive, never promoted to artistic progress. No edits/limits reset/new native authority.\n')
print('342unmeasured trials closed; original counts preserved')
