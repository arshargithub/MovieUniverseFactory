from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);prefix=f'horse412-c{s["cycle"]}';o=r/f'results/horse412/c{s["cycle"]}';ev={k:dict(path=str((o/n).relative_to(r)),sha256=p.file_hash(o/n)) for k,n in [('surface','surface-checks.json'),('pixels','prefix-pixel-check.json'),('comparison','late-frame-comparison.jpg')]}
with c.connect() as con:rs=rt.snapshot(con,t)
a={k:v for k,v in rs['interventions'].items() if v['effect_required'] and 'result' not in v}
if a:
 observations=[dict(requirement=v['key'],status='FAIL' if v['key'] in ['posed_form','form','__worker__'] else 'NOT_TESTED',observation='Actualfirstmanualfield reduceslip visually but addsone339skin crossing; sameplan render also fails selectedstate check because save337andrender339selectedframes disagree. No retainedwindow or formpass.') for v in a.values()]
 c.retrospective(t,'outcome',dict(role='technical',attempt=prefix+'-actual-negative',observations=observations,evidence=ev),prefix+'-actual-negative')
 for ident,v in a.items():
  c.retrospective(t,'evaluate',dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event=prefix+'-actual-negative',result='ineffective' if v['key'] in ['posed_form','form','__worker__'] else 'inconclusive',observation='No passingfirstwindow; actualcrossing and selectedstate failure retained. Zero/scope succeeded but is not anatomyprogress.',evidence=ev)),prefix+'-effect-'+v['key'])
print('Actualnegative retained, no refund/artpass')
