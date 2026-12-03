from pathlib import Path
import sys,json
sys.path.insert(0,'results/sikh565-crown')
import produce as p
from movie_factory import retrospective as retro,production_knowledge as pk
from contextlib import closing
D=Path('results/sikh578-rider');n=365;folder=Path('results/sikh577-drape/c365-matched')
with p.scope():
    s=p.c.state(p.TASK)
    with closing(p.c.connect()) as con:
        event='native-review:'+p.TASK+f'-c{n}-drape577-front'
        key='native-release:'+p.TASK+f'-c{n}-drape577-front'
        b=json.loads(con.execute('select state from events where task=? and event_id=?',(p.TASK,key)).fetchone()[0])['brief']
        trials={v['key']:k for k,v in retro.fresh(con,s)['interventions'].items() if v['effect_required'] and 'result' not in v and v['plan']==pk.digest(b)}
    if trials:
        path=D/f'judged-brief-{n}.json';p.write(path,b)
        judge=D/f'c{n}-complete-references'
        if not (judge/'independent/receipt.json').exists():judge=folder
        record=judge/'independent/receipt.json'
        if not record.exists():record=judge/'independent/unsealed.json'
        text='C365 cleared the jacket at the bars and far ear after the lower armhole correction. The dependent shamla and full dressed identity are still untested. Retain the actual coat clearance separately.'
        ev={}
        for name,src in [('before','results/sikh568-rider/c307-surface/independent/receipt.json'),('after',record)]:
            w=D/f'{name}-observation-{n}.json';p.write(w,dict(dressed_identity=False,ref=p.bind(src),observation=text));ev[name]=p.bind(w)
        eid=f'outer578-meta-{n}'
        p.c.retrospective(p.TASK,'outcome',dict(prior_plan527=p.bind(path),prior_admissions527=list(trials.values()),role='diagnostic',attempt=eid,evidence=ev,observations=[dict(requirement=k,status='NOT_TESTED',observation=text) for k in trials]),eid)
        for k,i in trials.items():
            a=dict(admission_event=i,outcome_event=eid,result='inconclusive',observation=text,evidence=ev,quality511=dict(actual=text,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='The single released panel seats against the shoulder.',prediction='Ear, shoulder and hem read together.',counterfactual='A change of silhouette alone does not establish identity.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))
            p.c.retrospective(p.TASK,'evaluate',dict(key=k,evaluation=a),eid+k+'-effect')
