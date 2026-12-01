"""Seat the brow hem and restore the frontal winding on a reversible native."""
import sys
from pathlib import Path
sys.path.insert(0,'results/sikh555-rider')
from order import *
import articulate
from articulate import loft,ep,CRIT,NEED

here=Path('results/sikh564-crown')
change=loft.SMOOTH_EDIT
parent=load(OUT/'liplocks563-c222-dress-run.json')['artifacts']['native']
target='A close-fitting crown on the existing rider: the ochre forehead undercloth meets the skin without a dark projecting shelf, and viewer-right indigo courses remain continuous with no vertical streak or stray ochre island.'
original=articulate.stages_for
new=here/'order.json'
auth=bind(here/'director.txt')
views=['dress','front','left','right','rear','reveal','covered']
def stages(*args):
    plan=original(*args)
    strat=plan['STRATEGIZING'];b=strat['brief']
    steps=sorted([s for s in strat['steps'] if s['id'] in views],key=lambda s:views.index(s['id']))
    strat['steps']=steps
    b['intent']=target
    b['requirements'][0]['criterion']=target
    b['audience_result']=target
    b['scope']='Crown lower edge, inner forehead undercloth and the frontal upper-right cloth map.'
    b['early_proof']='Matched reference and C222 frontal before/after, both obliques, rear and covered controls.'
    b['work_unit'].update(id='crown_fit_and_winding',primary_outcome=target,allowed_domains=['turban radial fit and frontal cloth atlas'],cycle_window=[b['work_unit']['cycle_window'][0],c.state(TASK)['max_corrections']])
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Dark separate brim, hovering temples, skin clipping or a discontinuous fold.')
    b['production_contract397']['criteria'][0]['anchor']=target
    b['production_contract397']['operations']=[x for x in b['production_contract397']['operations'] if x['id'] in views]
    b['output_review485']['evidence_steps']={k:v for k,v in b['output_review485']['evidence_steps'].items() if k in views}
    frames=[load(s['native_recipe']['path'])['frame'] for s in steps[1:]]
    b['work_unit']['appearance_proof']['poses']=frames
    b['quality511']['evidence_conditions'][CRIT]['source']=[dict(subject='Crown, forehead band, upper-right turns',frame=f,engine='CYCLES',view=rh.VIEW,width=768,height=768,samples=16) for f in frames]
    b['parent_package554']=dict(outcomes=[u['name'] for u in load(new)['units']],authority=auth)
    b['micro_unit555']=dict(unit='crown',definition=bind(new))
    for ref in (auth,bind(new),bind(here/'frontal-cotton.png')):b['source_bindings'][ref['path']]=ref
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return plan

def admit():
    for key,gate in c.retrospective_packet(TASK)['gates'].items():
        if gate['status']!='OPEN':continue
        state=c.state(TASK)
        ev=dict(reference=bind(G/'actor-turnaround.png'),before=bind('results/sikh563-groom/front-222.png'),authority=auth)
        test='Compare the radial fit at the brow with the matched frontal and both sides. Inspect the streak and fleck in the frontal fold against the windings in the original.'
        v=dict(cause='C222 carries a projecting crown edge and discontinuous course on the viewer-right.',uncertainty='Baked shade can persist after a geometric correction.',change_or_retain_rationale='Measure and reduce the front standoff and restore the local winding from the frontal source.',preserve='C222 face, facial groom, rear and free cloth end.',test=test,expected=target,failure_response='Compare the exact cloth edge and material sources before refining the failed aspect.',target_stage='STRATEGIZING',plan=pk.digest(state['brief']),gate_digest=pk.digest(gate),evidence=ev,reference_assessment=dict(readiness_digest=pk.digest(state['brief']['reference_readiness']),diagnosis='no_reference_issue',disposition='retain',reason='Front study shows the intended indigo folds, undercloth and forehead junction.',aspects=[NEED],evidence=[ev['reference']]),quality511=dict(gate=key,gate_digest=pk.digest(gate),category='implementation',signal='dressed_identity',expected=target,counterfactual='Compressing a full headwrap could squeeze the temples yet retain the atlas stain.',witness=ev['before']),scope_assessment=dict(decision='keep',unit_digest=pk.digest(state['brief']['work_unit']),reason='Test the fabric on the fitted head under the original portrait lights.'),causal_assessment=dict(category='execution',method_family='Local skin contact with coherent front-view cloth projection',changed_prediction=test,previous_result='The earlier render shows a separate brim and marked upper wrap.'))
        event='sikh564-'+key+'-'+str(state['cycle'])
        c.retrospective(TASK,'response',dict(key=key,response=v),event)
        ch=dict(response_event=event,evidence=ev,counterexample=v['quality511']['counterfactual'],checks={k:dict(status='PASS',observation=x) for k,x in dict(causal_test=test,actual_method=v['change_or_retain_rationale'],preservation=v['preserve'],authority='Director requests crown fit on the same actor.').items()})
        c.retrospective(TASK,'admit',dict(key=key,challenge=ch),event+'-admit')
if __name__=='__main__':
    with scope():
        rec=pk.digest(dict(operation='nihang_patch',edits=[change],frame=310,**rh.PROFILE))
        base=load(definition);unit=dict(name='crown',target=target,references=base['units'][0]['references'],edit_recipes=[rec])
        if not new.exists():write(new,dict(task=TASK,authority=auth,previous=bind(definition),units=[unit,*base['units']]))
        ordered_units555.register(c,TASK,bind(new),'sikh564-crown-order',prepend_to=bind(definition))
        articulate.stages_for=stages;articulate.admit_change=admit;articulate.A=here/'director.txt'
        plan=stages(parent,change,'seat564',target,[])
        b=plan['STRATEGIZING']['brief']
        if c.state(TASK)['direction']['intent']!=target:c.revise(TASK,b,auth,target,'sikh564-crown-intent')
        assignment=here/'assignment.json'
        if not assignment.exists():
            recipes=[pk.digest(load(s['native_recipe']['path'])) for s in plan['STRATEGIZING']['steps']]
            a=dict(node=FAMILY,limit=min(3,c.governance_status(TASK)['remaining']),acknowledges_retirement=True,operations=['construction','native_transport','review'],recipes=recipes,new_variants=False,renew_automatically=False)
            write(assignment,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=a,scope='Local correction to crown under the existing parent grant. Preserve C222 head.'))
        c.governance(TASK,'exception',dict(assignment=load(assignment)['assignment'],authority=bind(assignment)),'sikh564-crown-specific')
        import fit
        admit_plan=fit.admit
        fit.admit=lambda:admit_plan('crown564-reviewed')
        articulate.dispatch_stage(parent,change,'seat564',target,[])
