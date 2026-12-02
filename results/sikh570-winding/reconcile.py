"""Close the unexecuted earlier plan using its historical controller brief and actual failure."""
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
from movie_factory import retrospective as retro,production_knowledge as pk
from pathlib import Path
import json
from contextlib import closing
D=Path('results/sikh570-winding')
with p.scope():
    s=p.c.state(p.TASK)
    with closing(p.c.connect()) as con:
        trials={k:v for k,v in retro.fresh(con,s)['interventions'].items() if v['effect_required'] and 'result' not in v and v['plan']!=pk.digest(s['brief'])}
        records=con.execute('select state from events where task=? order by seq desc',(p.TASK,))
        plans={}
        for (raw,) in records:
            st=json.loads(raw);b=st.get('brief')
            if b and st['stage']=='EXECUTING' and any(pk.digest(b)==v['plan'] for v in trials.values()):
                plans[pk.digest(b)]=(st['cycle'],b)
                if len(plans)==len({v['plan'] for v in trials.values()}):break
        records.close()
    for digest,(n,b) in plans.items():
        print('historical',n,flush=True)
        filename=D/f'historical-{n}.json';p.write(filename,b)
        log={310:'render.log',311:'render311.log'}[n]
        ev={'before':p.bind('results/workflow569/winding-window.json'),'after':p.bind(D/log)}
        msg='Pre-dispatch admission rejected this exact plan before it reached Blender. The asset was untested. The new plan binds the ordered winding unit and its native operation.'
        eid=f'winding570-unexecuted-{n}'
        p.c.note_undispatched_historical_plan506(p.TASK,p.bind(filename),n,ev,eid,admission_window=dict(start='winding570-replan-original',admission='sikh552-rider-face-turban-winding570-admission-challenge-9780e95d4af4'))
        for name,source in list(ev.items()):
            witness=D/f'{name}-cycle{n}-evidence.json'
            p.write(witness,dict(dressed_identity=False,source=source,observation=msg))
            ev[name]=p.bind(witness)
        for i,v in trials.items():
            if v['plan']!=digest:continue
            k=v['key']
            a=dict(admission_event=i,outcome_event=eid+':observation',result='inconclusive',observation=msg,evidence=ev,quality511=dict(actual=msg,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Admitting the winding would permit frontal and rear proof.',prediction='The actual derivative would be available to judge.',counterfactual='No registered render cannot discriminate winding shapes.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))
            p.c.retrospective(p.TASK,'evaluate',dict(key=k,evaluation=a),eid+k+'-effect')
