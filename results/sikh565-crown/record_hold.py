"""Retain the scoped result without advancing the downstream groom."""
from produce import *

base = here/'crease565-248-review'
review = here/'crease565-248-multiview-review'
builder = load(review/'builder-review.json')
raw = load(review/'independent/raw.json')['result']
assert load(review/'independent/receipt.json')['visual_verdict']=='FAIL'
assert load(base/'technical.json')['native']==builder['candidate']['artifacts']['native']
independent = dict(status='FAIL', observation=raw['outcome_review517']['observation'],
    scope='Static crown, three head angles, rear and both wearing states.',
    response=bind(review/'independent/raw.json'),
    verdicts={row['id']:row['status'] for row in raw['cells']})
with scope():
    state=c.state(TASK)
    assert state['cycle']==248
    progress=c.governance_status(TASK)
    report=dict(task=TASK,cycle=248,candidate=builder['candidate'],
        internal=dict(status='PASS',report=bind(review/'builder-review.json'),
            observation='The builder found the worn crown credible in both quarters and judged the remaining projection differences acceptable.'),
        independent=independent,independent_critic_request=load(review/'independent/request.json')['request'])
    write(here/'two-reviews.json',report)
    e=bind(review/'independent/receipt.json')
    reason='The last exact three-cycle outer-turn assignment is fully used, and the parent construction family remains on STOP_AND_REALLOCATE. The two off-axis shape judgments are still open. The next investment is a separately bounded rear-fold construction, not another repeat of shell pressing.'
    blocked=dict(action='material_choice',reason=reason,evidence=e,alternatives_examined=[
        'Global resize and radial shell shaping improved the silhouette but did not establish folded planes in both quarters.',
        'Layered laps and pressed surfaces cleared the forehead, frontal crossing and rear overlap but left two off-axis form failures.',
        'Retain the frontal work and reallocate a bounded portion of the existing grant to a new folded rear panel governed by separate cross-sections for both quarters.'])
    dependent=dict(action='external_blocker',evidence=e,reason='Dependent appearance work requires a cleared crown and the Director requested the turban first.',alternatives_examined=['Editing the groom on a held crown can duplicate rework at its temple.','Preserve the current head, shoulder and covered state as comparison controls.'])
    parent=dict(task=TASK,cycle=248,remaining=progress['remaining'],authority=state['brief']['parent_package554']['authority'],
        outcomes=dict(crown=blocked,beard=dependent,shoulder=dependent,cover=dependent))
    write(here/'parent-disposition.json',parent)
    proof=dict(parent_disposition554=bind(here/'parent-disposition.json'),pass_review_summary=bind(here/'two-reviews.json'),
               exact_trial=bind(here/'turn-assignment.json'),photo_comparison=bind(base/'left.jpg'))
    write(here/'stopped-handoff.json',c.handoff438(TASK,'method_stop',proof,'sikh565-c248-method-stop'))
packet=load(here/'packet.json')
checks=[dict(id=r['id'],kind=r['check_kind'],status='FAIL' if r['id']=='visual_gate' else 'NOT_RUN',
    observation=raw['outcome_review517']['observation'] if r['id']=='visual_gate' else 'No integrated parent clearance on this stopped static pass.',
    action_taken='Retain frozen progress only; wait on the bounded next investment.',evidence=[bind(here/'two-reviews.json')]) for r in packet['obligations']]
gate=dict(checks=checks,packet_digest=packet['packet_digest'],hypotheses=[dict(prediction='A close contour can hide a rounded flank.',observation=raw['outcome_review517']['observation'],response='Hold the crown.',result='unresolved')],adjacent_regressions='The actual seam and free-end checks are in technical.json; the face and groom were held.',stopping_reason=reason)
write(here/'gate-review.json',gate);write(here/'parent-gate.json',pk.check_review(ROOT,packet,gate))
