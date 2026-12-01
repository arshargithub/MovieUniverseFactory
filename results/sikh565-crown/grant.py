from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh565-crown')
prior=Path('results/sikh563-groom')
with scope():
    s=c.state(TASK)
    route='sikh565-parent-grant';auth=bind(D/'director.txt');n=50;f=D/'grant.json'
    if not f.exists():write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(D/'director.txt').read_text().strip(),question='Fifty additional cycles, inclusive of tactical changes, on the existing recurring rider crown task.'))
    c.route_request(route,dict(text=(D/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='Apply explicit 50 additional cycles and preserve all prior work.' ))
    production_allowance.extend(c,TASK,route,bind(f),route+'-extend')
    for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
        rec=load(prior/(name+'.json'));rec['human_source']=auth;rec['old_limit']=rec['new_limit'];rec['new_limit']+=n
        f=D/(name+'.json');write(f,rec);c.governance(TASK,'allocation',dict(node=name,limit=rec['new_limit'],authority=bind(f)),route+'-'+name)
    rec=load(prior/'task.json');rec['human_source']=auth;rec['old_allocation']=rec['new_allocation'];rec['new_allocation']+=n
    f=D/'task.json';write(f,rec);c.governance(TASK,'task_allocation',dict(task=TASK,allocation=rec['new_allocation'],authority=bind(f)),route+'-task')
