import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));ev={n:bind(q) for n,q in dict(observations='results/staging527/592-INTERNAL-OBSERVATIONS.md',matched='.runtime/factory-native/staging527-c592-matched/frame.png',reverse='.runtime/factory-native/staging527-c592-reverse/frame.png',film='.runtime/factory-native/staging527-c592-film/frame.png',context='.runtime/factory-native/staging527-c592-context/frame.png',palm='.runtime/factory-native/staging527-c592-palm/frame.png',actual='.runtime/factory-native/staging527-c592-stageBody/staging527-body.json').items()}
 note='592corrected rein-side world reach and actual hand camera. Matched/reverse/palm/film/context images support the bounded3-target body checkpoint. The original4-target staging outcome also included gesture-envelope feasibility, which is not yet proven; no full reference-performance progress or art acceptance claimed. Next593tests carry/plant pose range from exactaccepted571, with current body frame reapplied.'
 for label in ['before','after']:(D/f'592-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/592-before.json'),after=bind('results/staging527/592-after.json'))
 with C.connect() as con:z=rt.snapshot(con,T)
 trials={i:x for i,x in z['interventions'].items() if i.startswith('staging527-592-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-592-staging',role='diagnostic',prior_plan527=bind('results/staging527/brief592.json'),prior_admissions527=list(trials),supersedes='staging527-592-result',origin='actual_staged_pose_reverse_inspection',observations=[dict(requirement=x['key'],status='UNKNOWN',observation=note) for x in trials.values()],evidence=ev),'staging527-592-corrected-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='inconclusive',admission_event=ident,outcome_event='staging527-592-corrected-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Decoupled rein reach and hand-following cameras repair the observed body-frame interfaces.',prediction='Actual reverse and palm images become usable without source shape or horse edits.',counterfactual='The horse-directed rein reach must be controlled separately from torso openness.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-corrected-effect')
 print('592pose withheld; adjacent failures retained.')
