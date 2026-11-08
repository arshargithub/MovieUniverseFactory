import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));ev={n:bind(q) for n,q in dict(observations='results/staging527/599-INTERNAL-OBSERVATIONS.md',matched='.runtime/factory-native/staging527-c598-matched/frame-0296.png',reverse='.runtime/factory-native/staging527-c598-reverse/frame-0296.png',film='.runtime/factory-native/staging527-c598-film/frame-0296.png',context='.runtime/factory-native/staging527-c598-context/frame.png',palm='.runtime/factory-native/staging527-c598-palm/frame-0296.png',actual='.runtime/factory-native/staging527-c598-stageBody/pose527.json').items()}
 note='Original near-extended low plant remains visibly and measurably unmet in identical598/599source. The new599plant wording diluted that original condition; reject before dense render. Contact/body preservation is retained but not performance acceptance.'
 for label in ['before','after']:(D/f'599-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/599-before.json'),after=bind('results/staging527/599-after.json'))
 with C.connect() as con:z=rt.snapshot(con,T)
 trials={i:x for i,x in z['interventions'].items() if i.startswith('staging527-599-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-599-staging',role='production',origin='original_intent_and_retained_native_pose_inspection',observations=[dict(requirement=x['key'],status='FAIL',observation=note) for x in trials.values()],evidence=ev),'staging527-599-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='inconclusive',admission_event=ident,outcome_event='staging527-599-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='A distributed chest opening alone gives credible mounted support.',prediction='Both arm/gear interfaces remain natural after whole torso yaw.',counterfactual='The horse-directed rein reach must be controlled separately from torso openness.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print('599pose withheld; adjacent failures retained.')
