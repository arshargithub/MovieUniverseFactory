from run import *
import fit
native=load(OUT/'seat564-c225-dress-run.json')['artifacts']['native']
desc='The frontal ochre ledge and warm fleck have cleared. The side cameras still expose a broad dark pocket between the lower outer winding and the head. Fit that edge to the temples, keep the seated brow and preserve the real free-end connection.'
with scope():
    st=c.state(TASK)
    if st['cycle']==225 and st['stage']=='EXECUTING':
        ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(G/'actor-turnaround.png'),review=bind(here/'seat564-225-review/angles.jpg'))
        w=here/'temple-hold.json';write(w,dict(dressed_identity=False,observation=desc));ev['after']=bind(w)
        for key,g in c.retrospective_packet(TASK)['gates'].items():
            if g['status']!='TESTING':continue
            event='sikh564-hold225'+key
            c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=key,status='FAIL',observation=desc)]),event+'-obs')
            c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=g['admitted_event'],outcome_event=event+'-obs',result='ineffective',observation=desc,evidence=ev,quality511=dict(actual=desc,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Seat the original outer front hem against skin.',prediction=target,counterfactual='A frontal-only fit leaves pockets near the ears.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+'-evaluate')
    extras=[319,323]
    spec=stages(native,change,'temples564',desc,extras)
    if c.state(TASK)['cycle']==225:c.revise(TASK,spec['STRATEGIZING']['brief'],auth,desc,'sikh564-temple-proof')
    a=here/'temple-assignment.json'
    if not a.exists():
        assign=load(here/'assignment.json')['assignment'];assign['limit']=min(2,c.governance_status(TASK)['remaining'])
        assign['recipes']=[pk.digest(load(s['native_recipe']['path'])) for s in spec['STRATEGIZING']['steps']]
        write(a,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assign,scope='Same crown fit. Integrate side seat, sewn return, released and covered checks.'))
    c.governance(TASK,'exception',dict(assignment=load(a)['assignment'],authority=bind(a)),'sikh564-temple-coverage')
    articulate.stages_for=stages;articulate.admit_change=admit;articulate.A=here/'director.txt'
    articulate.dispatch_stage(native,change,'temples564',desc,extras)
