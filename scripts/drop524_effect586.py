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
 source=f'.runtime/factory-native/drop524-c{N}-dropGround/drop524-trial.json';actual=p.read_json(R,source);assert actual['source_geometry_unchanged']
 for label,value in [('before',False),('after',True)]:
  (D/f'{N}-{label}-signal.json').write_text(json.dumps(dict(side_drop_connection=value,source=bind(source),definition='Actual failed connection trial, not accepted motion.'))+'\n')
 ev=dict(full=bind('.runtime/factory-native/drop524-c586-dropGround/INTERNAL-failed300-full.png'),reverse=bind('.runtime/factory-native/drop524-c586-dropGround/INTERNAL-failed300-reverse.png'),palm=bind('.runtime/factory-native/drop524-c586-dropGround/INTERNAL-failed300-palm.png'),before=bind(f'results/drop523-initial-side/{N}-before-signal.json'),after=bind(f'results/drop523-initial-side/{N}-after-signal.json'),actual=bind(source))
 note='586fixed lower-shaft21.4cmfit succeeds with all25frames zero wrist seams, canonical original hand/UV/material and frozen bones preserved; terminal cap3mmabove actual terrain, no penetration. Existing starting276carry still has the prior forward/horizontal forearm. Original438..444reference is more compact/raised; correct that starting carry before dense temporal handoff. End300low pose remains valid; no full motion acceptance yet.'
 C.retrospective(T,'outcome',dict(attempt=f'drop524-{N}-source',role='diagnostic',origin='actual_native_source_readback',observations=[dict(requirement=x['key'],status='FAIL' if x['key']=='leader' else 'UNKNOWN',observation=note) for x in trials.values()],evidence=ev),f'drop524-{N}-post-source')
 for ident,x in trials.items():
  result=dict(result='inconclusive',admission_event=ident,outcome_event=f'drop524-{N}-post-source',observation=note,evidence=ev,quality511=dict(signal='side_drop_connection',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis='Larger side drop can preserve exact hand with posed live bridge endpoints.',prediction='Chain,prop,weld source data acquired without edits.',counterfactual='A blind elbow arc has no actual pole/ground validation.',signal='side_drop_connection',before=dict(evidence=ev['before'],selector=['side_drop_connection'],observed=False),after=dict(evidence=ev['after'],selector=['side_drop_connection'],observed=True)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=result),ident+'-effect')
 print(N,'actual source evidence retained; no artistic pass.')
