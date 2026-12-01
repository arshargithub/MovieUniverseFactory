from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
from movie_factory import production_allowance
D=Path('results/sikh563-groom')
prior=Path('results/sikh562-groom')
with scope():
    s=c.state(TASK)
    packet=pk.task_packet(ROOT,load(OUT/'knowledge-task.json'))
    before=load(prior/'packet.json')
    assert {k for k in packet if packet[k]!=before.get(k)} <= {'current_authority511','packet_digest'}
    write(D/'packet.json',packet)
    if s['direction']['knowledge_digest']!=packet['packet_digest']:
        s=c.reground(TASK,s['direction']['context_sources'],s['direction']['knowledge_task'],packet['packet_digest'],'Verified C219 and release 562: reopen opposite far side and moustache direction on the same actor.',TASK+'-reground563')
    route='sikh563-parent-grant';auth=bind(D/'director.txt');n=50;f=D/'grant.json'
    if not f.exists():write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=n,prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],human_source=auth,director_reply=(D/'director.txt').read_text().strip(),question='Fifty additional cycles, inclusive of tactical changes, on the existing recurring rider beard task.'))
    c.route_request(route,dict(text=(D/'director.txt').read_text().strip(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='Apply explicit 50 additional cycles and preserve all prior work.' ))
    production_allowance.extend(c,TASK,route,bind(f),route+'-extend')
    for name in ['release01','trailer01','sikh-rider-identity','sikh-rider-facebuilder-fit']:
        rec=load(prior/(name+'.json'));rec['human_source']=auth;rec['old_limit']=rec['new_limit'];rec['new_limit']+=n
        f=D/(name+'.json');write(f,rec);c.governance(TASK,'allocation',dict(node=name,limit=rec['new_limit'],authority=bind(f)),route+'-'+name)
    rec=load(prior/'task.json');rec['human_source']=auth;rec['old_allocation']=rec['new_allocation'];rec['new_allocation']+=n-1
    f=D/'task.json';write(f,rec);c.governance(TASK,'task_allocation',dict(task=TASK,allocation=rec['new_allocation'],authority=bind(f)),route+'-task')
    rec=load(prior/'assignment.json');rec['human_source']=auth;rec['assignment']['limit']=n;rec['scope']='Regional neighbouring growth including short undercoat, overlapping longer groups, moustache and frontal integration as warranted. Preserve history, face and turban, and use internal diagnosis and tactical changes within 50 finite slots. No repeats of retired single-lock additions or cutout variants.'
    f=D/'assignment.json';write(f,rec);c.governance(TASK,'exception',dict(assignment=rec['assignment'],authority=bind(f)),route+'-scope')
