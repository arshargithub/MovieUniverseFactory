from produce import *
import fit
slug='shell565'
native=load(OUT/'layer565-c242-dress-run.json')['artifacts']['native']
desc='The stronger planar correction exposed broken ridges across the front that the builder rejects. Inspect which surfaces are actually visible and count reversed surface regions. Re-sample the crown as a single monotone radial shell, retaining the existing cloth end, covered state and original seam.'
def planned(*args):
    data=stages(*args);b=data['STRATEGIZING']['brief']
    for ref in [bind(here/'hem565-241-review/temple.jpg'),bind(here/'hem565-241-review/independent/raw.json'),bind(here/'indigo-guide.npz'),bind(here/'reverse-cotton.npy'),bind(OUT/'pressed565-c240-dress-run.json')]:b['source_bindings'][ref['path']]=ref
    b['work_unit']['positive_criteria'][0]['failure']='Bulbous crest, rounded rear, blunt nape, or brow shelf. The separately registered shoulder and covering units govern the free panel.'
    b['output_review485']['whole_form_cells']=[CRIT+':'+cell for cell in ('source','portrait_form','opposite_form')]
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return data
with scope():
    state=c.state(TASK)
    if state['cycle']==242:
        f=here/'layer-242-hold.json';write(f,dict(dressed_identity=False,observation=desc))
        ev=dict(before=bind(OUT/'first-dress-visible-rejection.json'),reference=bind(MASTER),review=bind(load(OUT/'layer565-c242-right-run.json')['artifacts']['frame']['path']),after=bind(f))
        for key,g in c.retrospective_packet(TASK)['gates'].items():
            if g['status']!='TESTING':continue
            event='sikh565-hold242'+key
            c.retrospective(TASK,'outcome',dict(role='diagnostic',attempt=event,evidence=ev,observations=[dict(requirement=key,status='FAIL',observation=desc)]),event+'-obs')
            c.retrospective(TASK,'evaluate',dict(key=key,evaluation=dict(admission_event=g['admitted_event'],outcome_event=event+'-obs',result='ineffective',observation=desc,evidence=ev,quality511=dict(actual=desc,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='The combined form and brow band should read at both quarters.',prediction=target,counterfactual='A flush forehead hem can still have a projecting upper lip.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))),event+'-evaluate')
    spec=planned(native,change,slug,desc,[319,323]);b=spec['STRATEGIZING']['brief']
    if state['cycle']==242:c.revise(TASK,b,auth,desc,'sikh565-regular-shell')
    a=here/'shell-assignment.json'
    if not a.exists():
        assign=load(here/'assignment.json')['assignment'];assign.update(limit=min(3,c.governance_status(TASK)['remaining']),recipes=[pk.digest(load(s['native_recipe']['path'])) for s in spec['STRATEGIZING']['steps']])
        write(a,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assign,scope=desc))
    c.governance(TASK,'exception',dict(assignment=load(a)['assignment'],authority=bind(a)),'sikh565-shell-coverage')
    articulate.stages_for=planned;articulate.admit_change=admit;articulate.A=here/'director.txt'
    crown_plan.target=target;crown_plan.auth=auth
    old=fit.admit;fit.admit=lambda:old('shell565')
    articulate.dispatch_stage(native,change,slug,desc,[319,323])
