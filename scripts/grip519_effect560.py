"""Close source-only interventions as inconclusive for their artistic goals."""
import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as rt
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);assert s['cycle']==560;D=R/'results/grip519-moving-connection/c560';bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
with C.connect() as con:v=rt.snapshot(con,T)
trials={k:x for k,x in v['interventions'].items() if k.startswith('grip519-560') and 'result' not in x}
for label,count,source in [('before',1,'results/workflow517/native/PRODUCER_CURRENT_RECEIPT.json'),('after',25,'.runtime/factory-native/grip519-c560-inspect/connection519.json')]:
 (D/(label+'-signal.json')).write_text(json.dumps(dict(owner_correspondence=count,definition='Count of actual sampled source frames with owner readbacks, not an anatomical quality score.',source=bind(source)),indent=2)+'\n')
ev=dict(before=bind('results/grip519-moving-connection/c560/before-signal.json'),after=bind('results/grip519-moving-connection/c560/after-signal.json'),readback=bind('.runtime/factory-native/grip519-c560-inspect/connection519.json'))
C.retrospective(T,'outcome',dict(attempt='grip519-560-connection-source',role='diagnostic',origin='native_source_inspection',observations=[dict(requirement=x['key'],status='UNKNOWN',observation='Read-only inspection acquired actual25framecorrespondence, found static fist/bridge and isolated276arm key; no native shape repair or motion qualification was attempted.') for x in trials.values()],evidence=ev),'grip519-560-post-source')
for ident,x in trials.items():
 data=dict(result='inconclusive',admission_event=ident,outcome_event='grip519-560-post-source',observation='Source acquisition worked; this is not evidence of fixing the artistic requirement. Retain it unresolved for actual binding/whole-arm review.',evidence=ev,quality511=dict(signal='owner_correspondence',actual='25sampledframes, fixed hand and isolated276arm pose. No artistic improvement yet.',witness=ev['after']),intervention517=dict(category='evidence',hypothesis='Stable base owner readback is needed before binding.',prediction='More actual source frames, not inferred moving vertices from changing merged topology.',counterfactual='Whole-arm correctness cannot follow from a source readback alone.',signal='owner_correspondence',before=dict(evidence=ev['before'],selector=['owner_correspondence'],observed=1),after=dict(evidence=ev['after'],selector=['owner_correspondence'],observed=25)))
 C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=data),ident+'-effect')
print('560effects remain artistically inconclusive; actual technical discovery retained.')
