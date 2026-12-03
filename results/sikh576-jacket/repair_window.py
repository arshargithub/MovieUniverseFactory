"""Reconcile a pre-dispatch intervention against its original plan, then rebind."""
from pathlib import Path
import sys
sys.argv[1:]=['definitions']
import importlib.util
spec=importlib.util.spec_from_file_location('jacket_work',Path(__file__).with_name('run.py'))
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
p,D,stages,args,A=f.p,f.D,f.stages,f.args,f.A
from movie_factory import retrospective as retro
with p.scope():
    s=p.c.state(p.TASK);c=p.c
    with c.connect() as con:
        r=retro.fresh(con,s)
        pend={v['key']:k for k,v in r['interventions'].items() if v['effect_required'] and 'result' not in v}
        plans={r['interventions'][k]['plan'] for k in pend.values()}
    print(s['cycle'],len(pend),len(plans),flush=True);assert len(plans)==1
    b=stages(*args)['STRATEGIZING']['brief']
    old=dict(b,checkpoint569='jacket576-body-window')
    # The checkpoint string is outside the expert-plan projection.
    old['expert_plan']['challenge']['plan_digest']=p.ep.plan_digest(old)
    assert p.pk.digest(old) in plans,'PREVIOUS_PLAN_MISMATCH'
    reason='Checkpoint admission held the earlier plan before Blender ran. Reconcile its actual untested effect against that exact brief.'
    if p.pk.digest(s['brief']) not in plans:
        c.revise(p.TASK,old,p.bind(A),reason,'jacket576-return-predispatch-335')
    # STRATEGIZING reinstates the known brief; deliberately do not dispatch it.
    import fit
    spec=stages(*args);spec['STRATEGIZING']['brief']=old
    fit.make=lambda:spec;fit.admit('jacket576-match-predispatch-335')
    assert p.pk.digest(c.state(p.TASK)['brief']) in plans
    ev={}
    for lab,path in [('before',D/'window.json'),('after',D/'render335.log')]:
        proof=D/f'predispatch-335-{lab}.json';p.write(proof,dict(dressed_identity=False,source=p.bind(path),observation=reason));ev[lab]=p.bind(proof)
    eid='jacket576-no-native-335'
    c.retrospective(p.TASK,'outcome',dict(role='technical',attempt=eid,evidence=ev,observations=[dict(requirement=k,status='NOT_TESTED',observation=reason) for k in pend]),eid)
    for k,i in pend.items():
        c.retrospective(p.TASK,'evaluate',dict(key=k,evaluation=dict(admission_event=i,outcome_event=eid,result='inconclusive',observation=reason,evidence=ev,quality511=dict(actual=reason,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Bind the current garment review window.',prediction='Produce the admitted native costume for camera tests.',counterfactual='An admission error yields no geometry.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),eid+'-'+k)
    b=stages(*args)['STRATEGIZING']['brief']
    c.revise(p.TASK,b,p.bind(A),'Bind current open window to new garment and retain the unsuccessful predispatch attempts.','jacket576-current-window-after-reconciliation')
    print(c.state(p.TASK)['cycle'],flush=True)
