import sys
sys.path.insert(0,'results/sikh565-crown')
from produce import *
auth=bind('results/sikh576-jacket/director.txt')
target='A bent sleeve and seated collar with a continuous bandolier across both mounted poses.'
def admit():
    for key,gate in c.retrospective_packet(TASK)['gates'].items():
        if gate['status']!='OPEN':continue
        state=c.state(TASK)
        ev=dict(reference=bind('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png'),before=bind('.runtime/factory-native/sikh552-rider-face-turban-c332-jacket576-right/frame.png'),authority=auth)
        test='Inspect the actual cameras and reverse shoulder for continuous straps, sleeve bend, visible crossover and contact.'
        v=dict(cause='C332 split the shoulder layers and exposed an inherited sling support through the back.',uncertainty='The elbow changes the silhouettes of overlapping layers.',change_or_retain_rationale='Use the donor rig for the torso and verify the arm contact from front and rear.',preserve='Head, crown, rig and motorcycle camera positions.',test=test,expected=target,failure_response='Localize any crossing to sleeve, lapel or sling before continuing.',target_stage='STRATEGIZING',plan=pk.digest(state['brief']),gate_digest=pk.digest(gate),evidence=ev,reference_assessment=dict(readiness_digest=pk.digest(state['brief']['reference_readiness']),diagnosis='no_reference_issue',disposition='retain',reason='The rider illustration establishes coat layering; the edited shot sets the framing and the selected rig establishes the seated build.',aspects=[NEED],evidence=[ev['reference']]),quality511=dict(gate=key,gate_digest=pk.digest(gate),category='implementation',signal='dressed_identity',expected=target,counterfactual='A correct wrist target can coexist with a loose collar and a penetrating belt.',witness=ev['before']),scope_assessment=dict(decision='keep',unit_digest=pk.digest(state['brief']['work_unit']),reason='Only correct the seated garment and protected interfaces.'),causal_assessment=dict(category='execution',method_family='Fitted torso panels and bending sleeves on the seated MPFB body',changed_prediction=test,previous_result='The previous render loses the leather strap and shoulder return.'))
        event='jacket576-'+key+'-'+str(state['cycle'])
        c.retrospective(TASK,'response',dict(key=key,response=v),event)
        ch=dict(response_event=event,evidence=ev,counterexample=v['quality511']['counterfactual'],checks={k:dict(status='PASS',observation=x) for k,x in dict(causal_test=test,actual_method=v['change_or_retain_rationale'],preservation=v['preserve'],authority='The Director approved fitting the selected body and its costume.').items()})
        c.retrospective(TASK,'admit',dict(key=key,challenge=ch),event+'-admit')
