import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh559-chin');prior=Path('results/sikh558-silhouette');old=Path('results/sikh556-beard')
with scope():
    s=c.state(TASK);auth=bind(old/'director.txt');constraint=bind(D/'director.txt');route='sikh559-profile'
    n=1;f=D/'grant.json'
    if not f.exists():write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(old/'director.txt').read_text().strip(),constraint=constraint,question='Carry forward the remaining slot and reserve one additional local correction to the same groom under existing delegated authority.'))
    c.route_request(route,dict(text=(old/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='Apply the existing delegated beard cycles to the profile chin break and hanging locks, excluding an artist-authored groom and preserving method retirements.'))
    production_allowance.extend(c,TASK,route,bind(f),route+'-extend')
    for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
        record=load(prior/(name+'.json'));record['old_limit']=record['new_limit'];record['new_limit']+=n
        f=D/(name+'.json');write(f,record);c.governance(TASK,'allocation',dict(node=name,limit=record['new_limit'],authority=bind(f)),route+'-'+name)
    # Retain the current task allocation, which already has one unused reservation.
    record=load(prior/'assignment.json');record['assignment']['limit']=1;record['scope']='Director approved the proposed chin transition. Preserve the C174 frontal outline and width. Run profile-first depth proof, with one local follow-up for a diagnosed regression if warranted. Preserve existing method retirements.';f=D/'assignment.json';write(f,record);c.governance(TASK,'exception',dict(assignment=record['assignment'],authority=bind(f)),route+'-scope')
