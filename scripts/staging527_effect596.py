import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));ev={n:bind(q) for n,q in dict(observations='results/staging527/596-INTERNAL-OBSERVATIONS.md',dense_start='.runtime/factory-native/staging527-c596-denseA/frame.png',dense_end='.runtime/factory-native/staging527-c596-denseB/frame-0300.png',error='.runtime/factory-native/staging527-c596-handlesFilm/stderr.log',media='results/staging527/MEDIA596.json').items()}
 note='596dense phase returned but boundary acquisition failed from a disposable-camera ownership bug. Reference comparison exposes delayed lowering; no source pose/geometry change and no full AVor boundary pass. Repair camera copy, acquire missing real boundary controls, then adjust timing/physical plant.'
 for label in ['before','after']:(D/f'596-{label}.json').write_text(json.dumps(dict(reference_body_frame527=False,evidence=ev,observation=note))+'\n')
 ev.update(before=bind('results/staging527/596-before.json'),after=bind('results/staging527/596-after.json'))
 with C.connect() as con:z=rt.snapshot(con,T)
 trials={i:x for i,x in z['interventions'].items() if i.startswith('staging527-596-') and 'result' not in x}
 C.retrospective(T,'outcome',dict(attempt='staging527-596-staging',role='production',origin='actual_staged_pose_reverse_inspection',observations=[dict(requirement=x['key'],status='UNKNOWN',observation=note) for x in trials.values()],evidence=ev),'staging527-596-result')
 for ident,x in trials.items():
  C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(result='inconclusive',admission_event=ident,outcome_event='staging527-596-result',observation=note,evidence=ev,quality511=dict(signal='reference_body_frame527',actual=note,witness=ev['after']),intervention517=dict(category='implementation',hypothesis='A distributed chest opening alone gives credible mounted support.',prediction='Both arm/gear interfaces remain natural after whole torso yaw.',counterfactual='The horse-directed rein reach must be controlled separately from torso openness.',signal='reference_body_frame527',before=dict(evidence=ev['before'],selector=['reference_body_frame527'],observed=False),after=dict(evidence=ev['after'],selector=['reference_body_frame527'],observed=False)))),ident+'-effect')
 print('596pose withheld; adjacent failures retained.')
