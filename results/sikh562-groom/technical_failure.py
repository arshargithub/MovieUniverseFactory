import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
slug, number, outcome, observation = sys.argv[1:]
with scope():
    g=c.retrospective_packet(TASK)['gates']['__allowance__']
    if g['status']!='TESTING':sys.exit()
    assert pk.digest(c.state(TASK)['brief'])==g['plan']
    k=f'sikh556-investment-effect-{slug}-{number}'
    after=Path('results/sikh556-beard')/(slug+'-account.json')
    write(after,dict(dressed_identity=False,beard_status=outcome,observation=observation))
    native_record=OUT/f'{slug}-c{number}-dress-run.json'
    assert load(native_record)['status']=='FAILED'
    ev={'before':bind(OUT/'first-dress-visible-rejection.json'),'reference':bind(MASTER),'after':bind(after),'failed_run':bind(native_record)}
    c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=k,evidence=ev,observations=[dict(requirement='__allowance__',status=outcome,observation=observation)]),k+'-obs')
    c.retrospective(TASK,'evaluate',dict(key='__allowance__',evaluation=dict(admission_event=g['admitted_event'],outcome_event=k+'-obs',result='ineffective' if outcome=='FAIL' else 'inconclusive',observation=observation,evidence=ev,quality511=dict(actual=observation,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Independent face and profile registration will resolve the beard.',prediction='Irregular curled locks along cheeks and jaw.',counterfactual='Reference registration can improve colour while the outline remains solid.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),k+'-evaluate')
