from pathlib import Path
import sys,json
from movie_factory import production_workflow as w,production_governance as g,production_knowledge as p,retrospective as rt
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);n=s['cycle'];o=r/f'results/horse416/c{n}';note=sys.argv[1];(o/'FORM_REJECTION.md').write_text('# Actualtarget rejection\n\n'+note+'\nNo retainedpose-form or continuousmotionproof. Retain failedcandidate and originalgrant/history.\n');ev={k:dict(path=str((o/f).relative_to(r)),sha256=p.file_hash(o/f)) for k,f in [('decision','FORM_REJECTION.md'),('comparison','target-comparison.jpg'),('window','side-window.jpg')]}
with c.transaction() as con:g.finish_cycle(con,s,'FAIL',f'horse416-c{n}-actualform')
with c.connect() as con:rs=rt.snapshot(con,t)
a={k:v for k,v in rs['interventions'].items() if v['effect_required'] and 'result' not in v}
if a:
 event=f'horse416-c{n}-outcome';c.retrospective(t,'outcome',dict(role='production',attempt=event,observations=[dict(requirement=v['key'],status='FAIL' if v['key'] in ['form','posed_form','nano336_form'] else 'PASS' if v['key'] in ['preservation','__worker__'] else 'NOT_TESTED',observation=note) for v in a.values()],evidence=ev),event)
 for ident,v in a.items():c.retrospective(t,'evaluate',dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event=event,result='ineffective' if v['key'] in ['form','posed_form','nano336_form'] else 'effective' if v['key'] in ['preservation','__worker__'] else 'inconclusive',observation=note,evidence=ev)),f'horse416-c{n}-effect-'+v['key'])
print('closed',n,'no artpass')
