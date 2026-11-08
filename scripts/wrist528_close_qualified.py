"""Same-plan diagnostic/visual closure before revision, without art promotion."""
import sys,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/wrist528';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');N=int(sys.argv[1]);note_path=sys.argv[2]
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));s=C.state(T);assert s['cycle']==N and s['stage']=='EXECUTING'
 note=(R/note_path).read_text();ev=dict(observation=bind(note_path),authority=bind('results/standing528/DIRECTOR528.md'))
 if N==603:ev.update(readback=bind('.runtime/factory-native/wrist528-c603-inspectWrist/wrist528-inspection.json'),raw=bind('.runtime/factory-native/wrist528-c603-inspectWrist/wrist528-readback.npz'))
 for label in ['before','after']:
  f=D/f'{N}-{label}.json'
  if not f.exists():f.write_text(json.dumps(dict(visible_ready=False,observation=note,evidence=ev))+'\n')
 ev.update(before=bind(f'results/wrist528/{N}-before.json'),after=bind(f'results/wrist528/{N}-after.json'))
 with C.connect() as con:pending={i:x for i,x in rt.snapshot(con,T)['interventions'].items() if i.startswith(f'wrist528-{N}-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt=f'wrist528-{N}-diagnostic',role='diagnostic',origin='actual_source_and_internal_evidence',observations=[dict(requirement=x['key'],status='NOT_TESTED',observation=note) for x in pending.values()],evidence=ev),f'wrist528-{N}-result')
 for label in ['before','after']:
  f=D/f'{N}-{label}-unqualified.json';f.write_text(json.dumps(dict(reference_body_frame527=False,observation='No qualified visual readiness from this diagnostic. '+note))+'\n')
 qualified_before=bind(f'results/wrist528/{N}-before-unqualified.json');qualified_after=bind(f'results/wrist528/{N}-after-unqualified.json')
 ev.update(qualified_before=qualified_before,qualified_after=qualified_after)
 for ident,x in pending.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='inconclusive',admission_event=ident,outcome_event=f'wrist528-{N}-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=qualified_after),intervention517=dict(category='implementation',hypothesis=s['brief']['work_unit']['causal_experiment']['hypothesis'],prediction=s['brief']['early_proof'],counterfactual=s['brief']['work_unit']['causal_experiment']['failure_prediction'],signal='reference_body_frame527',before=dict(evidence=qualified_before,selector=['reference_body_frame527'],observed=False),after=dict(evidence=qualified_after,selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print(N,'closed without art qualification',len(pending))
