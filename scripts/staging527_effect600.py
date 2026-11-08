import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));ev={n:bind(q) for n,q in dict(observations='results/staging527/600-INTERNAL-OBSERVATIONS.md',matched='.runtime/factory-native/staging527-c600-matched/frame-0296.png',reverse='.runtime/factory-native/staging527-c600-reverse/frame-0296.png',film='.runtime/factory-native/staging527-c600-film/frame-0296.png',context='.runtime/factory-native/staging527-c600-matched/frame-0301.png',palm='.runtime/factory-native/staging527-c600-palm/frame-0296.png',actual='.runtime/factory-native/staging527-c600-stageBody/pose527.json').items()}
 note='600low plant visibly opens the arm and retains source/horse, but actual dorsal296exposes an extreme wrist/cuff bend. Palmar296is occluded. Reject rigid-clasp lower-arm angle approach; retain body/arm progress separately. No artistic or motion pass.'
 for label in ['before','after']:(D/f'600-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/600-before.json'),after=bind('results/staging527/600-after.json'))
 with C.connect() as con:z=rt.snapshot(con,T)
 trials={i:x for i,x in z['interventions'].items() if i.startswith('staging527-600-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-600-staging',role='production',origin='original_intent_and_retained_native_pose_inspection',observations=[dict(requirement=x['key'],status='FAIL',observation=note) for x in trials.values()],evidence=ev),'staging527-600-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='ineffective',admission_event=ident,outcome_event='staging527-600-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Steeper terminal forearm direction allows the rigid accepted clasp to retain a natural low wrist.',prediction='Low opened arm, upright pole and unchanged local fist coexist with natural wrist.',counterfactual='The local wrist/grip interface needs articulation or adaptation, rather than another arm-angle change.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print('600pose withheld; adjacent failures retained.')
