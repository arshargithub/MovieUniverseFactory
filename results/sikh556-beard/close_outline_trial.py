import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
with scope():
    key='__allowance__'
    admission='sikh556-investment-beard-admit'
    from movie_factory import retrospective
    with closing(c.connect()) as con:g=retrospective.snapshot(con,TASK)['interventions'][admission]
    k='sikh556-outline-investment-result'
    ev={'before':bind(OUT/'first-dress-visible-rejection.json'),'reference':bind(MASTER),'after':bind(D5/'lockfall151-c152-held.json'),'comparison':bind(Path('results/sikh556-beard/lockfall151-comparison.jpg'))}
    text='The matched reference comparison shows a better lower outline, but a sheet of dark hair with pointed tips failed the intended irregular lock breakup.'
    with closing(c.connect()) as con:
        old=json.loads(con.execute("SELECT state FROM events WHERE task=? AND json_extract(state,'$.cycle')=152 AND json_extract(state,'$.stage')='EXECUTING' ORDER BY seq DESC LIMIT 1",(TASK,)).fetchone()[0])['brief']
    assert pk.digest(old)==g['plan']
    p=Path('results/sikh556-beard/c152-brief.json');write(p,old)
    e=k+'-historical'
    c.note_unmeasured_historical_scope(TASK,bind(p),'sikh555-lockfall151-152-rejected-obs',ev,e,keys=[key])
    c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=admission,outcome_event=e+':observation',result='inconclusive',observation=text,evidence=ev,quality511=dict(actual=text,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Tapering the outer fibres and rounding the shape should resolve the groom.',prediction='Irregular curled locks along cheeks and jaw.',counterfactual='A rounder outline could still look solid.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),k+'-evaluate')
