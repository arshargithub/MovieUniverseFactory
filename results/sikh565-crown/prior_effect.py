from pathlib import Path
import sys,json
sys.path.insert(0,'results/sikh555-rider')
from order import *
d=Path('results/sikh565-crown')
with scope():
    with closing(c.connect()) as con:
        plan=json.loads(con.execute('select state from events where task=? and event_id=?',(TASK,'native-release:'+TASK+'-c229-quarters564-dress')).fetchone()[0])['brief']
    write(d/'c229-plan.json',plan)
    ids={'__allowance__':'sikh564-__allowance__-229-admit','__requirements__':'sikh564-__requirements__-229-admit'}
    text='C229 closed the rim and interrupted-fold observations, but the director rejects crown silhouette and conspicuous undercloth. The broader design remains failed.'
    proof=d/'c229-feedback.json';write(proof,dict(dressed_identity=False,observation=text))
    ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(MASTER),after=bind(proof),director=bind(d/'director.txt'),candidate=bind(OUT/'quarters564-c229-right-run.json'))
    event='sikh565-director-c229-matched'
    c.retrospective(TASK,'outcome',dict(prior_plan527=bind(d/'c229-plan.json'),prior_admissions527=list(ids.values()),role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=k,status='FAIL',observation=text) for k in ids]),event)
    for key,admission in ids.items():
        c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=admission,outcome_event=event,result='ineffective',observation=text,evidence=ev,quality511=dict(actual=text,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='C229 fit review emphasized edge and seam.',prediction='The integrated exposed head should hold up at the reference angles.',counterfactual='A clear seam can coexist with a domed crown.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+key+'-effect')
