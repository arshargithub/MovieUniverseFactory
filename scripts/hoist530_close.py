"""Actual scoped retrospective closure; no invented anatomical progress."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');N=int(sys.argv[1]);note_path=sys.argv[2];tag=('-'+sys.argv[3]) if len(sys.argv)>3 else '';E=R/f'results/hoist530/c{N}'
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));s=C.state(T);assert s['cycle']==N
 note=(R/note_path).read_text();ev=dict(observation=bind(note_path),authority=bind('results/hoist530/DIRECTOR530.md'))
 for label in ['before','after']:
  q=E/f'effect{tag}-signal-{label}.json';t=json.dumps(dict(hoist_pose530=False,meaning='No qualified complete hoist result; pending/failed scoped proof, not a claim that numerical facing did not change.',observation=ev['observation']),indent=2)+'\n'
  if q.exists():assert q.read_text()==t
  else:q.write_text(t)
  ev[label]=bind(str(q.relative_to(R)))
 with C.connect() as con:pending={i:x for i,x in rt.snapshot(con,T)['interventions'].items() if i.startswith(f'hoist530-{N}-') and 'result' not in x}
 attempt=f'hoist530-{N}{tag}-diagnostic';outcome_id=f'hoist530-{N}{tag}-result-signal'
 with C.connect() as con:
  row=con.execute('SELECT record FROM retrospective_events WHERE task=? AND event_id=?',(T,outcome_id)).fetchone()
 if row and json.loads(row[0])['data']['attempt']!=attempt:outcome_id+='-identity'
 with C.connect() as con:
  row=con.execute('SELECT record FROM retrospective_events WHERE task=? AND event_id=?',(T,outcome_id)).fetchone()
 if row:
  old=json.loads(row[0])['data'];assert old['plan']==p.digest(s['brief']) and old['evidence']==ev and old['attempt']==attempt
 else:C.retrospective(T,'outcome',dict(attempt=attempt,role='diagnostic',origin='actual_native_and_scoped_observations',observations=[dict(requirement=x['key'],status='NOT_TESTED',observation=note) for x in pending.values()],evidence=ev),outcome_id)
 for ident,x in pending.items():
  b=s['brief'];v=dict(result='inconclusive',admission_event=ident,outcome_event=outcome_id,observation=note,evidence=ev,quality511=dict(signal='hoist_pose530',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis=b['work_unit']['causal_experiment']['hypothesis'],prediction=b['early_proof'],counterfactual=b['work_unit']['causal_experiment']['failure_prediction'],signal='hoist_pose530',before=dict(evidence=ev['before'],selector=['hoist_pose530'],observed=False),after=dict(evidence=ev['after'],selector=['hoist_pose530'],observed=False)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=v),ident+'-effect')
 print('Closed',len(pending),'technical/scoped effects without an artistic result.')
