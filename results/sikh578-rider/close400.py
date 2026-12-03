"""Keep the garment proof on hold until the reveal's physical path or staging is resolved."""
from pathlib import Path
import cloth
from movie_factory import production_knowledge as knowledge

p, directory = cloth.p, cloth.D
candidate = directory / 'c400-shamla'
critic = candidate / 'independent'
report = p.load(critic / 'raw.json')['result']
with p.scope():
    controller = p.c
    state = controller.state(p.TASK)
    progress = controller.governance_status(p.TASK)
    assert state['cycle'] == 400 and report['outcome_review517']['status'] == 'FAIL'
    checkpoint = progress['checkpoint']
    if checkpoint['action'] == 'judge_window':
        controller.governance(p.TASK, 'checkpoint_close',
            dict(window=checkpoint['window'], review=p.bind(critic/'receipt.json')), 'rider578-close400')
        progress = controller.governance_status(p.TASK)
    stop = directory/'material-window400.json'
    p.write(stop, dict(cycle=400, remaining=progress['remaining'], checkpoint=progress['checkpoint'],
        evidence=p.bind(critic/'receipt.json'), measurement=p.bind(candidate/'reveal-control.json')))
    reviews = directory/'reviews400.json'
    checks = p.load(candidate/'findings.json')
    p.write(reviews,dict(task=p.TASK, cycle=400, candidate=p.load(candidate/'builder-review.json')['candidate'],
        independent_critic_request=p.load(critic/'request.json')['request'],
        internal=dict(status='FAIL',report=p.bind(candidate/'builder-review.json'),observation=checks['brow'][1]),
        independent=dict(status='FAIL',response=p.bind(critic/'raw.json'),
            verdicts={row['id']:row['status'] for row in report['cells']},
            scope='Frozen seated static front, mounted, near, back, opposite and section evidence with source photos and film designs.',
            observation=report['outcome_review517']['observation'])))
    def option(method,boundary,reason,path):
        return dict(method=method,boundary=boundary,consequence=reason,evidence=p.bind(path))
    options = [
        option('Reposition end around jaw, including guided pulls','demonstrated_infeasibility',
               'All three tested controls still intersect in the middle.',candidate/'path-controls.json'),
        option('Add breadth and store it in the shoulder folds','demonstrated_infeasibility',
               'All three physical breadth trials introduce intersections and fail yarn conservation.',directory/'wider-cut-controls.jsonl'),
        option('Ground the one-hand action in a practical reference','external_dependency',
               'Searched references show the endpoint or wrapping a crown. A moving example is still needed to choose the physical cloth route.',directory/'reference-coverage400.md'),
        option('Cut to the leader across the release','material_direction',
               'The audience sees the start and end of the gesture but misses the middle of the continuous face reveal.',directory/'reference-coverage400.md')]
    choice=directory/'decision400.json'
    question='Keep the one-handed reveal fully visible and obtain a practical reference, or cover part of the release with an editorial cut?'
    p.write(choice,dict(owner='director',alternatives=[o['method'] for o in options[-2:]],
        recommendation=options[-2]['method'], consequence=options[-1]['consequence'],
        handoff527=dict(purpose='creative_tradeoff',candidate_ready=False,specific_decision=question,
            sacrificed_targets=['Seeing the entire continuous uncover if a cutaway is chosen'],
            audience_consequence=options[-1]['consequence'])))
    parent=state['brief']['parent_package554']
    rows={}
    reasons=dict(released_shamla='The free end has to retain the length and breadth that it had on his face.',
       cloth_winding='The concealed cloth storage and route around the crown depend on the wrapping construction.',
       crown='The underlying crown is retained. The ear contact and combined silhouette need a cleared cloth edge.',
       beard='The exposed groom is retained. Covered compression and comparison against the longer design taper depend on the final cloth.',
       shoulder='The mounted jacket is cleared in two poses. Contact of the complete hanging end depends on the physical cut.',
       cover='The moving reveal depends on the first cloth fitting and hand contact.')
    for unit in parent['outcomes']:
        if unit=='seated_jacket':
            rows[unit]=dict(action='integrated',reason='Scope is the two seated riding/ear-reaching poses.',
                evidence=p.bind('results/sikh577-drape/c365-matched/independent/receipt.json'))
        else:
            rows[unit]=dict(action='material_choice' if unit=='fixed_width_shamla' else 'external_blocker',
                reason=question if unit=='fixed_width_shamla' else reasons[unit],evidence=p.bind(candidate/'reveal-control.json'),
                alternatives_examined=options)
    disposition=directory/'parent-disposition400.json'
    p.write(disposition,dict(task=p.TASK,cycle=400,remaining=progress['remaining'],authority=parent['authority'],outcomes=rows))
    packet=p.load('.runtime/knowledge-pilot213/sikh577-posed.json')
    observations=[]
    for obligation in packet['obligations']:
        if obligation['id'] in ('sikh_cloth','au_deformation','au_contact','review','visual_gate'):
            observations.append(dict(id=obligation['id'],kind=obligation['check_kind'],status='FAIL',
                observation=checks['brow'][1],action_taken='Withhold mounted cloth and moving reveal.',
                evidence=[p.bind(candidate/'reveal-control.json'),p.bind(critic/'receipt.json')]))
    gate=knowledge.check_review(Path.cwd(),packet,dict(packet_digest=packet['packet_digest'],checks=observations,
        hypotheses=[dict(prediction='A valid endpoint may have an invalid moving interval.',observation=checks['brow'][1],
            response='Withhold and request the missing reference.',result='observed')],
        adjacent_regressions=report['outcome_review517']['observation'],stopping_reason=question))
    assert not gate['ready_for_review']
    p.write(directory/'full-costume-gate400.json',gate)
    evidence={k:p.bind(v) for k,v in dict(parent_disposition554=disposition,pass_review_summary=reviews,
        governance=stop,decision=choice).items()}
    handoff=controller.handoff438(p.TASK,'material_decision',evidence,'sikh578-uncover-reference400')
    p.write(directory/'stopped-handoff400.json',handoff)
    print(handoff['reason'],progress['remaining'])
