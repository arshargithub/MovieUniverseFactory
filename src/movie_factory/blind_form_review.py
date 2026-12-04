"""Outcome comparison for reversible, reference-led appearance corrections."""

from pathlib import Path

OUTCOME_INSTRUCTIONS = (
    "Begin with the governing reference images. Describe the visible relationships that "
    "give the subject its recognizable form at the intended framing. Judge the finished "
    "appearance; a description of the production request or evidence of a change does "
    "not establish a visual match. Inspect the adjacent shapes, negative spaces, material "
    "boundaries and silhouette as well as the named feature. Identify where a difference "
    "starts and ends, how it reads at shot size and whether a revealing view supports it. "
    "Allow differences of identity, perspective, lighting, textile variation and stylization "
    "within the reference's stated role. Treat a clearly visible material regression as "
    "blocking. Reserve unobservable for a required relationship the images cannot show."
)


def comparison_prompt(subject, references, views):
    """The caller retains revision identities. The model sees the same brief for either order."""
    return dict(
        subject=subject,
        image_order=references + views,
        instructions=OUTCOME_INSTRUCTIONS + (
            " These are two anonymized alternatives, A and B. First compare each to the "
            "reference independently, then choose the closer one, tie or unobservable. "
            "Either, both or neither may meet the production floor. Do not infer chronology. "
            "An intentional change can still damage the whole appearance. A tie is legitimate "
            "when there is no consequential difference at the intended scale. Before deciding, "
            "give the strongest visible evidence against your preferred option. Return JSON "
            "with preference (A/B/tie/unobservable), A and B (each containing floor "
            "pass/fail/unobservable, observation and adjacent_effect), deciding_evidence "
            "and strongest_counterevidence. Localize differences by view and region."
        ),
    )


def disposition(result, candidate):
    """A relative win alone cannot clear a candidate. A tie supplies no improvement evidence."""
    if candidate not in ('A', 'B'):
        raise ValueError('Unknown candidate')
    other = 'B' if candidate == 'A' else 'A'
    for key in ('A', 'B'):
        row = result.get(key, {})
        if (row.get('floor') not in ('pass', 'fail', 'unobservable')
                or not all(isinstance(row.get(k), str) and row[k].strip()
                           for k in ('observation', 'adjacent_effect'))):
            return 'unverified'
    if not all(isinstance(result.get(k), str) and result[k].strip()
               for k in ('deciding_evidence', 'strongest_counterevidence')):
        return 'unverified'
    preference = result.get('preference')
    if preference not in ('A', 'B', 'tie', 'unobservable'):
        return 'unverified'
    if result[candidate]['floor'] == 'fail' or preference == other:
        return 'hold'
    if result[candidate]['floor'] == 'unobservable' or preference == 'unobservable':
        return 'unverified'
    return 'eligible_for_scoped_review' if preference == candidate else 'no_visible_gain'


def require_region_coverage(camera, crop, landmark_camera, bounds):
    """Fail before review if the stated detail does not include the full landmark."""
    if (camera != landmark_camera or not (crop[0] <= bounds[0] < bounds[2] <= crop[2]
                                         and crop[1] <= bounds[1] < bounds[3] <= crop[3])):
        raise ValueError('Detail crop omits part of the required landmark')


def regional_disposition(result, candidate, regions):
    """A shared fault can disqualify both options, including an incumbent."""
    for name in regions:
        for slot in ('A', 'B'):
            finding = result.get(slot, {}).get('regions', {}).get(name, {})
            if (finding.get('floor') not in ('pass', 'fail', 'unobservable')
                    or not str(finding.get('observation') or '').strip()):
                return 'unverified'
        status = result[candidate]['regions'][name]['floor']
        if status == 'fail':
            return 'hold'
        if status == 'unobservable':
            return 'unverified'
    return disposition(result, candidate)


def retained_form_floor(first, first_slot, reversal, regions):
    """Absolute evidence for carrying an incumbent forward after a comparison."""
    opposite = 'B' if first_slot == 'A' else 'A'
    statuses = []
    for result, slot in ((first, first_slot), (reversal, opposite)):
        row = result.get(slot, {})
        statuses.append(row.get('floor'))
        for key in regions:
            finding = row.get('regions', {}).get(key, {})
            statuses.append(finding.get('floor') if finding.get('observation') else None)
    if 'fail' in statuses:
        return 'hold'
    return 'pass' if statuses and all(status == 'pass' for status in statuses) else 'unverified'


def reversed_order_disposition(first, candidate_slot, reversed_result, regions=()):
    """An optional order-control replay must agree after identities are restored."""
    first_call = regional_disposition(first, candidate_slot, regions)
    second_slot = 'B' if candidate_slot == 'A' else 'A'
    second_call = regional_disposition(reversed_result, second_slot, regions)
    if first_call != second_call:
        return 'unverified'
    if first.get('preference') in ('A', 'B'):
        mirrored_preference = 'B' if first['preference'] == 'A' else 'A'
        if reversed_result.get('preference') != mirrored_preference:
            return 'unverified'
    return first_call


def comparison_references(references):
    """Carry the visual mandate in new packets without invalidating sealed receipts."""
    return [
        {**ref, 'limits': ref['limits'] + ' ' + OUTCOME_INSTRUCTIONS
         + ' Give the strongest visible evidence against your judgment. Where a junction '
           'defines the referenced form, trace its visible extent and ends. Judge the '
           'consequence at intended scale. Keep concealed or unspecified details outside '
           'the artistic floor unless the active brief requires them.'}
        if ref.get('whole_form_authority') else dict(ref)
        for ref in references
    ]


def require_rejected_region_control(sources, first, reversal, control):
    """A critic that clears a known defect in either order cannot certify its repair."""
    slots = [s for s in ('A', 'B') if sources[s]['native'] == control['native']]
    if len(slots) != 1:
        raise ValueError('Unidentified Director control in the frozen comparison')
    first_slot = slots[0]
    second_slot = 'B' if first_slot == 'A' else 'A'
    for result, slot in ((first, first_slot), (reversal, second_slot)):
        finding = result.get(slot, {}).get('regions', {}).get(control['region'], {})
        if finding.get('floor') != 'fail' or not str(finding.get('observation') or '').strip():
            raise ValueError('Critic did not reproduce the known regional rejection')


def require_declared_comparison(folder, native, read, bind):
    """Check a predeclared order control on the exact native before promotion."""
    plan_path = folder / 'order-control-plan.json'
    if not plan_path.exists():
        return
    plan = read(plan_path)
    if plan['native'] != native:
        raise ValueError('Comparison plan belongs to a different native')
    verdict = read(folder / 'comparison-verdict.json')
    inputs = {}
    for key, filename in [('first_call', 'independent-form.json'),
                          ('second_call', 'reversed-form.json'), ('mapping', 'pair-sources.json')]:
        path = folder / filename
        if bind(path) != verdict[key]:
            raise ValueError('Frozen comparison evidence changed')
        inputs[key] = read(path)
    sources = inputs['mapping']['sources']
    slots = [slot for slot in ('A', 'B') if sources[slot]['native'] == native]
    if len(slots) != 1:
        raise ValueError('Comparison does not uniquely identify this native')
    first, second = inputs['first_call']['result'], inputs['second_call']['result']
    for control in plan.get('rejected_region_controls', ()):
        record = control['director']
        if bind(Path(record['path'])) != record or control['region'] not in plan['regions']:
            raise ValueError('Invalid Director rejection evidence for comparison')
        require_rejected_region_control(sources, first, second, control)
    actual = reversed_order_disposition(first, slots[0], second, plan.get('regions', ()))
    if actual != 'eligible_for_scoped_review' or verdict['controlled'] != actual:
        raise ValueError('The blinded comparison does not establish a visible improvement')
