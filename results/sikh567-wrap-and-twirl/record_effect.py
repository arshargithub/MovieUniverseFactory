import sys
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
from produce import *
D=Path('results/sikh567-wrap-and-twirl')
cycle,reason=sys.argv[1:3]
receipt=Path(sys.argv[3]) if len(sys.argv)>3 else None
if receipt:assert load(receipt)['visual_verdict']=='PASS'
with scope():
    state=c.state(TASK);f=D/(f'qualified-{cycle}.json' if receipt else f'held-{cycle}.json')
    if not f.exists():write(f,dict(dressed_identity=False,observation=reason,scoped_clearance=bind(receipt) if receipt else None))
    ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(MASTER),review=bind(receipt) if receipt else bind(D/'front-trace-248.jpg'),after=bind(f))
    groom=state['brief'].get('micro_unit555',{}).get('unit')=='beard'
    hypothesis='The broad wrap must read at both quarters and in front.'
    counter='A fitting front outline can conceal a lump or open seam on the reverse.'
    prediction=target
    if groom:
        hypothesis='A rooted descending moustache can frame the lip and return upwards while the beard tapers independently at the chin.'
        counter='A clear tip in the front may conceal a hovering side tip, a wide lip opening or an abruptly separated beard edge.'
        prediction=state['brief']['work_unit']['primary_outcome']
        ev['reference']=bind(D/'curl-trace.jpg')
        ev['before']=bind(D/'held-279.json')
        ev['review']=bind(receipt) if receipt else bind(f)
    for key,gate in c.retrospective_packet(TASK)['gates'].items():
        if gate['status']!='TESTING':continue
        event='sikh567-'+cycle+key
        c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=key,status='PASS' if receipt else 'FAIL',observation=reason)]),event+'-obs')
        c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=gate['admitted_event'],outcome_event=event+'-obs',result='inconclusive' if receipt else 'ineffective',observation=reason,evidence=ev,quality511=dict(actual=reason,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis=hypothesis,prediction=prediction,counterfactual=counter,signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+'-evaluate')
