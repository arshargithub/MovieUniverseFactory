from run import *
import fit
native=load(OUT/'winding564-c227-dress-run.json')['artifacts']['native']
desc='C227 is rejected in front: a studio-background region entered the projected indigo. Restrict pixels to verified dark cotton, use a continuous registration, constrain the change to viewer-right and verify the frozen crown from each angle.'
with scope():
    st=c.state(TASK)
    if st['cycle']==227 and st['stage']=='EXECUTING':
        ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(G/'actor-turnaround.png'),review=bind(load(OUT/'winding564-c227-front-run.json')['artifacts']['frame']['path']))
        w=here/'projection-hold.json';write(w,dict(dressed_identity=False,observation=desc));ev['after']=bind(w)
        for key,g in c.retrospective_packet(TASK)['gates'].items():
            if g['status']!='TESTING':continue
            event='sikh564-hold227'+key
            c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=key,status='FAIL',observation=desc)]),event+'-obs')
            c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=g['admitted_event'],outcome_event=event+'-obs',result='ineffective',observation=desc,evidence=ev,quality511=dict(actual=desc,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Seat the original outer front hem against skin.',prediction=target,counterfactual='A gray registration canvas could pass a weak blue-pixel test.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+'-evaluate')
    extras=[319,323]
    spec=stages(native,change,'cotton564',desc,extras)
    if c.state(TASK)['cycle']==227:c.revise(TASK,spec['STRATEGIZING']['brief'],auth,desc,'sikh564-projection-proof')
    a=here/'projection-assignment.json'
    if not a.exists():
        assign=load(here/'assignment.json')['assignment'];assign['limit']=min(2,c.governance_status(TASK)['remaining'])
        assign['recipes']=[pk.digest(load(s['native_recipe']['path'])) for s in spec['STRATEGIZING']['steps']]
        write(a,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assign,scope='Same crown. Resolve the failed viewer-right windings while maintaining lower fit and free end in previously admitted views.'))
    c.governance(TASK,'exception',dict(assignment=load(a)['assignment'],authority=bind(a)),'sikh564-projection-coverage')
    articulate.stages_for=stages;articulate.admit_change=admit;articulate.A=here/'director.txt'
    articulate.dispatch_stage(native,change,'cotton564',desc,extras)
