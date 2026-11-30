import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
source=Path('results/sikh561-jaw-lock');prior=source/'owner';D=source/'relief';old=Path('results/sikh556-beard')
with scope():
    s=c.state(TASK);auth=bind(old/'director.txt');constraint=bind(source/'director.txt');route='sikh561-visible-lock-relief'
    if s['stage']=='EXECUTING':c.revise(TASK,s['brief'],auth,'C184 proved the new hairs own the opaque-looking area at the junction. Return to C182, keep all backing, correct only the geometry of the visible lock, and stop if its overlapping ends still fail in both cameras.',route+'-replan')
    n=1;f=D/'grant.json'
    if not f.exists():write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(old/'director.txt').read_text().strip(),constraint=constraint,question='One local feasibility proof on the visible cheek. The unedited cheek, existing face, moustache and central beard remain controls.'))
    c.route_request(route,dict(text=(old/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='Apply the existing delegated beard cycles to the traced cheek taper and density transition, excluding an artist-authored groom and preserving method retirements.'))
    production_allowance.extend(c,TASK,route,bind(f),route+'-extend')
    for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
        record=load(prior/(name+'.json'));record['old_limit']=record['new_limit'];record['new_limit']+=n
        f=D/(name+'.json');write(f,record);c.governance(TASK,'allocation',dict(node=name,limit=record['new_limit'],authority=bind(f)),route+'-'+name)
    record=load(prior/'task.json');record['old_allocation']=record['new_allocation'];record['new_allocation']+=n;f=D/'task.json';write(f,record)
    c.governance(TASK,'task_allocation',dict(task=TASK,allocation=record['new_allocation'],authority=bind(f)),route+'-task')
    record=load(prior/'assignment.json');record['assignment']['limit']=n;record['scope']='One final owner-targeted correction, C182 visible fibres only. Smooth the common transverse relief and give the ends independent depth and paths. No propagation from a failed proof.';f=D/'assignment.json';write(f,record);c.governance(TASK,'exception',dict(assignment=record['assignment'],authority=bind(f)),route+'-scope')
