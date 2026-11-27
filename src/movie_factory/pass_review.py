"""Bind both independent and builder observations to the footage shown to the director."""
from . import output_review485 as frozen
from . import production_knowledge as pk
from . import review_control as rc


def adopt(controller, authority):
    rc.binding(controller.root, authority)
    with controller.transaction() as con:
        frozen.install(con)
        frozen.append(con, 'production-pass-reviews:adopt', 'pass_review_policy',
                      {'authority': authority, 'version': 1})


def blocking(row):
    return any(not isinstance(item, dict) or item.get('severity') != 'optional'
               or item.get('required_form', False) for item in row.get('mismatches', []))


def findings(result):
    cells = frozen.cell_rows(result)
    if not cells:
        raise ValueError('PASS_REVIEW_EMPTY_CRITIC')
    observations = []
    for key, cell in cells.items():
        if cell.get('status') != 'PASS' or blocking(cell) or not cell.get('observation'):
            raise ValueError('PASS_REVIEW_CRITIC_OPEN: ' + key)
        observations.append({'criterion': key, 'finding': cell['observation'],
                             'limits': cell.get('projection_limits', ''),
                             'optional': cell.get('mismatches', [])})
    wider = result.get('outcome_review517')
    if wider and (wider.get('status') != 'PASS' or any(row.get('severity') != 'optional'
                 for row in wider.get('unlisted_findings', []))):
        raise ValueError('PASS_REVIEW_CRITIC_WIDER_FINDING')
    return observations


def media(value):
    """Some legacy scoped queues bind a clip directly, others group named artifacts."""
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
            yield value
        else:
            for child in value.values():
                yield from media(child)
    elif isinstance(value, list):
        for child in value:
            yield from media(child)


def current_critic(root, events, state, queue, *, withheld=False):
    """Verify who reviewed which cut, independently of the verdict."""
    request = queue.get('independent_critic_request')
    if not request:
        raise ValueError('PASS_REVIEW_INDEPENDENT_CRITIC_REQUIRED')

    def record(kind, field, value):
        matches = [event['data'] for event in events
                   if event['kind'] == kind and event['data'].get(field) == value]
        if len(matches) != 1:
            raise ValueError('PASS_REVIEW_UNVERIFIED_' + kind.upper())
        return matches[0]

    packet = record('request', 'request', request)['packet']
    contract = state['brief']['production_contract397']
    if (packet['purpose'] != 'production' or packet['task'] != state['task']
            or packet['cycle'] != state['cycle'] or packet['contract'] != pk.digest(contract)):
        raise ValueError('PASS_REVIEW_STALE_CRITIC')
    published = list(media(queue['candidate']))
    reviewed = list(media(packet['candidate']))
    if not published or any(binding not in reviewed for binding in published):
        raise ValueError('PASS_REVIEW_WRONG_CUT')
    for binding in published:
        rc.binding(root, binding)

    observation = record('observation_withheld' if withheld else 'observations', 'request', request)
    call = record('call_closed', 'call', observation['call'])
    if call['status'] != 'RETURNED':
        raise ValueError('PASS_REVIEW_CRITIC_NOT_RETURNED')
    rc.binding(root, call['response'])
    raw = pk.read_json(root, call['response']['path'])
    if withheld:
        reservations = [event['data'] for event in events if event['kind'] == 'call_reserved'
                        and event['id'] == observation['call']]
        if (len(reservations) != 1 or reservations[0].get('request') != request
                or reservations[0].get('packet_digest') != pk.digest(packet)
                or raw['runtime'] != call.get('runtime')
                or observation.get('reason') != 'REVIEW485_UNSEEN_CANNOT_PASS'):
            raise ValueError('PASS_REVIEW_WITHHELD_PROVENANCE')
    elif raw['result'] != observation['result'] or raw['runtime'] != observation['runtime']:
        raise ValueError('PASS_REVIEW_REVIEWER_PROVENANCE')
    if (not raw['runtime'].get('new_context') or not raw['runtime'].get('thread_id')
            or raw['runtime']['thread_id'] == packet['builder']):
        raise ValueError('PASS_REVIEW_REVIEWER_PROVENANCE')

    return call['response'], raw['result'], published


def validate(root, con, state, queue):
    events = frozen.events(con)
    if not any(event['kind'] == 'pass_review_policy' for event in events):
        return None
    response, result, published = current_critic(root, events, state, queue)
    contract = state['brief']['production_contract397']
    internal = (queue.get('pass_internal_review') or queue.get('internal_review528')
                or queue.get('outcome_review463'))
    if not internal:
        raise ValueError('PASS_REVIEW_INTERNAL_REQUIRED')
    rc.binding(root, internal)
    report = pk.read_json(root, internal['path'])
    if report.get('task') != state['task'] or report.get('cycle') != state['cycle']:
        raise ValueError('PASS_REVIEW_STALE_INTERNAL')
    internal_media = list(media(report.get('candidate', {})))
    if any(binding not in internal_media for binding in published):
        raise ValueError('PASS_REVIEW_INTERNAL_WRONG_CUT')
    rows = report.get('pass_observations') or report.get('checks')
    if (not rows or any(not row.get('observation') or blocking(row)
            or row.get('status') != 'PASS' for row in rows)):
        raise ValueError('PASS_REVIEW_INTERNAL_OPEN')
    expected = {c['id'] + ':' + cell for c in contract['criteria']
                if c['kind'] == 'judgment' and not c['human_av'] for cell in c['cells']}
    if queue.get('status') == 'AWAITING_DIRECTOR_PHASE_AV':
        from . import outcome_review463 as outcome
        claims = state['brief']['outcome_review463']['claims']
        expected = {c['criterion'] + ':' + c['cell'] for c in outcome.contract(root, state['brief'])['claims']
                    if c['id'] in claims}
    if set(frozen.cell_rows(result)) != expected:
        raise ValueError('PASS_REVIEW_CRITIC_SCOPE')
    if {row.get('criterion','') + ':' + row.get('cell','') for row in rows} != expected:
        raise ValueError('PASS_REVIEW_INTERNAL_SCOPE')
    return {'internal': [row['observation'] for row in rows], 'independent': findings(result),
            'response': response,
            'modality': 'Independent image and ordered-frame review. Report continuous playback and audio judgments separately.'}


def other_handoff(root, con, state, reason, evidence):
    """Report the two outcomes for a stopped pass without treating a failure as readiness."""
    events = frozen.events(con)
    if not any(event['kind'] == 'pass_review_policy' for event in events):
        return None
    if not any(c.get('kind') == 'judgment' for c in
               state.get('brief', {}).get('production_contract397', {}).get('criteria', [])):
        return {'internal': 'No artistic deliverable in this task.',
                'independent': 'Not applicable to this operational handoff.'}
    binding = evidence.get('pass_review_summary')
    if not binding:
        raise ValueError('PASS_REVIEW_TWO_RESULTS_REQUIRED')
    rc.binding(root, binding)
    report = pk.read_json(root, binding['path'])
    if report.get('task') != state['task'] or report.get('cycle') != state['cycle']:
        raise ValueError('PASS_REVIEW_STALE_SUMMARY')
    if reason == 'completed':
        return validate(root, con, state, report)
    internal = report.get('internal', {})
    if internal.get('status') not in {'PASS', 'FAIL', 'PARTIAL', 'NOT_RUN'} or not internal.get('observation'):
        raise ValueError('PASS_REVIEW_STOPPED_INTERNAL_RESULT')
    if internal.get('status') == 'PASS':
        artifact = internal.get('report')
        if not artifact:
            raise ValueError('PASS_REVIEW_INTERNAL_REQUIRED')
        rc.binding(root, artifact)
        builder = pk.read_json(root, artifact['path'])
        rows = builder.get('checks') or builder.get('pass_observations') or []
        if (builder.get('task') != state['task'] or builder.get('cycle') != state['cycle']
                or not report.get('candidate') or builder.get('candidate') != report['candidate']
                or not rows or any(r.get('status') != 'PASS' or not r.get('observation')
                                   or blocking(r) for r in rows)):
            raise ValueError('PASS_REVIEW_STOPPED_BUILDER_PROVENANCE')
    critic = report.get('independent', {})
    if critic.get('status') == 'NOT_RUN':
        if not critic.get('reason'):
            raise ValueError('PASS_REVIEW_STOPPED_CRITIC_REASON')
        requests = {event['data']['request'] for event in events
                    if event['kind'] == 'request'
                    and event['data']['packet'].get('purpose') == 'production'
                    and event['data']['packet'].get('task') == state['task']
                    and event['data']['packet'].get('cycle') == state['cycle']
                    and (not report.get('candidate')
                         or event['data']['packet']['candidate'] == report['candidate'])}
        calls = {event['id'] for event in events if event['kind'] == 'call_reserved'
                 and event['data'].get('request') in requests}
        if any(event['kind'] == 'call_closed' and event['data'].get('call') in calls
               and event['data'].get('status') == 'RETURNED' for event in events):
            raise ValueError('PASS_REVIEW_RETURNED_CRITIC_MUST_BE_REPORTED')
    else:
        response, result, _ = current_critic(root, events, state, report,
                withheld=critic.get('registration') == 'REVIEW485_UNSEEN_CANNOT_PASS')
        if response != critic.get('response'):
            raise ValueError('PASS_REVIEW_STOPPED_CRITIC_PROVENANCE')
        # Report what the reviewer actually observed, even when it disagrees
        # with the builder. A stopped handoff never promotes the candidate.
        cells = frozen.cell_rows(result)
        observed = {k: v['status'] for k, v in cells.items()}
        if not cells or critic.get('verdicts') != observed:
            raise ValueError('PASS_REVIEW_STOPPED_CRITIC_VERDICTS')
        wider = result.get('outcome_review517', {})
        statuses = set(observed.values()) | ({wider['status']} if 'status' in wider else set())
        failed = 'FAIL' in statuses or any(blocking(row) for row in cells.values())
        failed |= any(row.get('severity') != 'optional' for row in wider.get('unlisted_findings', []))
        expected = 'FAIL' if failed else 'PASS' if statuses == {'PASS'} else 'PARTIAL'
        if critic.get('status') != expected:
            raise ValueError('PASS_REVIEW_STOPPED_CRITIC_STATUS')
        if not critic.get('observation') or not critic.get('scope'):
            raise ValueError('PASS_REVIEW_STOPPED_CRITIC_FINDING')
    return {'internal': internal, 'independent': critic, 'production_ready': False}
