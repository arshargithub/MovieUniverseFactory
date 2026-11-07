import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/drop523-initial-side';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 with C.connect() as con:
  old=json.loads(con.execute("SELECT state FROM events WHERE task=? AND json_extract(state,'$.cycle')=573 AND json_extract(state,'$.stage')='EXECUTING' ORDER BY seq DESC LIMIT 1",(T,)).fetchone()[0])['brief'];v=rt.snapshot(con,T)
 path='results/drop523-initial-side/brief573-archived.json';(R/path).write_text(json.dumps(old,indent=2)+'\n')
 ev=dict(failure=bind('results/drop523-initial-side/SOURCE_RECONCILIATION573.json'),authority=bind('results/drop523-initial-side/DIRECTOR523_524.md'))
 C.note_undispatched_historical_plan506(T,bind(path),573,ev,'drop524-unlaunched573')
 signal='results/drop523-initial-side/573-signal.json';(R/signal).write_text(json.dumps(dict(side_drop_source=False,native_reservations=0,reason='Unbound exact native input blocked before native.'))+'\n');witness=bind(signal)
 for ident,x in v['interventions'].items():
  if not ident.startswith('drop524-573-') or 'result'in x:continue
  result=dict(result='inconclusive',admission_event=ident,outcome_event='drop524-unlaunched573:observation',observation='No native result. Explicit read-onlynative source571was omitted from flat input pins; add exact accepted source binding. No quality/effort reset.',evidence=dict(ev,before=witness,after=witness),quality511=dict(signal='side_drop_source',actual='No source readback/candidate; prelaunch rejection retained.',witness=witness),intervention517=dict(category='implementation',hypothesis='Closed read-only phase can dispatch as control.',prediction='Actual source readback returns without source changes.',counterfactual='Wrong class must block before launch; it did.',signal='side_drop_source',before=dict(evidence=witness,selector=['side_drop_source'],observed=False),after=dict(evidence=witness,selector=['side_drop_source'],observed=False)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=result),ident+'-effect')
 print('573prelaunch result reconciled, no PASS or refund.')
