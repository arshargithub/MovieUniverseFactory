from pathlib import Path
import json,sys
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt,production_governance as g
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);prefix=f'horse412-c{s["cycle"]}';o=r/f'results/horse412/c{s["cycle"]}';note=sys.argv[1];ev={k:dict(path=str((o/n).relative_to(r)),sha256=p.file_hash(o/n)) for k,n in [('surface','surface-checks.json'),('side','side-336-338-comparison.jpg'),('front','front-review.jpg')]}
(o/'FORM_REJECTION.md').write_text('# Actualwindow rejection\n\n'+note+'\n\nZero/response/scope and actualnativeoutput passed technically, no anatomy or fullmotion pass. Retain failures, same originaltask/grant.\n')
with c.transaction() as con:g.finish_cycle(con,s,'FAIL',prefix+'-actualform')
with c.connect() as con:rs=rt.snapshot(con,t)
a={k:v for k,v in rs['interventions'].items() if v['effect_required'] and 'result' not in v}
if a:
 c.retrospective(t,'outcome',dict(role='production',attempt=prefix+'-actual-form',observations=[dict(requirement=v['key'],status='FAIL' if v['key'] in ['posed_form','form'] else 'NOT_TESTED',observation=note) for v in a.values()],evidence=ev),prefix+'-actual-form')
 for ident,v in a.items():
  c.retrospective(t,'evaluate',dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event=prefix+'-actual-form',result='ineffective' if v['key'] in ['posed_form','form'] else 'inconclusive',observation=note,evidence=ev)),prefix+'-effect-'+v['key'])
print('ActualformFAIL retained; no frontier advance')
