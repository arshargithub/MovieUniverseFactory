import sys
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
import produce as prior
from produce import *
from movie_factory import production_allowance, ordered_units555
import fit
D=Path('results/sikh568-rider')
PREV=Path('results/sikh567-wrap-and-twirl')
auth=bind(D/'director.txt')
old_result=load(PREV/'end-of-grant.json')
parent=old_result['crown']['exact_native']
comparison=old_result['groom']['exact_native']
slug='twirlreliefbasegatherfringelocksgrainarcbendround567'
target='Full, naturally tapering lower beard sides and underside at the matched front and true side, preserving the C297 moustache, lip opening, face and fitted crown.'
reason=(D/'strategy.md').read_text()
edit=loft.RIDER554_EDITS[1]
def plan(*args):
    p=prior.stages(*args)
    b=p['STRATEGIZING']['brief']
    labels={'growth':'Stable downhill growth and lip opening','tips':'Tapered lifted moustache returns in both quarters','groom':'Breadth of the lower sides and full curved underside in actual front, hero and true side'}
    b.update(intent=target,audience_result=target,scope='Lower beard sides and the volume below the chin.')
    b['requirements'][0]['criterion']=target
    b['micro_unit555']=dict(unit='beard',definition=bind(crown_plan.new))
    b['work_unit'].update(id='rider_dressed_proof',primary_outcome=target,allowed_domains=['lower beard below registered frontal row 540'])
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Pointed or hollow underside, abruptly widened sides, widened upper hair, lip encroachment or floating hair.')
    b['production_contract397']['criteria'][0].update(anchor=target,cells=list(labels),invalidation='Any mouth, forehead, curl or crown change, pointed lower end or a hollow profile.')
    b['quality511']['evidence_conditions'][CRIT]={k:[dict(subject=v,frame=f,engine='CYCLES',view=rh.VIEW,width=768,height=768,samples=16) for f in (310,311,312)] for k,v in labels.items()}
    b['output_review485']['whole_form_cells']=[CRIT+':'+k for k in labels]
    b['learning_transfer517']['derivations'][0].update(observable_target=target,influence_regions=['lower sides','underside toward throat','moustache, skin, cloth controls'],mechanism=reason,applicability='Use face-registered front and true side to separate width from depth.',failure_probe='A broader front may still hide a steep narrow side profile.')
    b['parent_package554']['authority']=auth
    for r in [auth,parent,comparison,bind(D/'strategy.md'),bind(PREV/'lower-envelope-297.json'),old_result['groom']['critic']]:
        b['source_bindings'][r['path']]=r
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return p
def allocate():
    s=c.state(TASK)
    g=c.governance_status(TASK)
    with c.connect() as con: db=articulate.gov.snapshot(con)
    # Reserve a maximum through C398; keep previously authorized headroom.
    for key,limit in [('release01',1498),('trailer01',1498),('sikh-rider-identity',398),(FAMILY,398)]:
        old=db['nodes'][key]['limit']
        if old>=limit:continue
        f=D/(key+'.json')
        write(f,dict(decision='approve_governance_allocation',node=key,old_limit=old,new_limit=limit,human_source=auth))
        c.governance(TASK,'allocation',dict(node=key,limit=limit,authority=bind(f)),'sikh568-limit-'+key)
    limit=393 if s['max_corrections']>=398 else 295
    if g['spent']+g['remaining']<limit:
        f=D/f'task-{limit}.json';write(f,dict(decision='approve_task_allocation',task=TASK,old_allocation=g['spent']+g['remaining'],new_allocation=limit,human_source=auth))
        c.governance(TASK,'task_allocation',dict(task=TASK,allocation=limit,authority=bind(f)),f'sikh568-limit-task-{limit}')
def execute():
    s=c.state(TASK)
    packet=pk.task_packet(ROOT,load(OUT/'knowledge-task.json'));write(D/'packet.json',packet)
    assert packet['packet_digest']==s['direction']['knowledge_digest']
    if 'profile' not in crown_plan.views:crown_plan.views.insert(4,'profile')
    crown_plan.auth=auth;crown_plan.target=target
    spec=plan(parent,edit,slug,reason,[319,323]);b=spec['STRATEGIZING']['brief']
    with c.connect() as con: registered=ordered_units555.registered_package(c.root,con,s)
    assert registered[2][-1]['native']==parent and b['source_bindings'][parent['path']]==parent
    if s['cycle']==298:c.revise(TASK,b,auth,reason,'sikh568-lower-reconcile')
    if c.state(TASK)['max_corrections']<398:
        s=c.state(TASK);f=D/'extension.json'
        write(f,dict(decision='approve_additional_corrections',task=TASK,additional_corrections=398-s['max_corrections'],prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],director_reply=(D/'director.txt').read_text().strip(),human_source=auth,question='Top up existing correction headroom through C398 under 100 additional cycles from C298.'))
        route='sikh568-amendment'
        c.route_request(route,dict(text=(D/'director.txt').read_text(),operations=['code'],amendment_task=TASK,authority=bind(f),rationale='Retain historic failures and reserve only net additional headroom.'))
        production_allowance.extend(c,TASK,route,bind(f),route+'-extend')
        allocate()
        spec=plan(parent,edit,slug,reason,[319,323])
    assert c.state(TASK)['cycle']<=398
    assignment=dict(node=FAMILY,limit=1,acknowledges_retirement=True,operations=['construction','native_transport','review'],recipes=[pk.digest(load(x['native_recipe']['path'])) for x in spec['STRATEGIZING']['steps']],new_variants=False,renew_automatically=False)
    f=D/'lower-assignment.json';write(f,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assignment,scope=reason))
    c.governance(TASK,'exception',dict(assignment=assignment,authority=bind(f)),'sikh568-lower-proof')
    from runpy import run_path
    retro=run_path(str(PREV/'groom-admission.py'))['admit_groom']
    articulate.stages_for=plan;articulate.A=D/'director.txt'
    articulate.admit_change=lambda:retro(c,TASK,bind,target,bind(PREV/'moustache-target.jpg'),auth,slug,pk,NEED)
    original=fit.admit;fit.admit=lambda:original('sikh568-lower')
    articulate.dispatch_stage(parent,edit,slug,reason,[319,323])
if __name__=='__main__':
    with scope():
        allocate()
        execute()
