"""Bound actual technical trial; broad art/motion stays unknown."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');D=R/'results/drop523-initial-side'
with scope():
 s=C.state(T);N=s['cycle'];bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 with C.connect() as con:v=rt.snapshot(con,T)
 trials={i:x for i,x in v['interventions'].items() if i.startswith(f'drop524-{N}-') and 'result' not in x}
 source=f'.runtime/factory-native/drop524-c{N}-dropComplete/drop524-trial.json';actual=p.read_json(R,source);assert actual['source_geometry_unchanged']
 for label,value in [('before',False),('after',False)]:
  (D/f'{N}-{label}-signal.json').write_text(json.dumps(dict(side_drop_connection=value,source=bind(source),definition='Actual failed connection trial, not accepted motion.'))+'\n')
 ev=dict(full=bind('.runtime/factory-native/drop524-c582-dropComplete/INTERNAL-failed300-full.png'),reverse=bind('.runtime/factory-native/drop524-c582-dropComplete/INTERNAL-failed300-reverse.png'),palm=bind('.runtime/factory-native/drop524-c582-dropComplete/INTERNAL-failed300-palm.png'),before=bind(f'results/drop523-initial-side/{N}-before-signal.json'),after=bind(f'results/drop523-initial-side/{N}-after-signal.json'),actual=bind(source))
 note='582complete physical48rim closes the prior42edge failure including300endpoint. Only two frames291/295retain one3edge triangle from dynamic broad hand-detail merging; rigid hand2.15um, canonical form<=2.71nm, frozen bones0, final-fist11.52umwithin independent17.63umroundoff bound. Replace broad per-frame finger merge with explicit distal-rim-only selection; no finger shape edits. Physical pole hover still blocks full drop.'
 C.retrospective(T,'outcome',dict(attempt=f'drop524-{N}-source',role='diagnostic',origin='actual_native_source_readback',observations=[dict(requirement=x['key'],status='FAIL' if x['key']=='leader' else 'UNKNOWN',observation=note) for x in trials.values()],evidence=ev),f'drop524-{N}-post-source')
 for ident,x in trials.items():
  result=dict(result='inconclusive',admission_event=ident,outcome_event=f'drop524-{N}-post-source',observation=note,evidence=ev,quality511=dict(signal='side_drop_connection',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis='Larger side drop can preserve exact hand with posed live bridge endpoints.',prediction='Chain,prop,weld source data acquired without edits.',counterfactual='A blind elbow arc has no actual pole/ground validation.',signal='side_drop_connection',before=dict(evidence=ev['before'],selector=['side_drop_connection'],observed=False),after=dict(evidence=ev['after'],selector=['side_drop_connection'],observed=False)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=result),ident+'-effect')
 print(N,'actual source evidence retained; no artistic pass.')
