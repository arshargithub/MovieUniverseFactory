import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh556-beard')
with scope():
 auth=bind(D/'director.txt');route='sikh556-beard-source-flow'
 s=c.state(TASK);n=4
 f=D/'flow-grant.json'
 if not f.exists():
    write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(D/'director.txt').read_text().strip(),question='Bound four local corrections for direction-field grooming and source isolation.'))
 c.route_request(route,dict(text=(D/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='The director delegated the number of beard cycles. Retire the unsuccessful overlay method and bound the two-camera reconstruction.'))
 production_allowance.extend(c,TASK,route,bind(f),route+'-applied')
 for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
    a=load(D/('volume-'+name+'.json'));a['old_limit']=a['new_limit'];a['new_limit']+=n;f=D/('flow-'+name+'.json');write(f,a)
    c.governance(TASK,'allocation',dict(node=name,limit=a['new_limit'],authority=bind(f)),route+'-'+name)
 a=load(D/'allocation-last-slot.json');a.update(old_allocation=163,new_allocation=167);f=D/'flow-task.json';write(f,a)
 c.governance(TASK,'task_allocation',dict(task=TASK,allocation=167,authority=bind(f)),route+'-task')
 b=load(D/'beard-assignment.json');b['assignment']['limit']=4;b['scope']='Reference-direction fibre tracing and isolation of the rectangular under-ear hair boundary. Retire further whole-volume shaping. No changes to other head or wardrobe components.';f=D/'flow-assignment.json';write(f,b)
 c.governance(TASK,'exception',dict(assignment=b['assignment'],authority=bind(f)),route+'-assigned')
