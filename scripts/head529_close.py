"""Actual scoped retrospective closure; no invented anatomical progress."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');N=int(sys.argv[1]);note_path=sys.argv[2];E=R/f'results/head529/c{N}'
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));s=C.state(T);assert s['cycle']==N
 note=(R/note_path).read_text();ev=dict(observation=bind(note_path),authority=bind('results/head529/DIRECTOR529.md'))
 for label in ['before','after']:
  q=E/f'effect-{label}.json';t=json.dumps(dict(head_facing529=False,meaning='No qualified complete head-facing result; pending/failed scoped proof, not a claim that numerical facing did not change.',observation=ev['observation']),indent=2)+'\n'
  if q.exists():assert q.read_text()==t
  else:q.write_text(t)
  ev[label]=bind(str(q.relative_to(R)))
 with C.connect() as con:pending={i:x for i,x in rt.snapshot(con,T)['interventions'].items() if i.startswith(f'head529-{N}-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt=f'head529-{N}-diagnostic',role='diagnostic',origin='actual_native_and_scoped_observations',observations=[dict(requirement=x['key'],status='NOT_TESTED',observation=note) for x in pending.values()],evidence=ev),f'head529-{N}-result')
 for ident,x in pending.items():
  b=s['brief'];v=dict(result='inconclusive',admission_event=ident,outcome_event=f'head529-{N}-result',observation=note,evidence=ev,quality511=dict(signal='head_facing529',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis=b['work_unit']['causal_experiment']['hypothesis'],prediction=b['early_proof'],counterfactual=b['work_unit']['causal_experiment']['failure_prediction'],signal='head_facing529',before=dict(evidence=ev['before'],selector=['head_facing529'],observed=False),after=dict(evidence=ev['after'],selector=['head_facing529'],observed=False)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=v),ident+'-effect')
 print('Closed',len(pending),'technical/scoped effects without an artistic result.')
