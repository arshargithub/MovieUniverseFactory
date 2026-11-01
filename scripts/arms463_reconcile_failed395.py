"""Preserve true failed395 effects before continuing396; no native authority."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();D=R/'results/workflow463-outcome-review';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==396
with C.connect() as con:r=rt.snapshot(con,T)
old=copy.deepcopy(s);old['brief']=json.loads((D/'c395-brief.json').read_text());old['cycle']=395
trials={i:x for i,x in r['interventions'].items() if x['plan']==pk.digest(old['brief']) and 'result' not in x};assert trials
p=R/'.runtime/factory-native/leader463-c395-author463/worker-status.json';evidence=dict(worker=dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p)));note='Actual395worker failed NameError before producing a candidate. No pose/geography art test occurred. Native failure charged; stale395retro is evaluated inconclusive before396retry, never effective.';eid='arms463-c395-missing-effects-reconciled';obs=[dict(requirement=k,status='NOT_TESTED',observation=note) for k in {x['key'] for x in trials.values()}]
with C.transaction() as con:rt.outcome(con,old,eid,dict(role='diagnostic',attempt='arms463-c395-source-dispatch-failure',observations=obs,evidence=evidence))
for i,x in trials.items():C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='inconclusive',observation=note,evidence=evidence)),eid+'-'+x['key'])
print('Reconciled',list(trials),'inconclusive, not passed')
