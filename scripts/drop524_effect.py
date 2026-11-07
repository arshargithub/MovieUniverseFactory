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
 source='.runtime/factory-native/drop524-c574-inspectSource/drop524-source.json';actual=p.read_json(R,source);assert actual['source_geometry_unchanged']
 for label,value in [('before',False),('after',True)]:
  (D/f'{N}-{label}-signal.json').write_text(json.dumps(dict(side_drop_source=value,source=bind(source),definition='Actual source readback only, not motion or anatomical acceptance.'))+'\n')
 ev=dict(before=bind(f'results/drop523-initial-side/{N}-before-signal.json'),after=bind(f'results/drop523-initial-side/{N}-after-signal.json'),actual=bind(source))
 note='574actual accepted571source readback returned. Wrist begins above/outside elbow; spear butt starts3.631worldz. Spatial weld mask and physical ground interface require explicit larger-drop qualification. No motion authored; readback is causal evidence, not art.'
 C.retrospective(T,'outcome',dict(attempt=f'drop524-{N}-source',role='diagnostic',origin='actual_native_source_readback',observations=[dict(requirement=x['key'],status='UNKNOWN',observation=note) for x in trials.values()],evidence=ev),f'drop524-{N}-post-source')
 for ident,x in trials.items():
  result=dict(result='inconclusive',admission_event=ident,outcome_event=f'drop524-{N}-post-source',observation=note,evidence=ev,quality511=dict(signal='side_drop_source',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis='Actual source readback supplies constraints before a drop trial.',prediction='Chain,prop,weld source data acquired without edits.',counterfactual='A blind elbow arc has no actual pole/ground validation.',signal='side_drop_source',before=dict(evidence=ev['before'],selector=['side_drop_source'],observed=False),after=dict(evidence=ev['after'],selector=['side_drop_source'],observed=True)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=result),ident+'-effect')
 print(N,'actual source evidence retained; no artistic pass.')
