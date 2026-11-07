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
 source='.runtime/factory-native/drop524-c587-dropCompact/drop524-trial.json';actual=p.read_json(R,source);assert actual['source_geometry_unchanged']
 for label,value in [('before',False),('after',True)]:
  (D/f'{N}-{label}-signal.json').write_text(json.dumps(dict(side_drop_connection=value,source=bind(source),definition='Actual failed connection trial, not accepted motion.'))+'\n')
 ev=dict(media=bind('results/drop523-initial-side/MEDIA_PROVENANCE588.json'),visual=bind('results/drop523-initial-side/VISUAL_REVIEW588.md'),full=bind('.runtime/factory-native/drop524-c587-dropCompact/INTERNAL-failed300-full.png'),reverse=bind('.runtime/factory-native/drop524-c587-dropCompact/INTERNAL-failed300-reverse.png'),palm=bind('.runtime/factory-native/drop524-c587-dropCompact/INTERNAL-failed300-palm.png'),before=bind(f'results/drop523-initial-side/{N}-before-signal.json'),after=bind(f'results/drop523-initial-side/{N}-after-signal.json'),actual=bind(source))
 note='588read-only full phase evidence completed:25fixed-film and25reverse frames plus4palm/axial controls, actual24fps/640square, independently reopened cap-ground readback>=3mm. Exact587hand preservation and zero wrist boundaries retained. Original reference and native metadata compared in annotated clips. Same-agent source/timed-frame observations find no new claimed-window blocker; human normal-speed/naturalness remains pending. No artistic485promotion or reviewer qualification; hoist/flag and phase-boundary integration NOT_RUN.'
 C.retrospective(T,'outcome',dict(attempt=f'drop524-{N}-source',role='diagnostic',origin='actual_native_source_readback',observations=[dict(requirement=x['key'],status='FAIL' if x['key']=='leader' else 'UNKNOWN',observation=note) for x in trials.values()],evidence=ev),f'drop524-{N}-post-source')
 for ident,x in trials.items():
  result=dict(result='inconclusive',admission_event=ident,outcome_event=f'drop524-{N}-post-source',observation=note,evidence=ev,quality511=dict(signal='side_drop_connection',actual=note,witness=ev['after']),intervention517=dict(category='evidence',hypothesis='Larger side drop can preserve exact hand with posed live bridge endpoints.',prediction='Chain,prop,weld source data acquired without edits.',counterfactual='A blind elbow arc has no actual pole/ground validation.',signal='side_drop_connection',before=dict(evidence=ev['before'],selector=['side_drop_connection'],observed=False),after=dict(evidence=ev['after'],selector=['side_drop_connection'],observed=True)))
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=result),ident+'-effect')
 print(N,'actual source evidence retained; no artistic pass.')
