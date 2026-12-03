"""Preserve the unsuccessful intervention before admitting the bounded correction."""
from pathlib import Path
import json,sys
cycle=int(sys.argv[1]);reason=sys.argv[2];sys.argv[1:]=['definitions']
import importlib.util
spec=importlib.util.spec_from_file_location('jacket_work',Path(__file__).with_name('work.py'))
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
p=f.p;d=f.D
from movie_factory import retrospective as retro
with p.scope():
    s=p.c.state(p.TASK)
    if s['cycle']!=cycle:raise ValueError('JACKET576_STALE_REVISION')
    with p.c.connect() as con:
        pending={v['key']:k for k,v in retro.fresh(con,s)['interventions'].items() if v['effect_required'] and 'result' not in v and v['plan']==p.pk.digest(s['brief'])}
    ref=next((x for x in [d/f'c{cycle}-matched'/'independent/receipt.json',d/f'c{cycle}'/'independent/receipt.json',d/f'c{cycle}'/'independent/raw.json',p.OUT/f'drape577-c{cycle}-front-run.json',p.OUT/f'drape577-c{cycle}-dress-run.json'] if x.exists()),None)
    ev={}
    for lab,source in [('before',d/'strategy.md'),('after',ref)]:
        path=d/f'{lab}-{cycle}.json';p.write(path,dict(dressed_identity=False,observation=reason,reference=p.bind(source)));ev[lab]=p.bind(path)
    eid=f'drape577-c{cycle}-outcome'
    if pending:
        p.c.retrospective(p.TASK,'outcome',dict(role='diagnostic',attempt=eid,evidence=ev,observations=[dict(requirement=k,status='NOT_TESTED',observation=reason) for k in pending]),eid)
        for k,i in pending.items():
            p.c.retrospective(p.TASK,'evaluate',dict(key=k,evaluation=dict(admission_event=i,outcome_event=eid,result='inconclusive',observation=reason,evidence=ev,quality511=dict(actual=reason,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis=f.target,prediction=f.why,counterfactual='Skeletal reach can pass with an incorrectly carried sleeve.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),eid+'-'+k)
    p.c.revise(p.TASK,f.stages(*f.args)['STRATEGIZING']['brief'],p.bind(f.A),reason,f'drape577-c{cycle}-revision')
