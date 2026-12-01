from produce import *
import fit
slug='indigo565'
native=load(OUT/'textile565-c237-dress-run.json')['artifacts']['native']
desc='C237 carries the cotton through the root, but elongated pale glints from the painted rim appear on the far courses in the opposite quarter. Restrict the portrait projection to its supported surface; rebuild the reverse from the native side winding, filtering only highlights baked from the painted sky. Keep the exact C237 shape and root.'
def planned(*args):
    data=stages(*args);b=data['STRATEGIZING']['brief']
    for ref in [bind(here/'indigo-guide.npz'),bind(here/'reverse-cotton.npy')]:b['source_bindings'][ref['path']]=ref
    b['work_unit']['positive_criteria'][0]['failure']='Bulbous crest, rounded rear, blunt nape, or brow shelf. The separately registered shoulder and covering units govern the free panel.'
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return data
with scope():
    state=c.state(TASK)
    if state['cycle']==237:
        f=here/'textile-237-hold.json';write(f,dict(dressed_identity=False,observation=desc))
        ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(MASTER),review=bind(load(OUT/'textile565-c237-right-run.json')['artifacts']['frame']['path']),after=bind(f))
        for key,g in c.retrospective_packet(TASK)['gates'].items():
            if g['status']!='TESTING':continue
            event='sikh565-hold237'+key
            c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=key,status='FAIL',observation=desc)]),event+'-obs')
            c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=g['admitted_event'],outcome_event=event+'-obs',result='ineffective',observation=desc,evidence=ev,quality511=dict(actual=desc,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='The combined form and brow band should read at both quarters.',prediction=target,counterfactual='A flush forehead hem can still have a projecting upper lip.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+'-evaluate')
    spec=planned(native,change,slug,desc,[319,323]);b=spec['STRATEGIZING']['brief']
    if state['cycle']==237:c.revise(TASK,b,auth,desc,'sikh565-source-angle-limit')
    a=here/'indigo-assignment.json'
    if not a.exists():
        assign=load(here/'assignment.json')['assignment'];assign.update(limit=min(3,c.governance_status(TASK)['remaining']),recipes=[pk.digest(load(s['native_recipe']['path'])) for s in spec['STRATEGIZING']['steps']])
        write(a,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assign,scope=desc))
    c.governance(TASK,'exception',dict(assignment=load(a)['assignment'],authority=bind(a)),'sikh565-indigo-coverage')
    articulate.stages_for=planned;articulate.admit_change=admit;articulate.A=here/'director.txt'
    crown_plan.target=target;crown_plan.auth=auth
    old=fit.admit;fit.admit=lambda:old('indigo565')
    articulate.dispatch_stage(native,change,slug,desc,[319,323])
