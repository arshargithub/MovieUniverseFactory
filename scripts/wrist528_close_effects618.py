"""Close actual618technical trials inconclusively; retain pending artistic judgment."""
import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/wrist528';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 def bind(q):return dict(path=q,sha256=p.file_hash(R/q))
 s=C.state(T);brief=p.read_json(R,'results/wrist528/brief618.json')
 for label in ['before','after']:
  q=D/f'618-effect-{label}.json';text=json.dumps(dict(reference_body_frame527=False,meaning='No qualified artistic/reference-motion acceptance; technical evidence capture only. False is not an assertion of visible regression.',observation=bind('results/wrist528/OBSERVATIONS618.md')),indent=2)+'\n'
  if q.exists():assert q.read_text()==text
  else:q.write_text(text)
 ev=dict(observation=bind('results/wrist528/OBSERVATIONS618.md'),authority=bind('results/standing528/DIRECTOR528.md'),before=bind('results/wrist528/618-effect-before.json'),after=bind('results/wrist528/618-effect-after.json'))
 with C.connect() as con:pending={i:x for i,x in rt.snapshot(con,T)['interventions'].items() if i.startswith('wrist528-618-') and 'result' not in x}
 for ident,x in pending.items():
  note='618completed actual before/current captures and portrait evidence. Literal stage_reference profiles remain missing; no qualified artistic or full-speed judgment. Technical trial is inconclusive, not an effective anatomical method or production pass.'
  data=dict(result='inconclusive',admission_event=ident,outcome_event='wrist528-618-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis=brief['work_unit']['causal_experiment']['hypothesis'],prediction=brief['early_proof'],counterfactual=brief['work_unit']['causal_experiment']['failure_prediction'],signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=data),ident+'-effect-corrected')
 print('Closed',len(pending),'618technical trial effects; no art progress or history reset.')
