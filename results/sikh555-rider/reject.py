from order import *
import sys
slug,raw,text=sys.argv[1:];cycle=int(raw)
with scope():
    s=c.state(TASK);assert s['cycle']==cycle
    g=c.retrospective_packet(TASK)['gates']['__requirements__']
    if g['status']!='TESTING':sys.exit(0)
    n=load(OUT/f'{slug}-c{cycle}-dress-run.json')
    ev={'before':bind(OUT/'first-dress-visible-rejection.json'),'reference':bind(MASTER),'run':bind(OUT/f'{slug}-c{cycle}-dress-run.json')}
    for p in OUT.glob(f'{slug}-c{cycle}-*-run.json'):
        r=load(p)
        if r['status']=='RETURNED' and 'frame' in r.get('artifacts',{}):ev[r['step']]=r['artifacts']['frame']
    w=D5/f'{slug}-c{cycle}-held.json'
    write(w,dict(dressed_identity=False,observation=text,evidence=ev))
    ev['after']=bind(w)
    unit=s['brief']['micro_unit555']['unit']
    experiments={
        'beard':('Registered follicle direction and mass preserve the reference profile and lip junctions.','The beard falls below a readable chin and the moustache rejoins the cheeks.','An acceptable outline can conceal a disconnected lip or hair roots.'),
        'shoulder':('A rear selvage and measured rest length will produce a supported, usable loose end.','The same file shows a real rear connection, an unobstructed fall and sufficient material.','A plausible silhouette can conceal a wrong seam, clipped collar or inadequate warp length.'),
        'cover':('The verified released textile can reach the opposite ear in a second wearable fit.','The cloth clears the face, tucks above the ear and retains its yarn lengths.','A convincing front can conceal a stretched panel, facial intersection or false attachment.')}
    hypothesis,prediction,counterfactual=experiments[unit]
    ident=f'sikh555-{slug}-{cycle}-rejected'
    c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=ident,evidence=ev,observations=[dict(requirement='__requirements__',status='FAIL',observation=text)]),ident+'-obs')
    c.retrospective(TASK,'evaluate',dict(key='__requirements__',evaluation=dict(admission_event=g['admitted_event'],outcome_event=ident+'-obs',result='ineffective',observation=text,evidence=ev,quality511=dict(actual=text,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis=hypothesis,prediction=prediction,counterfactual=counterfactual,signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),ident+'-effect')
