import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));ev={n:bind(q) for n,q in dict(observations='results/staging527/597-INTERNAL-OBSERVATIONS.md',film_before='.runtime/factory-native/staging527-c597-handlesFilm/frame-0275.png',film_first='.runtime/factory-native/staging527-c597-handlesFilm/frame.png',last='.runtime/factory-native/staging527-c597-handlesReference/frame-0300.png',exit='.runtime/factory-native/staging527-c597-handlesReference/frame-0301.png',sheet='results/staging527/BOUNDARIES597.jpg').items()}
 note='597actual boundary control reveals301torso/support reversion and lost spear-hand connection. Entry275→276is a real camera cut; no full motion/exit pass. Retain595static pose, extend tested body/contact ownership through301and retime/anchor the plant, preserving hand and horse.'
 for label in ['before','after']:(D/f'597-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/597-before.json'),after=bind('results/staging527/597-after.json'))
 with C.connect() as con:z=rt.snapshot(con,T)
 trials={i:x for i,x in z['interventions'].items() if i.startswith('staging527-597-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-597-staging',role='production',origin='actual_staged_pose_reverse_inspection',observations=[dict(requirement=x['key'],status='FAIL',observation=note) for x in trials.values()],evidence=ev),'staging527-597-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='ineffective',admission_event=ident,outcome_event='staging527-597-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='A distributed chest opening alone gives credible mounted support.',prediction='Both arm/gear interfaces remain natural after whole torso yaw.',counterfactual='The horse-directed rein reach must be controlled separately from torso openness.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print('597pose withheld; adjacent failures retained.')
