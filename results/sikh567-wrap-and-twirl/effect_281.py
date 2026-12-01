from pathlib import Path
import sys,json
sys.path.insert(0,'results/sikh555-rider')
from order import *
d=Path('results/sikh567-wrap-and-twirl')
with scope():
    with closing(c.connect()) as con:
        plan=json.loads(con.execute('select state from events where task=? and event_id=?',(TASK,'native-release:'+TASK+'-c281-twirlvalley567-dress')).fetchone()[0])['brief']
    write(d/'c281-plan.json',plan)
    ids={'__allowance__':'sikh567-twirlvalley567-__allowance__-281-admit','__requirements__':'sikh567-twirlvalley567-__requirements__-281-admit'}
    text='C281 corrects the lip corners. The actual independent review rejects the heavy ribbon-like wings and lower side-to-chin contour.'
    proof=d/'c281-feedback.json';write(proof,dict(dressed_identity=False,observation=text))
    ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(MASTER),after=bind(proof),director=bind(d/'director.txt'),candidate=bind(d/'twirlvalley567-281-review/independent/receipt.json'))
    event='sikh567-c281-reconcile-receipt'
    c.retrospective(TASK,'outcome',dict(prior_plan527=bind(d/'c281-plan.json'),prior_admissions527=list(ids.values()),role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=k,status='FAIL',observation=text) for k in ids]),event)
    for key,admission in ids.items():
        c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=admission,outcome_event=event,result='ineffective',observation=text,evidence=ev,quality511=dict(actual=text,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='A shared curve for the entire wing keeps the lower edge heavy even when the corners drop.',prediction='The integrated exposed head should hold up at the reference angles.',counterfactual='An upturned endpoint can coexist with a thick ribbon underneath the lip.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+key+'-effect')
