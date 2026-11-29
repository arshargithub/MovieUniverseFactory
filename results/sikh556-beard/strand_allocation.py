import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh556-beard')
with scope():
 auth=bind(D/'director.txt');route='sikh556-beard-fibre-volume'
 s=c.state(TASK);n=2
 if s['stage']=='EXECUTING':c.revise(TASK,s['brief'],auth,'Retire projected shells after C169. Make one whole-fibre proof and at most one adjustment for continuity, preserving the previous method failures.',route+'-replan')
 f=D/'strand-grant.json'
 if not f.exists():
    write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(D/'director.txt').read_text().strip(),question='Bound a volumetric strand-only groom proof and one local adjustment.'))
 c.route_request(route,dict(text=(D/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='The director delegated the number of beard cycles. Retire opaque envelopes and projection. Test volumetric hair without a visible underlying beard shell.'))
 production_allowance.extend(c,TASK,route,bind(f),route+'-applied')
 for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
    a=load(D/('coat-'+name+'.json'));a['old_limit']=a['new_limit'];a['new_limit']+=n;f=D/('strand-'+name+'.json');write(f,a)
    c.governance(TASK,'allocation',dict(node=name,limit=a['new_limit'],authority=bind(f)),route+'-'+name)
 a=load(D/'allocation-last-slot.json');a.update(old_allocation=168,new_allocation=170);f=D/'strand-task.json';write(f,a)
 c.governance(TASK,'task_allocation',dict(task=TASK,allocation=170,authority=bind(f)),route+'-task')
 b=load(D/'beard-assignment.json');b['assignment']['limit']=n;b['scope']='One volumetric root-to-tip groom with no opaque lower beard, checked from front, profile, and both cheeks. Permit at most one local repair. Stop if this fails in substantially the same way as the layered methods.';f=D/'strand-assignment.json';write(f,b)
 c.governance(TASK,'exception',dict(assignment=b['assignment'],authority=bind(f)),route+'-assigned')
