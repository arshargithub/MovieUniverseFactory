import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh556-beard')
with scope():
 auth=bind(D/'director.txt');route='sikh556-beard-source-volume'
 s=c.state(TASK);n=6
 f=D/'volume-grant.json'
 if not f.exists():
    write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(D/'director.txt').read_text().strip(),question='Second bounded local batch restricted to the two-view reference volume, its junctions and the independent review.'))
 c.route_request(route,dict(text=(D/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='The director delegated the number of beard cycles. Retire the unsuccessful overlay method and bound the two-camera reconstruction.'))
 production_allowance.extend(c,TASK,route,bind(f),route+'-applied')
 for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
    a=load(D/('allocation-'+name+'.json'));a['old_limit']=a['new_limit'];a['new_limit']+=n;f=D/('volume-'+name+'.json');write(f,a)
    c.governance(TASK,'allocation',dict(node=name,limit=a['new_limit'],authority=bind(f)),route+'-'+name)
 a=load(D/'allocation-last-slot.json');a.update(old_allocation=157,new_allocation=163);f=D/'volume-task.json';write(f,a)
 c.governance(TASK,'task_allocation',dict(task=TASK,allocation=163,authority=bind(f)),route+'-task')
 b=load(D/'beard-assignment.json');b['assignment']['limit']=6;b['scope']='Two-view beard volume and rooted edge blending. Retire the repeated outer-coat changes. No changes to other head or wardrobe components.';f=D/'volume-assignment.json';write(f,b)
 c.governance(TASK,'exception',dict(assignment=b['assignment'],authority=bind(f)),route+'-assigned')
