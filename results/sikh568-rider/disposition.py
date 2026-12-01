"""Retain both visual verdicts and reserve the unused authority after the method stop."""
from lower import *
import review
n=309
folder=D/'c309-surface'
critic=folder/'independent'
report=load(critic/'raw.json')['result']
verdicts={cell['id']:cell['status'] for cell in report['cells']}
with scope():
    state=c.state(TASK);p=c.governance_status(TASK)
    assert state['cycle']==n and p['decision']=='STOP_AND_REALLOCATE'
    assert p['blocked_features'] and not p['retirement']
    native=load(folder/'technical.json')['native']
    assert bind(native['path'])==native
    checks=dict(task=TASK,cycle=n,candidate={'native':native},independent_critic_request=load(critic/'request.json')['request'],
       internal=dict(status='FAIL',report=bind(folder/'builder-review.json'),observation='The left temple facing ends in a broad dark pad. The opposite ear edge has short, sharp tabs. The retained studio groom and forehead interface can be inspected independently.'),
       independent=dict(status='FAIL',response=bind(critic/'raw.json'),verdicts=verdicts,scope='Static frontal, side, rear and quarter images of the exact C309 crown.',observation=report['outcome_review517']['observation']))
    if not (critic/'receipt.json').is_file():
        checks['independent']['registration']='REVIEW485_UNSEEN_CANNOT_PASS'
    write(D/'stopped-reviews.json',checks)
    governance=dict(decision=p['decision'],blocked=p['blocked_features'],feature_age=p['feature_age'],recorded_proofs=p['proof_stamps'],remaining=p['remaining'],maximum_numbered_cycle=state['max_corrections'],retirements=p['retirement'],last_native=n,
        actual_visible_progress='Earlier separate visual receipts exist but the feature ledger shows historical-baseline for all three broad features. This is not evidence of 305 cycles without visual improvement.',
        grant_handling='The C299–309 run used one-cycle exception records backed by the general extension. They did not constitute fresh exact Director assignments overriding the feature-age stop. Do not issue any further such exceptions. Preserve all actual charges and results.')
    write(D/'method-stop.json',governance)
    package=state['brief']['parent_package554']
    reason='Controller has a capability-wide stop on the three tracked features. No fresh general extension, family rename or self-issued exception can override it. The illustrated brow and two earside edges require a structural choice.'
    alt=['Retain C307 as provisional appearance for blocking, with visible defects outstanding.','Replace the outer shell in a separately allocated proof of physically overlapped winding and retain the accepted head and moustache.','Further dye and local rim deformations tested; they traded one visible angle against the other.']
    decision=dict(owner='director',consequence='Keep the exposed head provisional or replace its turban construction before character assembly.',alternatives=alt,recommendation=alt[1],scope='One native winding proof from the frontal, true side and original portrait, including 3D heading, ear clearance and valid attached free-end geometry. Compare matte geometry before surfacing. Use up to six of the existing slots and stop if both temple contours and the continuous side winding cannot coexist.',new_spending=0)
    write(D/'reallocation-choice.json',decision)
    rows={'crown':dict(action='material_choice',reason=reason,evidence=bind(folder/'builder-review.json'),alternatives_examined=alt),
          'beard':dict(action='external_blocker',reason='The lower beard improvement remains saved, but the required same-native integrated critic follows crown clearance.',evidence=bind(PREV/'lower-envelope-309.json'),alternatives_examined=['Verified lower contour and frozen lip regions on the rendered native. A separate groom clearance cannot substitute for a cleared input.']),
          'shoulder':dict(action='external_blocker',reason='Draping on the clothed actor depends on a stable tied end attached to the final wrap.',evidence=bind(D/'scope.json'),alternatives_examined=['Release/reveal controls rendered with existing end as a regression guard.']),
          'cover':dict(action='external_blocker',reason='The moving face cover depends on the selected crown, end construction and dressed shoulder.',evidence=bind(D/'scope.json'),alternatives_examined=['The existing covered pose was retained. It cannot prove an animated uncover on an unresolved crown.'])}
    write(D/'parent-disposition.json',dict(task=TASK,cycle=n,remaining=p['remaining'],authority=package['authority'],outcomes=rows))
    ev=dict(parent_disposition554=bind(D/'parent-disposition.json'),pass_review_summary=bind(D/'stopped-reviews.json'),governance=bind(D/'method-stop.json'),decision=bind(D/'reallocation-choice.json'))
    out=c.handoff438(TASK,'method_stop',ev,'sikh568-stop-at-c309')
    write(D/'stopped-handoff.json',out)
    print(out['reason'],p['remaining'])
