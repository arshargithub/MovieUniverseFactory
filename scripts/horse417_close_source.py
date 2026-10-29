from pathlib import Path
import json,sys
from movie_factory import production_workflow as w,production_governance as g,production_knowledge as p,retrospective as rt
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');n=s['cycle'];o=r/f'results/horse416/c{n}';note=sys.argv[1];q=o/'SOURCE_FINDING.md';q.write_text('# Original source diagnostic\n\n'+note+'\n\nNo corrective geometry or artistic/motion pass. Existing source and failure history preserved.\n');ev={'finding':dict(path=str(q.relative_to(r)),sha256=p.file_hash(q))}
with c.transaction() as con:g.finish_cycle(con,s,'UNKNOWN',f'horse417-c{n}-source-only')
with c.connect() as con:rs=rt.snapshot(con,s['task'])
pending={k:v for k,v in rs['interventions'].items() if v['effect_required'] and 'result' not in v}
if pending:
 event=f'horse417-c{n}-diagnostic-outcome';c.retrospective(s['task'],'outcome',dict(role='diagnostic',attempt=event,observations=[dict(requirement=v['key'],status='PASS' if v['key'] in ['preservation','__worker__'] else 'NOT_TESTED',observation=note) for v in pending.values()],evidence=ev),event)
 for ident,v in pending.items():c.retrospective(s['task'],'evaluate',dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event=event,result='effective' if v['key'] in ['preservation','__worker__'] else 'inconclusive',observation='Source-only diagnostic; anatomical improvement not tested. '+note,evidence=ev)),f'horse417-c{n}-effect-'+v['key'])
print('Closedsource',n)
