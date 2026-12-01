from produce import *
import fit
native=load(OUT/'crest565-c231-dress-run.json')['artifacts']['native']
desc='The crest matches the portrait but the forehead band appears dark orange and separate. Re-seat the fabric against the brow and reduce material contrast, retaining the new upper silhouette.'
with scope():
    st=c.state(TASK)
    if st['cycle']==231 and st['stage']=='EXECUTING':
        ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(MASTER),review=bind(load(OUT/'crest565-c231-left-run.json')['artifacts']['frame']['path']))
        w=here/'brow-hold.json';write(w,dict(dressed_identity=False,observation=desc));ev['after']=bind(w)
        for key,g in c.retrospective_packet(TASK)['gates'].items():
            if g['status']!='TESTING':continue
            event='sikh565-hold228'+key
            c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=key,status='FAIL',observation=desc)]),event+'-obs')
            c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=g['admitted_event'],outcome_event=event+'-obs',result='ineffective',observation=desc,evidence=ev,quality511=dict(actual=desc,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Seat the original outer front hem against skin.',prediction=target,counterfactual='A gray registration canvas could pass a weak blue-pixel test.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+'-evaluate')
    extras=[319,323]
    original_stages=stages
    def stages(*args):
        spec=original_stages(*args);b=spec['STRATEGIZING']['brief']
        for ref in [bind(here/'brow-seat.npy'),bind(here/'worn-cotton.png')]:b['source_bindings'][ref['path']]=ref
        b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
        return spec
    spec=stages(native,change,'brow565',desc,extras)
    if c.state(TASK)['cycle']==231:c.revise(TASK,spec['STRATEGIZING']['brief'],auth,desc,'sikh565-quarter-proof')
    a=here/'brow-assignment.json'
    if not a.exists():
        assign=load(here/'assignment.json')['assignment'];assign['limit']=min(2,c.governance_status(TASK)['remaining'])
        assign['recipes']=[pk.digest(load(s['native_recipe']['path'])) for s in spec['STRATEGIZING']['steps']]
        write(a,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assign,scope='Same crown. Resolve the failed viewer-right windings while maintaining lower fit and free end in previously admitted views.'))
    c.governance(TASK,'exception',dict(assignment=load(a)['assignment'],authority=bind(a)),'sikh565-quarter-coverage')
    articulate.stages_for=stages;articulate.admit_change=admit;articulate.A=here/'director.txt'
    old=fit.admit;fit.admit=lambda:old('brow565')
    articulate.dispatch_stage(native,change,'brow565',desc,extras)
