from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh556-beard')
with scope():
    s=c.state(TASK);route='sikh556-coat-recovery'
    error=bind('.runtime/factory-native/sikh552-rider-face-turban-c168-studycoat168-dress/worker-status.json')
    after=D/'coat168-not-tested.json';obs='The copied head already held all eight UV layers. Blender returned no output. Clear UV layers on the independent cheek copy and retry. The source head is immutable and no visual judgment is possible for cycle 168.'
    if not after.exists():write(after,dict(dressed_identity=False,observation=obs,error=error))
    for key in ['__requirements__','__allowance__']:
        g=c.retrospective_packet(TASK)['gates'][key]
        if g['status']!='TESTING':continue
        event=route+key
        ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(MASTER),after=bind(after),worker=error)
        c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=key,status='NOT_TESTED',observation=obs)]),event+'-obs')
        c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=g['admitted_event'],outcome_event=event+'-obs',result='inconclusive',observation=obs,evidence=ev,quality511=dict(actual=obs,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='A native hair coat retains the original two-view wave detail.',prediction='Natural lock structure on the fitted cheek and jaw.',counterfactual='The idea is untested when no native candidate exists.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+'-effect')
    auth=bind(D/'director.txt')
    if s['stage']=='EXECUTING':c.revise(TASK,s['brief'],auth,obs,route+'-replan')
    s=c.state(TASK);grant=D/'coat-grant.json'
    if not grant.exists():write(grant,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=1,prior_cycle=168,prior_max_corrections=168,human_source=auth,director_reply=(D/'director.txt').read_text().strip(),question='Use one local correction to recover the UV registration and render the untested coat.'))
    c.route_request(route,dict(text=(D/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(grant),rationale=obs))
    production_allowance.extend(c,TASK,route,bind(grant),route+'-applied')
    for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
        a=load(D/('flow-'+name+'.json'));a['old_limit']=a['new_limit'];a['new_limit']+=1
        f=D/('coat-'+name+'.json');write(f,a);c.governance(TASK,'allocation',dict(node=name,limit=a['new_limit'],authority=bind(f)),route+'-'+name)
    a=load(D/'flow-task.json');a.update(old_allocation=167,new_allocation=168);f=D/'coat-task.json';write(f,a);c.governance(TASK,'task_allocation',dict(task=TASK,allocation=168,authority=bind(f)),route+'-task')
    b=load(D/'flow-assignment.json');b['assignment']['limit']=1;b['scope']=obs;f=D/'coat-assignment.json';write(f,b);c.governance(TASK,'exception',dict(assignment=b['assignment'],authority=bind(f)),route+'-assigned')
