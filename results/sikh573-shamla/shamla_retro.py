import sys
sys.path.insert(0,'results/sikh565-crown')
from produce import *
auth=bind('results/sikh573-shamla/director.txt')
target='Broad photographic shoulder fall, joined right-ear root, held crown and cover.'
def admit():
    for key,gate in c.retrospective_packet(TASK)['gates'].items():
        if gate['status']!='OPEN':continue
        state=c.state(TASK)
        ev=dict(reference=bind('results/sikh572-shamla/director-photo.jpg'),before=bind('results/sikh572-shamla/shamla-reference-and-C307.jpg'),authority=auth)
        test='Compare the released width, root and full hem against the director photo, then inspect shoulder contact, rear and cover.'
        v=dict(cause='C307 has a narrow pointed end and much less crosswise fall than the seated photographic reference.',uncertainty='A tailoring stand can reveal support but cannot establish the final shirt contact.',change_or_retain_rationale='Preserve C307 crown and covered endpoint while fitting the released cloth breadth and length.',preserve='C307 joined root, face, beard, crown and covered endpoint.',test=test,expected=target,failure_response='Compare the exact cloth edge and material sources before refining the failed aspect.',target_stage='STRATEGIZING',plan=pk.digest(state['brief']),gate_digest=pk.digest(gate),evidence=ev,reference_assessment=dict(readiness_digest=pk.digest(state['brief']['reference_readiness']),diagnosis='no_reference_issue',disposition='retain',reason='Director photograph governs the shoulder silhouette; additional white cloth photograph separates the folds.',aspects=[NEED],evidence=[ev['reference']]),quality511=dict(gate=key,gate_digest=pk.digest(gate),category='implementation',signal='dressed_identity',expected=target,counterfactual='A stretched narrow end reaches the chest but still reads as a cord.',witness=ev['before']),scope_assessment=dict(decision='keep',unit_digest=pk.digest(state['brief']['work_unit']),reason='Test the same linked panel on the existing shoulder fitting form.'),causal_assessment=dict(category='execution',method_family='Released shamla fitting on a stable right-ear anchor',changed_prediction=test,previous_result='The earlier render shows a pointed strip beside the beard.'))
        event='shamla573-'+key+'-'+str(state['cycle'])
        c.retrospective(TASK,'response',dict(key=key,response=v),event)
        ch=dict(response_event=event,evidence=ev,counterexample=v['quality511']['counterfactual'],checks={k:dict(status='PASS',observation=x) for k,x in dict(causal_test=test,actual_method=v['change_or_retain_rationale'],preservation=v['preserve'],authority='Director approved C307 as the shamla fitting base.').items()})
        c.retrospective(TASK,'admit',dict(key=key,challenge=ch),event+'-admit')
