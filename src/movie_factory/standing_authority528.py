"""Standing bounded operational authority; no artistic or spending authority.

All grants, uses and diagnostic inputs remain in the canonical append-only
ledger. A diagnostic chain is explicitly unaccepted, never a qualified proof.
"""
from contextlib import closing
import sqlite3
from pathlib import Path
from . import production_knowledge as pk, review_control as rc


def need(ok, reason):
    if not ok:
        raise ValueError('STANDING528_' + reason)


def policy(root, con=None):
    if con is None:
        db = Path(root) / '.runtime/factory-entry.sqlite3'
        if not db.is_file():
            return None
        with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)) as c:
            return policy(root, c)
    from .quality_readiness511 import event_rows
    found = event_rows(con, 'standing_policy528')
    need(len(found) <= 1, 'POLICY_CONFLICT')
    if found:
        rc.binding(root, found[0]['data']['authority'])
        return found[0]['data']


def adopt(controller, authority, event_id):
    from . import output_review485 as o
    rc.binding(controller.root, authority)
    value = dict(version=1, authority=authority, packet_bytes=131072,
                 source_bytes=65536, excerpt_bytes=12000, startup=3, admission=3)
    with controller.transaction() as con:
        prior = policy(controller.root, con)
        need(prior is None or prior == value, 'ALREADY_ADOPTED')
        if prior is None:
            o.append(con, event_id, 'standing_policy528', value)
    return value


def grant(controller, task, event_id):
    """Enroll the exact latest Director-authorized extension, once per range."""
    from . import output_review485 as o
    from .quality_readiness511 import event_rows
    with controller.transaction() as con:
        need(policy(controller.root, con), 'POLICY_REQUIRED')
        s = controller._state(con, task)
        h = s.get('allowance_history', [])
        if h:
            a = {k: h[-1][k] for k in ('decision', 'prior_cycle', 'prior_max_corrections', 'additional_corrections')}
            start, end = a['prior_max_corrections'] + 1, s['max_corrections']
            # extend() also supports an untouched correction from the old
            # grant. Enroll the future range without activating its reserves
            # early; active() continues to select solely by current cycle.
            untouched_old = (s.get('stage') == 'BRIEFING'
                and s.get('planning_step') == 'GROUNDING'
                and not s.get('planning_artifacts') and not s.get('candidate')
                and s['cycle'] == a['prior_cycle'] <= a['prior_max_corrections'])
            need(end == a['prior_max_corrections'] + a['additional_corrections']
                 and (start <= s['cycle'] <= end or untouched_old), 'GRANT_RANGE')
        else:
            need(s.get('cycle') == 0 and s.get('route') == 'production', 'EXPLICIT_CORRECTION_GRANT_REQUIRED')
            a = dict(initial_authority=s['authority'], max_corrections=s['max_corrections'])
            start, end = 0, s['max_corrections']
        # The validated extension is already in immutable controller history.
        identity = pk.digest(dict(task=task, start=start, end=end, extension=a))
        old = [x['data'] for x in event_rows(con, 'standing_grant528')
               if x['data']['id'] == identity]
        value = dict(id=identity, task=task, start=start, end=end,
                     extension=a, limits=dict(startup=3, admission=3))
        if old:
            need(old == [value], 'GRANT_CONFLICT')
        else:
            o.append(con, event_id, 'standing_grant528', value)
    return value


def active(root, con, state):
    from .quality_readiness511 import event_rows
    if not policy(root, con):
        return None
    found = [x['data'] for x in event_rows(con, 'standing_grant528')
             if x['data']['task'] == state['task']
             and x['data']['start'] <= state['cycle'] <= x['data']['end']]
    need(len(found) <= 1, 'OVERLAPPING_GRANTS')
    return found[0] if found else None


def consume(root, con, state, kind, failure, event_id):
    """Called inside the owning recovery transaction, after its real guards."""
    from . import output_review485 as o
    from .quality_readiness511 import event_rows
    g = active(root, con, state)
    need(g and kind in {'startup', 'admission'}, 'RECOVERY_GRANT')
    rc.binding(root, failure)
    uses = [x['data'] for x in event_rows(con, 'standing_recovery528')
            if x['data']['grant'] == g['id'] and x['data']['kind'] == kind]
    value = dict(grant=g['id'], task=state['task'], cycle=state['cycle'],
                 kind=kind, failure=failure)
    matching = [x for x in uses if x['failure'] == failure]
    need(not matching, 'FAILURE_ALREADY_RECOVERED')
    need(len(uses) < g['limits'][kind], 'RECOVERY_RESERVE_EXHAUSTED')
    # A repeated failure still needs an applied diagnosis, not blind replay.
    f = pk.read_json(root, failure['path'])
    need(f.get('classification') in {'verified_startup', 'predispatch'}
         and bool(f.get('diagnosis')) and bool(f.get('remedy')),
         'RECOVERY_DIAGNOSIS')
    need(f.get('classification') == ('verified_startup' if kind == 'startup' else 'predispatch'),
         'RECOVERY_CLASSIFICATION')
    o.append(con, event_id, 'standing_recovery528', value)
    return value


def context_expansion(root, receipt, *, sources=None):
    """Reviewed selection, bounded task identity and lossless required coverage."""
    need(policy(root), 'POLICY_REQUIRED')
    rc.binding(root, receipt)
    x = pk.read_json(root, receipt['path'])
    need(x.get('decision') == 'standing_context_expansion528'
         and isinstance(x.get('task'), str) and x['task']
         and x.get('selection_review') and x.get('required_sources_preserved') is True,
         'CONTEXT_SELECTION_REVIEW')
    need(type(x.get('packet_bytes')) is int and 0 < x['packet_bytes'] <= 131072
         and type(x.get('source_bytes')) is int and 0 < x['source_bytes'] <= 65536,
         'CONTEXT_LIMIT')
    if sources is not None:
        need(x.get('sources_digest') == pk.digest(sources), 'CONTEXT_SOURCE_SCOPE')
    return x


def diagnostic_input(root, brief, item, step, state=None):
    """Explicit hypothesis consumption; never creates or exports an art proof."""
    pointer = item.get('diagnostic528')
    if not pointer:
        return False
    need(policy(root), 'POLICY_REQUIRED')
    rc.binding(root, pointer)
    q = pk.read_json(root, pointer['path'])
    package = brief.get('diagnostic_package528', {})
    need(package and q.get('package') == package.get('id')
         and q.get('task') == package.get('task') and q.get('end') == package.get('end')
         and q.get('accepted') is False and q.get('production_use') is False,
         'DIAGNOSTIC_PACKAGE')
    need(q.get('artifact') == item.get('artifact') and q.get('kind') == item.get('kind')
         and step in q.get('consumer_steps', []) and step in item.get('consumer_steps', []),
         'DIAGNOSTIC_INPUT_SCOPE')
    need(q.get('hypothesis') and q.get('known_failures') is not None
         and q.get('frozen_domains') and q.get('next_discriminator')
         and q.get('observations'), 'DIAGNOSTIC_EVIDENCE')
    for b in [q['artifact'], *q['observations']]:
        rc.binding(root, b)
    db = Path(root) / '.runtime/factory-entry.sqlite3'
    with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)) as con:
        if state is None:
            import json
            row = con.execute('SELECT state FROM events WHERE task=? ORDER BY seq DESC LIMIT 1',
                              (q['task'],)).fetchone()
            need(row, 'DIAGNOSTIC_TASK')
            state = json.loads(row[0])
        g = active(root, con, state)
        need(g and q['task'] == state['task'] and q['end'] == g['end']
             and q.get('start') == g['start'], 'DIAGNOSTIC_GRANT')
    return True


def validate_queue(root, con, state, queue):
    """Evidence-complete but unaccepted Director queue, not an art receipt.

    Truth of observations remains fallible. No model qualification is implied.
    """
    g = active(root, con, state)
    need(g and queue.get('status') == 'AWAITING_DIRECTOR_WORK_PACKAGE', 'QUEUE_GRANT')
    need(not queue.get('open_visible_defects'), 'QUEUE_OPEN_DEFECTS')
    from .quality_readiness511 import read
    result = read(root, queue.get('internal_review528'))
    need(result.get('task') == state['task'] and result.get('cycle') == state['cycle']
         and result.get('contract') == pk.digest(state['brief'])
         and result.get('package') == state['brief'].get('diagnostic_package528', {}).get('id'),
         'QUEUE_CURRENT_SCOPE')
    need(result.get('candidate') == queue.get('candidate') and result.get('candidate')
         and not result.get('known_scoped_defects') and result.get('deferred_parent_scope') is not None
         and result.get('artistic_approved') is False and result.get('production_approved') is False
         and result.get('director_judgment') == 'PENDING', 'QUEUE_NOT_ACCEPTANCE')
    for b in result['candidate']['artifacts'].values():
        rc.binding(root, b)
    guards = state['brief']['diagnostic_package528'].get('guard_reports528', [])
    need(guards and len(guards) == len(set(guards)), 'QUEUE_GUARD_REPORTS_REQUIRED')
    supplied_guards = result.get('technical_vetoes528', {})
    need(set(supplied_guards) == set(guards), 'QUEUE_GUARD_COVERAGE')
    for filename, item in supplied_guards.items():
        need(Path(filename).name == filename and filename.endswith('.json')
             and item.get('native') in result['candidate']['artifacts'].values(), 'QUEUE_GUARD_NATIVE')
        need(item.get('binding', {}).get('path') ==
             str(Path(item['native']['path']).parent / filename), 'QUEUE_GUARD_OWNER')
        from .native_guard537 import read as read_guard
        guard = read_guard(root, con, state, item['binding'], item['native'])
        need(guard.get('guard_status') == 'PASS' and not guard.get('known_failures'), 'QUEUE_TECHNICAL_VETO')
    criteria = rc.unique(state['brief']['production_contract397']['criteria'])
    selected = result.get('criteria', [])
    need(selected and len(selected) == len(set(selected)) and set(selected) <= set(criteria), 'QUEUE_CRITERIA')
    scope = state['brief']['diagnostic_package528'].get('criteria', [])
    need(set(selected) == set(scope), 'QUEUE_SCOPE_OMISSION')
    positives = {x['id'] for x in state['brief'].get('work_unit', {}).get('positive_criteria', [])}
    need(positives <= set(selected), 'QUEUE_ORIGINAL_OUTCOME_OMITTED')
    checks = result.get('checks', [])
    expected = {(c, cell) for c in selected for cell in criteria[c]['cells']}
    need(len(checks) == len(expected) and {(x.get('criterion'), x.get('cell')) for x in checks} == expected,
         'QUEUE_CELL_COVERAGE')
    for check in checks:
        need(check.get('observation') and not check.get('mismatches')
             and check.get('technical_status') == 'PASS'
             and check.get('internal_observation') == 'NO_KNOWN_DEFECT'
             and check.get('director_verdict') == 'NOT_RUN', 'QUEUE_KNOWN_FAILURE')
        for role in ('intended', 'revealing', 'reference', 'technical'):
            need(check.get(role), 'QUEUE_MISSING_' + role.upper())
            rc.binding(root, check[role])
        from PIL import Image
        for role in ('intended', 'revealing', 'reference'):
            with Image.open(rc.path(root, check[role]['path'])) as im:
                im.verify()
    named = state['brief'].get('output_review485', {}).get('blocking_defects', [])
    relevant = {x['id'] for x in named if x.get('criterion') in selected}
    need(relevant <= set(result.get('closed_defects', [])), 'QUEUE_DEFECT_CLOSURE')
    from . import quality_readiness511 as quality
    if quality.policy(root, con):
        q, regions, affected, samples = quality.inventory(root, state['brief'], result['candidate'], result)
        # Reuse native ownership/camera/frame/source checks without requiring a
        # qualified automated artistic PASS or pretending pending AV was run.
        for check in checks:
            expected = q.get('evidence_conditions', {}).get(check['criterion'], {}).get(check['cell'], [])
            need(expected, 'QUEUE_NATIVE_CONDITIONS_REQUIRED')
            for profile in expected:
                matches = [s for s in samples.values() if s.get('conditions') == profile]
                need(len(matches) == 1, 'QUEUE_NATIVE_COVERAGE')
                need(matches[0].get('native') in result['candidate']['artifacts'].values(), 'QUEUE_NATIVE_OWNER')
                quality.verify_sample(root, matches[0], profile)
    # Motion queues require real frame-numbered media and cannot invent AV PASS.
    need(queue.get('clips'), 'QUEUE_MOTION_MEDIA')
    from .review_metadata456 import validate_queue as metadata
    need(bool(metadata(root, queue)), 'QUEUE_VERIFIED_MOTION_MEDIA')
    return result
