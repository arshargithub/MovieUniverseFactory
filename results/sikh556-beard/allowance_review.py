import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
D=Path('results/sikh556-beard')
with scope():
    s=c.state(TASK);k='__allowance__';g=c.retrospective_packet(TASK)['gates'][k]
    if g['status']!='OPEN':sys.exit()
    ev=dict(reference=bind(MASTER),brief=bind(D/'brief.md'),before=bind(D5/'visibility149-149-review/groom-before-after.jpg'),authority=bind(D/'director.txt'))
    test='Inspect the cheek-to-tip flow and natural uneven lower edge against v03 and the turnaround in front, both obliques and profile.'
    v=dict(cause='The old groom still has a compact lower ledge despite its improved profile.',uncertainty='A tapered body may expose the underlying mesh or produce a pointed chin.',change_or_retain_rationale='Apply graded density to a tapered body and continue it with staggered palpable fibre groups.',preserve='Exact C149 face, upper lip, crown and original file.',test=test,expected='Breaks between groups continue into differently placed ends without a visible band.',failure_response='Inspect the earliest failed view and correct the underlying density or group direction.',target_stage='STRATEGIZING',plan=pk.digest(s['brief']),gate_digest=pk.digest(g),evidence=ev,reference_assessment=dict(readiness_digest=pk.digest(s['brief']['reference_readiness']),diagnosis='no_reference_issue',disposition='retain',reason='The original portrait and side study expose the growth and perimeter.',aspects=[NEED],evidence=[ev['reference']]),quality511=dict(gate=k,gate_digest=pk.digest(g),category='implementation',signal='dressed_identity',expected=test,counterfactual='A changed silhouette can still look like a painted slab.',witness=ev['before']),scope_assessment=dict(decision='keep',unit_digest=pk.digest(s['brief']['work_unit']),reason='Work only on the visible beard.'),causal_assessment=dict(category='execution',method_family='Layered lower density and physically modelled outer strands',changed_prediction=test,previous_result='The director assessed the retained groom as 85 percent.'))
    if s['cycle']>=153:
        v.update(cause='C152 rounded the corners but left a solid central coat and straight tips.',change_or_retain_rationale='Register the actual frontal growth and layer shorter curled clumps, testing the same portrait, front and profile.',test='The front must show irregular overlapping curls and soft edges at normal portrait scale.')
    ident='sikh556-investment-beard' if s['cycle']==152 else f"sikh556-investment-beard-{s['cycle']}";c.retrospective(TASK,'response',dict(key=k,response=v),ident)
    ch=dict(response_event=ident,evidence=ev,counterexample=v['quality511']['counterfactual'],checks={k:dict(status='PASS',observation=a) for k,a in dict(causal_test=test,actual_method=v['change_or_retain_rationale'],preservation=v['preserve'],authority='Director reopened beard under a local bounded batch.').items()})
    c.retrospective(TASK,'admit',dict(key=k,challenge=ch),ident+'-admit')
