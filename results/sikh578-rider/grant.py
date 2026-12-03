"""Apply the Director's single 50-cycle top-up to the already active rider."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
from movie_factory import production_allowance, production_governance as gov

d=Path('results/sikh578-rider')
auth=p.bind(d/'director.txt')
def frozen(name,data):
    dest=d/name
    if dest.exists():
        if p.load(dest)!=data:raise ValueError('Grant record differs: '+name)
    else:p.write(dest,data)
    return p.bind(dest)

with p.scope():
    c=p.c;task=p.TASK;s=c.state(task)
    if s['max_corrections']==398:
        assert s['stage']=='BRIEFING' and s['planning_step']=='GROUNDING'
        extension=frozen('extension.json',dict(decision='approve_additional_corrections',task=task,
            additional_corrections=50,prior_cycle=s['cycle'],prior_max_corrections=398,checkpoint_prior_ceiling=398,
            director_reply=(d/'director.txt').read_text().strip(),human_source=auth,
            question='Add fifty local cycles to the recurring rider, preserving the active scope, histories and method limits.'))
        route='sikh578-authority-amendment'
        c.route_request(route,dict(text=(d/'director.txt').read_text().strip(),operations=['code'],amendment_task=task,authority=extension,rationale='Record fifty additional cycles on the same task.'))
        production_allowance.extend(c,task,route,extension,route+'-apply')
    s=c.state(task)
    assert s['max_corrections']==448 and s['allowance_authority']==p.bind(d/'extension.json')
    with c.connect() as con:db=gov.snapshot(con)
    for node,prior in [('release01',1498),('trailer01',1498),('sikh-rider-identity',398),('sikh-rider-facebuilder-fit',398)]:
        old=db['nodes'][node]['limit']
        if old==prior+50:continue
        assert old==prior,(node,old)
        ref=frozen(node+'.json',dict(decision='approve_governance_allocation',node=node,old_limit=prior,new_limit=prior+50,human_source=auth))
        c.governance(task,'allocation',dict(node=node,limit=prior+50,authority=ref),'sikh578-allocate-'+node)
    g=c.governance_status(task);allocated=g['spent']+g['remaining']
    if allocated==393:
        ref=frozen('task-through448.json',dict(decision='approve_task_allocation',task=task,old_allocation=393,new_allocation=442,human_source=auth))
        c.governance(task,'task_allocation',dict(task=task,allocation=442,authority=ref),'sikh578-task')
    g=c.governance_status(task)
    with c.connect() as con:checkpoint=gov.snapshot(con)['checkpoint_tasks'][task]
    assert g['spent']+g['remaining']==442 and checkpoint['rule']['ceiling']==448
    ref=frozen('grant-receipt.json',dict(task=task,cycle=s['cycle'],max_corrections=448,
        checkpoint_ceiling=448,allocated=442,spent=g['spent'],remaining=g['remaining'],window=checkpoint['window']['id'],
        authority=p.bind(d/'extension.json'),additional=50))
    print(p.load(ref['path']))
