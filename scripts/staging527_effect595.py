import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));ev={n:bind(q) for n,q in dict(observations='results/staging527/595-INTERNAL-OBSERVATIONS.md',matched='.runtime/factory-native/staging527-c595-matched/frame.png',reverse='.runtime/factory-native/staging527-c595-reverse/frame.png',film='.runtime/factory-native/staging527-c595-film/frame.png',context='.runtime/factory-native/staging527-c595-context/frame.png',palm='.runtime/factory-native/staging527-c595-palm/frame.png',actual='.runtime/factory-native/staging527-c595-stageBody/pose527.json').items()}
 note='595paired matched/reverse/palm/dorsal/film/context views retain the tested body frame, steep carry and projected side plant. Actual shaft tilt0, source hand/UV/material0error, all25horse and other-bone matrices unchanged. Pose progress is retained, but timing/boundaries and stale flag cache remain unqualified; no full performance/artist/Director AV pass. Next is a read-only dense/boundary proof, not another geometry variant.'
 for label in ['before','after']:(D/f'595-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/595-before.json'),after=bind('results/staging527/595-after.json'))
 with C.connect() as con:z=rt.snapshot(con,T)
 trials={i:x for i,x in z['interventions'].items() if i.startswith('staging527-595-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-595-staging',role='production',origin='actual_staged_pose_reverse_inspection',observations=[dict(requirement=x['key'],status='UNKNOWN',observation=note) for x in trials.values()],evidence=ev),'staging527-595-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='inconclusive',admission_event=ident,outcome_event='staging527-595-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='A distributed chest opening alone gives credible mounted support.',prediction='Both arm/gear interfaces remain natural after whole torso yaw.',counterfactual='The horse-directed rein reach must be controlled separately from torso openness.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print('595pose withheld; adjacent failures retained.')
