"""Preserve a missing historical allowance observation as NOT_TESTED only.

This mirrors Controller.note_unmeasured_historical_scope's canonical bookkeeping
pattern. No state/counter/proof/pass/native authority can change here.
"""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';P='results/nihang429-leader/c353-brief.json';old=pk.read_json(R,P);source='grip438-353-diagnosis-outcome';eid='grip438-353-allowance-observation'
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
ev=dict(brief=bind(P),actual=bind('.runtime/factory-native/leader429-c353-target438/failure-receipt438.json'))
def observe(con):
 s=C._state(con,T);r=rt.fresh(con,s);trial=r['interventions']['leader429-c353-__allowance__-response-admit'];assert trial['plan']==pk.digest(old) and not trial.get('result')
 actual=next(x for x in rt.events(con,T) if x['id']==source);assert actual['kind']=='outcome' and actual['data']['plan']==pk.digest(old)
 for b in ev.values():wf.rc.binding(R,b)
 historical=copy.deepcopy(s);historical['brief']=old
 rt.outcome(con,historical,eid+':outcome',dict(role='technical',attempt='historical-allowance353',observations=[dict(requirement='__allowance__',status='NOT_TESTED',observation='No separate allowance-effect observation was captured for353. Preserve actual353failure and all original355limits; no new grant, refund or artistic success inferred.')],evidence=ev,historical_source_outcome=source))
 return s
C._change(T,eid,'note_unmeasured_historical_allowance',[ev,source],observe)
C.retrospective(T,'evaluate',dict(key='__allowance__',evaluation=dict(admission_event='leader429-c353-__allowance__-response-admit',outcome_event=eid+':outcome',result='inconclusive',observation='Historical procedural observation was not measured. Keep original cap/charges and admit current355response without claiming353effective.',evidence=ev)),'grip438-close353-allowance')
print('Missing353meta observation retained as NOT_TESTED; original budget/state/proofs unchanged.')
