from pathlib import Path
import json,sys
from movie_factory import production_workflow as w,production_governance as g,production_knowledge as p,retrospective as rt
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');n=s['cycle'];o=r/f'results/horse416/c{n}';note=sys.argv[1];q=o/'NUMERIC_REJECTION.md';q.write_text('# Rejected before native work\n\n'+note+'\nNo native output or artistic progress claimed. Exact candidate and numeric controls retained.\n');ev=dict(finding=dict(path=str(q.relative_to(r)),sha256=p.file_hash(q)),proposal=dict(path=f'results/horse417/proposal{n}.json',sha256=p.file_hash(r/f'results/horse417/proposal{n}.json')))
with c.transaction() as con:g.finish_cycle(con,s,'FAIL',f'horse417-c{n}-numeric-fail')
with c.connect() as con:rs=rt.snapshot(con,s['task'])
pending={k:x for k,x in rs['interventions'].items() if x['effect_required'] and 'result' not in x}
if pending:
 event=f'horse417-c{n}-numeric-outcome';c.retrospective(s['task'],'outcome',dict(role='diagnostic',attempt=event,observations=[dict(requirement=x['key'],status='FAIL' if x['key'] in ['form','nano336_form'] else 'NOT_TESTED',observation=note) for x in pending.values()],evidence=ev),event)
 for k,x in pending.items():c.retrospective(s['task'],'evaluate',dict(key=x['key'],evaluation=dict(admission_event=k,outcome_event=event,result='ineffective' if x['key'] in ['form','nano336_form'] else 'inconclusive',observation=note,evidence=ev)),f'horse417-c{n}-numeric-effect-'+x['key'])
print('Closed numeric failure',n)
