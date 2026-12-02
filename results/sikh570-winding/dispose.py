"""Close the finite winding experiment on its exact rendered and reviewed evidence."""
import sys
from pathlib import Path
sys.path.insert(0, 'results/sikh565-crown')
import produce as p
from movie_factory import production_knowledge as knowledge

dest = Path('results/sikh570-winding')
candidate = dest / 'c315-winding'
with p.scope():
    task = p.TASK
    state = p.c.state(task)
    progress = p.c.governance_status(task)
    checkpoint = progress['checkpoint']
    assert state['cycle'] == 315 and checkpoint['action'] == 'reallocate'
    assert checkpoint['methods']['continuous-winding']['state'] == 'retired'
    critic = candidate / 'independent'
    result = p.load(critic/'raw.json')['result']
    observation = result['outcome_review517']['observation']
    native = p.load(candidate/'technical.json')['native']
    checks = dict(task=task, cycle=315, candidate={'native':native},
        independent_critic_request=p.load(critic/'request.json')['request'],
        internal=dict(status='FAIL', report=p.bind(candidate/'builder-review.json'),
            observation=p.load(candidate/'findings.json')['source']['observation']),
        independent=dict(status='FAIL', response=p.bind(critic/'raw.json'),
            verdicts={r['id']:r['status'] for r in result['cells']},
            scope='Matched front, both quarters, profile and rear', observation=observation))
    p.write(dest/'stopped-reviews.json', checks)
    p.write(dest/'method-stop.json', dict(cycle=315, remaining=progress['remaining'],
        checkpoint=checkpoint, decision=progress['decision'], proof=p.bind(critic/'receipt.json')))
    choices=['Use retained C307 for a shot-size test in the original face reveal.',
             'Change source or construction for the visible temple junction if it fails the reveal.',
             'Three continuous-winding versions tested against the original frontal and rear criteria.']
    p.write(dest/'reallocation-choice.json', dict(alternatives=choices, recommendation=choices[0],
        consequence='Assess the retained look on camera before investing further in construction.'))
    def row(action, reason, evidence):
        return dict(action=action, reason=reason, evidence=p.bind(evidence), alternatives_examined=choices)
    rows=dict(cloth_winding=row('no_viable_route','Both bounded windows missed the paired temple and side criteria.',dest/'method-stop.json'),
        crown=row('material_choice','The new construction has failed. C307 is available for provisional shot use.',candidate/'findings.json'),
        beard=row('external_blocker','The integrated review depends on a stable fitted crown. Mouth and lower beard are preserved.',dest/'protected-pixels.json'),
        shoulder=row('external_blocker','The shoulder drape needs a stable tied end.',candidate/'technical.json'),
        cover=row('external_blocker','Uncovering in motion needs the settled wrap and its connection across the shoulder.',candidate/'technical.json'))
    parent=state['brief']['parent_package554']
    assert set(rows)==set(parent['outcomes'])
    p.write(dest/'parent-disposition.json', dict(task=task,cycle=315,remaining=progress['remaining'],authority=parent['authority'],outcomes=rows))
    packet=p.load(dest/'packet.json')
    failed={'visual_gate','au_contact','look','sikh_cloth','construction_interfaces'}
    review=dict(packet_digest=packet['packet_digest'],checks=[dict(id=r['id'],kind=r['check_kind'],status='FAIL',
        observation=checks['internal']['observation'],action_taken='Retired the tested winding method.',evidence=[p.bind(candidate/'findings.json')])
        for r in packet['obligations'] if r['id'] in failed],
        hypotheses=[dict(prediction='A good frontal width could conceal separation at a temple.',observation=checks['internal']['observation'],
        response='Retain C307 and withhold the trial.',result='observed')],adjacent_regressions=observation,stopping_reason='Two checkpoint misses.')
    gate=knowledge.check_review(p.ROOT,packet,review)
    assert not gate['ready_for_review']
    p.write(dest/'evidence-gate.json',gate)
    files={'parent_disposition554':'parent-disposition','pass_review_summary':'stopped-reviews','governance':'method-stop','decision':'reallocation-choice'}
    evidence={key:p.bind(dest/(name+'.json')) for key,name in files.items()}
    out=p.c.handoff438(task,'method_stop',evidence,'sikh570-stop-at-c315')
    p.write(dest/'stopped-handoff.json',out)
    print(out['reason'],progress['remaining'])
