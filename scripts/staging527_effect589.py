"""Actual source-only outcome; no claimed visual progress from an inventory."""
import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);assert s['cycle']==589;bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));actual=bind('.runtime/factory-native/staging527-c589-inspectStage/staging527-inspection.json');q=p.read_json(R,actual['path']);assert q['source_geometry_unchanged']
 for label in ['before','after']:(D/f'589-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,source_inventory_available=label=='after',definition='No reference body-pose comparison has passed; source readback is a separate technical acquisition.',evidence=actual))+'\n')
 ev=dict(actual=actual,transport=bind('results/staging527/589-inspectStage-transport.json'),before=bind('results/staging527/589-before.json'),after=bind('results/staging527/589-after.json'));note='589identified rigid head/eye/turban/beard objects separate from the skeleton, rigged coat/sash/waist and independent world rein curves. Torso/head pose must carry these owners; horse local matrices are recorded/frozen. No staging visual target passed yet; do not credit reference motion from source availability.'
 with C.connect() as con:snapshot=rt.snapshot(con,T)
 trials={i:x for i,x in snapshot['interventions'].items() if i.startswith('staging527-589-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-589-source',role='technical',origin='actual_native_source_inventory',observations=[dict(requirement=x['key'],status='UNKNOWN',observation=note) for x in trials.values()],evidence=ev),'staging527-589-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='inconclusive',admission_event=ident,outcome_event='staging527-589-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis='Source ownership enables a coherent staged body frame.',prediction='Read actual coupled head/cloth/hand/rein owners before posing.',counterfactual='Moving chest without head accessories/rein endpoints creates adjacent defects.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))) ,ident+'-effect')
 print('589source evidence recorded; no reference-pose progress declared.')
