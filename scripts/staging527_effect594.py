import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));ev={n:bind(q) for n,q in dict(observations='results/staging527/594-INTERNAL-OBSERVATIONS.md',matched='.runtime/factory-native/staging527-c594-matched/frame.png',reverse='.runtime/factory-native/staging527-c594-reverse/frame.png',palm='.runtime/factory-native/staging527-c594-palm/frame.png',actual='.runtime/factory-native/staging527-c594-stageBody/pose527.json').items()}
 note='594has clearly improved steep carry and projected side plant with source-exact fist/horse/other-bone guards. Internal review withholds pose acceptance: inherited shaft tilt reaches7.3degrees and the rotated palm camera is occluded by the torso. Correct actual pole-axis orientation and use a bounded near-hand camera; do not weaken source anatomy/ground checks. No timing/boundary/flag claim.'
 for label in ['before','after']:(D/f'594-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/594-before.json'),after=bind('results/staging527/594-after.json'))
 with C.connect() as con:z=rt.snapshot(con,T)
 trials={i:x for i,x in z['interventions'].items() if i.startswith('staging527-594-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-594-staging',role='production',origin='actual_staged_pose_reverse_inspection',observations=[dict(requirement=x['key'],status='FAIL',observation=note) for x in trials.values()],evidence=ev),'staging527-594-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='ineffective',admission_event=ident,outcome_event='staging527-594-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='A distributed chest opening alone gives credible mounted support.',prediction='Both arm/gear interfaces remain natural after whole torso yaw.',counterfactual='The horse-directed rein reach must be controlled separately from torso openness.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print('594pose withheld; adjacent failures retained.')
