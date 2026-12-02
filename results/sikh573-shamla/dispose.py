"""Close the finite winding experiment on its exact rendered and reviewed evidence."""
import sys
from pathlib import Path
sys.path.insert(0, 'results/sikh565-crown')
import produce as p
from movie_factory import production_knowledge as knowledge

dest = Path('results/sikh573-shamla')
candidate = dest / 'c324-fit'
with p.scope():
    task = p.TASK
    state = p.c.state(task)
    progress = p.c.governance_status(task)
    checkpoint = progress['checkpoint']
    assert state['cycle'] == 324 and checkpoint['action'] == 'reallocate'
    assert checkpoint['methods']['fit-released-shamla']['state'] == 'retired'
    critic = candidate / 'independent'
    result = p.load(critic/'raw.json')['result']
    observation = result['outcome_review517']['observation']
    native = p.load(candidate/'technical.json')['native']
    checks = dict(task=task, cycle=324, candidate=p.load(candidate/'builder-review.json')['candidate'],
        independent_critic_request=p.load(critic/'request.json')['request'],
        internal=dict(status='PASS', report=p.bind(candidate/'builder-review.json'),
            observation=p.load(candidate/'findings.json')['source'][1]),
        independent=dict(status='FAIL', response=p.bind(critic/'raw.json'),
            verdicts={r['id']:r['status'] for r in result['cells']},
            scope='Matched front, both quarters, profile and rear', observation=observation))
    p.write(dest/'stopped-reviews.json', checks)
    p.write(dest/'method-stop.json', dict(cycle=324, remaining=progress['remaining'],
        checkpoint=checkpoint, decision=progress['decision'], proof=p.bind(critic/'receipt.json')))
    choices=['Keep C324 as a layout guide and fit one constant-material-width panel to the rider collar and the opposite-ear tuck. Use corresponding front and side views in the reveal shot.',
             'Use the retained C307 geometry without promoting the shamla design; defer the moving cover and the costume fit.',
             'Preserve the two failed shoulder-fitting windows and their independent reviews.']
    p.write(dest/'reallocation-choice.json',dict(alternatives=choices,recommendation=choices[0],consequence='The first route changes the wrapped panel and the shoulder support; C307 remains a recoverable source. Decide whether to commit production effort to that integrated costume proof.'))
    def row(action,reason,evidence):
        return dict(action=action,reason=reason,evidence=p.bind(evidence),alternatives_examined=choices)
    rows=dict(released_shamla=row('no_viable_route','The registered shoulder-form method is retired after two misses. Width improved but the fold grouping and hem shape still failed.',critic/'receipt.json'),
              cloth_winding=row('no_viable_route','Retired in the preceding crown task; its failure history remains.',Path('results/sikh570-winding/method-stop.json')),
              crown=row('material_choice','C307 was authorized as the provisional costume attachment; a new wrap and tucking construction should keep the visible crown.',dest/'director.txt'),
              beard=row('external_blocker','The actor and groom are held during the shamla fitting, with final overlap dependent on a fixed cloth path.',candidate/'technical.json'),
              shoulder=row('external_blocker','The final costume collar and a cleared released fall are both needed for this dressing proof.',candidate/'scoped-result.json'),
              cover=row('external_blocker','Material width changes between endpoints in the provisional native. Cloth movement requires a fit with enough stored breadth at the tuck.',candidate/'scoped-result.json'))
    parent=state['brief']['parent_package554']
    assert set(rows)==set(parent['outcomes'])
    p.write(dest/'parent-disposition.json', dict(task=task,cycle=324,remaining=progress['remaining'],authority=parent['authority'],outcomes=rows))
    gate=p.load(candidate/'full-costume-gate.json');assert not gate['ready_for_review']
    p.write(dest/'evidence-gate.json',gate)
    files={'parent_disposition554':'parent-disposition','pass_review_summary':'stopped-reviews','governance':'method-stop','decision':'reallocation-choice'}
    evidence={key:p.bind(dest/(name+'.json')) for key,name in files.items()}
    out=p.c.handoff438(task,'method_stop',evidence,'shamla573-stop-at-c324')
    p.write(dest/'stopped-handoff.json',out)
    print(out['reason'],progress['remaining'])
