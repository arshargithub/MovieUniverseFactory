from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh552-head').resolve()))
from articulate import *
D=Path('results/sikh553-rider-beard')
with scope():
    parent=load(OUT/'cheek-c21-dress-run.json')['artifacts']['native']
    reason='Replace the beard outline with asymmetrically flowing, separating wavy locks and verify the covered and released actor.'
    old=stages_for(parent,loft.GROOM_EDITS[1],'waves',reason,list(range(319,336)))['STRATEGIZING']['brief']
    g=c.retrospective_packet(TASK)['gates']['__requirements__']
    assert g['plan']==pk.digest(old)
    dest=D/'failed-c22-brief.json';dest.write_text(json.dumps(old,indent=2)+'\n')
    worker=bind('.runtime/factory-native/sikh552-rider-face-turban-c22-waves-dress/worker-status.json')
    e='sikh553-unmeasured-c22'
    c.note_unmeasured_historical_scope(TASK,bind(dest),'worker:'+TASK+'-c22-waves-dress',{'failed_worker':worker},e)
    text='Worker failed its surface-anchor assertion before saving or rendering. Artistic effectiveness could not be observed.'
    p=D/'c22-not-observable.json';p.write_text(json.dumps(dict(dressed_identity=False,reason=text,worker=worker),indent=2)+'\n')
    ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),after=bind(p),failed_worker=worker)
    c.retrospective(TASK,'evaluate',dict(key='__requirements__',evaluation=dict(admission_event=g['admitted_event'],outcome_event=e+':observation',result='inconclusive',
        observation=text,evidence=ev,quality511=dict(actual=text,signal='dressed_identity',witness=ev['after']),
        intervention517=dict(category='implementation',hypothesis='Registered meridians anchor actual jaw growth.',prediction='A frontal and oblique proof can be rendered.',counterfactual='An empty derivative supplies no visual judgment.',signal='dressed_identity',
        before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),e+'-closed')
