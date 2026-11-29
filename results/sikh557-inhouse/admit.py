import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh557-inhouse');old=Path('results/sikh556-beard')
with scope():
    s=c.state(TASK);auth=bind(old/'director.txt');constraint=bind(D/'director.txt');route='sikh557-chin-interface'
    n=2;f=D/'grant.json'
    if not f.exists():write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(old/'director.txt').read_text().strip(),constraint=constraint,question='One local chin-interface test on retained C166 with one correction if needed.'))
    c.route_request(route,dict(text=(old/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='Apply the existing delegated beard cycles to the interface below the lip, excluding an artist-authored groom and preserving method retirements.'))
    production_allowance.extend(c,TASK,route,bind(f),route+'-extend')
    for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
        record=load(old/('strand-'+name+'.json'));record['old_limit']=record['new_limit'];record['new_limit']+=n
        f=D/(name+'.json');write(f,record);c.governance(TASK,'allocation',dict(node=name,limit=record['new_limit'],authority=bind(f)),route+'-'+name)
    record=load(old/'strand-task.json');record['old_allocation']=record['new_allocation'];record['new_allocation']+=n;f=D/'task.json';write(f,record)
    c.governance(TASK,'task_allocation',dict(task=TASK,allocation=record['new_allocation'],authority=bind(f)),route+'-task')
    record=load(old/'strand-assignment.json');record['assignment']['limit']=n;record['scope']='Local correction at C166 chin and lower-lip interface only. Whole shape and traced-growth method trials remain stopped.';f=D/'assignment.json';write(f,record);c.governance(TASK,'exception',dict(assignment=record['assignment'],authority=bind(f)),route+'-scope')
