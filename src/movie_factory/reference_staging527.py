"""Reference registration and outcome handoff boundaries; not a visual oracle.

The sticky policy applies prospectively in the existing canonical database.
Legacy records, correction counts and artistic qualifications are unchanged.
"""
from contextlib import closing
from pathlib import Path
import sqlite3

from . import production_knowledge as pk, review_control as rc


def need(ok, reason):
    if not ok:
        raise ValueError('STAGING527_' + reason)


def policy(root, con=None):
    if root is None:
        return None
    if con is None:
        path = Path(root) / '.runtime/factory-entry.sqlite3'
        if not path.is_file():
            return None
        with closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True)) as db:
            return policy(root, db)
    from .quality_readiness511 import event_rows
    found = event_rows(con, 'reference_staging_policy527')
    need(len(found) <= 1, 'POLICY_CONFLICT')
    if found:
        value = found[0]['data']
        rc.binding(root, value['authority'])
        return value


def adopt(controller, authority, event_id):
    from . import output_review485 as output
    rc.binding(controller.root, authority)
    value = dict(version=1, authority=authority,
                 scope='Prospective faithful-reference planning and all readiness handoffs; no art qualification')
    with controller.transaction() as con:
        prior = policy(controller.root, con)
        need(prior is None or prior == value, 'POLICY_ALREADY_ADOPTED')
        if prior is None:
            output.append(con, event_id, 'reference_staging_policy527', value)
    return value


def text(value):
    return isinstance(value, str) and bool(value.strip())


def historical_outcome_state(root, con, state, data):
    """Close a pending diagnostic after planning advanced, without late PASS.

    Only an exact plan digest already present in this task's pending immutable
    admissions may be selected. This never changes the controller's live state.
    """
    binding = data.get('prior_plan527')
    if binding is None:
        return state
    rc.binding(root, binding)
    brief = pk.read_json(root, binding['path'])
    from . import retrospective as retro
    pending = retro.snapshot(con, state['task'])['interventions']
    ids = data.get('prior_admissions527', [])
    need(ids and len(ids) == len(set(ids)), 'HISTORICAL_ADMISSIONS')
    need(all(i in pending and 'result' not in pending[i]
             and pending[i]['plan'] == pk.digest(brief) for i in ids), 'HISTORICAL_PLAN')
    need(data.get('role') in {'technical', 'diagnostic'} and data.get('observations')
         and all(x.get('status') in {'UNKNOWN', 'NOT_TESTED', 'FAIL'}
                 for x in data['observations']), 'HISTORICAL_NO_PASS')
    need(set(x['requirement'] for x in data['observations']) ==
         set(pending[i]['key'] for i in ids), 'HISTORICAL_SCOPE')
    return dict(state, brief=brief)


def contract(root, brief, *, required=None):
    faithful = {r['id'] for r in brief.get('references', []) if r.get('role') == 'faithful_motion'}
    if required is None:
        required = bool(faithful and policy(root))
    registration = brief.get('reference_staging527')
    need(registration is not None or not required, 'REGISTRATION_REQUIRED')
    if registration is None:
        return None
    need(registration.get('version') == 1, 'VERSION')
    refs = rc.unique(registration.get('references', []))
    need(faithful <= set(refs), 'FAITHFUL_REFERENCE_COVERAGE')
    for ref in refs.values():
        need(type(ref.get('mirrored_for_analysis')) is bool, 'FACING_DECLARATION')
        for key in ('physical_hands', 'camera_comparison', 'body_scale', 'projection_limits', 'role_limits'):
            need(text(ref.get(key)), 'REFERENCE_' + key.upper())
        phases = ref.get('phase_frames')
        need(isinstance(phases, dict) and phases and all(text(k) and isinstance(v, list) and v
             and all(type(n) is int and n >= 0 for n in v) for k, v in phases.items()), 'REFERENCE_PHASES')
    frame = registration.get('body_frame', {})
    for key in ('support', 'torso_shoulders', 'gesture_plane', 'attention_target',
                'camera_vs_attention', 'contacts', 'frozen_domains'):
        need(text(frame.get(key)), 'BODY_' + key.upper())
    criteria = rc.unique(brief.get('production_contract397', {}).get('criteria', []))
    targets = rc.unique(registration.get('targets', []))
    need(targets, 'POSITIVE_TARGETS_REQUIRED')
    positives = []
    for row in targets.values():
        need(row.get('reference') in refs, 'TARGET_REFERENCE')
        criterion = criteria.get(row.get('criterion'), {})
        need(criterion and row.get('cell') in criterion.get('cells', []), 'TARGET_CELL')
        for key in ('positive_target', 'veto', 'observation_method', 'uncertainty'):
            need(text(row.get(key)), 'TARGET_' + key.upper())
        positives.append(row['positive_target'].strip())
    need(len(set(positives)) == len(positives), 'GENERIC_PHASE_TARGET_REUSED')
    axes = registration.get('progress_axes', {})
    need(set(targets) <= set(axes) and 'contact_integrity' in axes
         and all(text(v) for v in axes.values()), 'PROGRESS_AXES')
    staging = registration.get('staging', {})
    need(staging.get('stage') in {'establish', 'correction', 'preservation_only'}, 'STAGING_STAGE')
    need(text(staging.get('first_proof')) and text(staging.get('next_dependency')),
         'STAGING_DEPENDENCY')
    if staging['stage'] == 'correction':
        checkpoint(root, registration, staging.get('checkpoint'))
    motion_phases(root, brief, registration)
    return registration


def motion_phases(root, brief, registration):
    """A mounted-frame checklist cannot stand in for a new gesture's targets.

    This closes the known519/524/527 native profile gap. Unknown future authoring
    still needs reviewed integration and a semantic completeness challenge.
    """
    authored = False
    if root is not None:
        for op in brief.get('production_contract397', {}).get('operations', []):
            if not op.get('recipe'):
                continue
            rc.binding(root, op['recipe'])
            recipe = pk.read_json(root, op['recipe']['path'])
            authored |= any(e.get('kind') == 'mounted_connection519' and
                 e.get('phase') in {'exit_boundary528', 'entry_boundary528', 'ownership_boundary528', 'wrist_axis_audit528', 'wrist_axis528', 'wrist_curve528', 'pose_drop527', 'contact_drop527', 'lowplant_drop527', 'pose_hoist530', 'arc_pose_hoist530', 'corrective_pose_hoist530', 'motion_hoist530'}
                 for e in recipe.get('edits', []))
    phase = registration.get('motion_phases')
    need(phase is not None or not authored, 'GESTURE_PHASE_TARGETS_REQUIRED')
    if phase is None:
        return None
    need(not authored or registration['staging']['stage']=='correction',
         'GESTURE_REQUIRES_STAGING_CHECKPOINT')
    need(phase.get('unit_phase') == brief.get('work_unit', {}).get('phase'), 'ACTIVE_UNIT_PHASE')
    use = brief.get('outcome_review463', {})
    rc.binding(root, use.get('manifest'))
    claims = rc.unique(pk.read_json(root, use['manifest']['path'])['claims'])
    rows = rc.unique(phase.get('targets', []))
    need(rows and {r.get('claim') for r in rows.values()} == set(use.get('claims', []))
         and len(rows) == len(use['claims']), 'ACTIVE_CLAIM_COVERAGE')
    refs = rc.unique(registration['references'])
    criteria = rc.unique(brief['production_contract397']['criteria'])
    route_binding=phase.get('camera_routes')
    need(route_binding, 'PHASE_CAMERA_ROUTES')
    rc.binding(root,route_binding);routing=pk.read_json(root,route_binding['path'])
    producer=routing.get('bindings',{}).get('producer');rc.binding(root,producer)
    need(text(routing.get('source_excerpt')) and routing['source_excerpt'] in
         rc.path(root,producer['path']).read_text(), 'CAMERA_PRODUCER_SOURCE')
    routes=routing.get('routes',[])
    need(routes and all(type(r.get('first_frame')) is int and type(r.get('last_frame')) is int
         and r['first_frame']<=r['last_frame'] and text(r.get('camera')) for r in routes), 'CAMERA_ROUTE_RANGES')
    positives = []
    for row in rows.values():
        c = claims.get(row['claim'], {})
        need(c.get('phase') == row['id'] and c.get('reference') in refs, 'PHASE_CLAIM_MAPPING')
        need(row.get('positive_target') == c.get('positive_feature'), 'PHASE_ORIGINAL_TARGET')
        need(all(row.get(k) == c.get(k) for k in ('criterion','cell','reference',
             'reference_frames','candidate_frames','views')), 'PHASE_SOURCE_FIELDS')
        criterion = criteria.get(c.get('criterion'), {})
        need(c.get('cell') in criterion.get('cells', []), 'PHASE_CELL')
        available = refs[c['reference']]['phase_frames'].get(row.get('reference_phase'), [])
        need(c.get('reference_frames') and set(c['reference_frames']) <= set(available), 'PHASE_REFERENCE_FRAMES')
        need(all(sum(r['first_frame']<=f<=r['last_frame'] for r in routes)==1
                 for f in c['candidate_frames']), 'PHASE_CAMERA_COVERAGE')
        need(text(row.get('observation_method')) and text(c.get('positive_feature')), 'PHASE_OBSERVATION')
        positives.append(c['positive_feature'].strip())
    need(len(positives) == len(set(positives)), 'GENERIC_GESTURE_TARGET_REUSED')
    return rows


def checkpoint(root, registration, binding):
    """An internal method checkpoint does not mint pose/art proof authority."""
    need(binding is not None, 'CHECKPOINT_REQUIRED')
    rc.binding(root, binding)
    value = pk.read_json(root, binding['path'])
    need(value.get('status') == 'METHOD_CHECKPOINT_PASS' and value.get('artistic_acceptance') is False,
         'CHECKPOINT_SCOPE')
    need(value.get('registration_digest') == pk.digest({k:v for k,v in registration.items()
                                                     if k not in {'staging','motion_phases'}}),
         'CHECKPOINT_REGISTRATION_DRIFT')
    comparisons(root, registration, value.get('comparisons', []))
    need(value.get('blast_radius') and not value.get('open_visible_defects'), 'CHECKPOINT_OPEN_DEFECTS')
    return value


def comparisons(root, registration, rows):
    need(isinstance(rows, list) and rows, 'COMPARISON_COVERAGE')
    actual = rc.unique(rows)
    targets = rc.unique(registration['targets'])
    need(set(actual) == set(targets), 'COMPARISON_COVERAGE')
    for item in actual.values():
        need(item.get('status') == 'PASS', 'COMPARISON_FAILED_OR_MISSING')
        for key in ('reference_observation', 'candidate_observation', 'largest_mismatch', 'projection_limits'):
            need(text(item.get(key)), 'COMPARISON_' + key.upper())
        for key in ('reference_images', 'intended_images', 'revealing_images'):
            need(item.get(key), 'PAIRED_IMAGE_EVIDENCE')
            for b in item[key]:
                rc.binding(root, b)
    return actual


def grounding(root, direction, data):
    if not policy(root) or not any(r.get('role') == 'faithful_motion' for r in direction.get('references', [])):
        return
    value = data.get('reference_staging527', {})
    need(value.get('references') and value.get('body_frame'), 'GROUNDING_REGISTRATION')


def derivation(ground, data):
    before = ground.get('reference_staging527')
    if before is None:
        return
    value = data.get('reference_staging527', {})
    need(all(value.get(k) == before.get(k) for k in ('references', 'body_frame','motion_phases')),
         'DERIVATION_REGISTRATION_LOST')
    need(value.get('targets'), 'DERIVATION_POSITIVE_TARGETS')


def strategy(derived, data):
    before = derived.get('reference_staging527')
    if before is not None:
        need(data['brief'].get('reference_staging527') == before, 'STRATEGY_REGISTRATION_LOST')


def handoff(root, con, state, reason, proposals):
    """The request's intent, not a proof/decision label, controls readiness checks.

    Existing463/485/511 validation still applies; this grants no review exception.
    Genuine authority/method/tradeoff decisions and explicit progress audits stay
    possible without pretending the failed artifact is ready for acceptance.
    """
    if not policy(root, con) or reason not in {'director_review', 'material_decision'}:
        return
    need(proposals, 'HANDOFF_DECLARATION')
    if reason == 'material_decision':
        decisions = [p for p in proposals if p.get('owner') == 'director']
        need(decisions, 'MATERIAL_OWNER')
        for proposal in decisions:
            declaration = proposal.get('handoff527', {})
            need(declaration.get('purpose') in {'resource_authority', 'method_retirement', 'creative_tradeoff'},
                 'CANDIDATE_ACCEPTANCE_REQUIRES_REVIEW')
            need(declaration.get('candidate_ready') is False and text(declaration.get('specific_decision')),
                 'MATERIAL_NOT_A_READY_CANDIDATE')
            if declaration['purpose'] == 'creative_tradeoff':
                need(declaration.get('sacrificed_targets') and text(declaration.get('audience_consequence')),
                     'EXPLICIT_TRADEOFF_REQUIRED')
        return
    registration = contract(root, state['brief'])
    if not registration:
        return
    if any(p.get('status') == 'AWAITING_DIRECTOR_WORK_PACKAGE' for p in proposals):
        from .standing_authority528 import validate_queue
        for p in proposals:
            if p.get('status') == 'AWAITING_DIRECTOR_WORK_PACKAGE':
                declaration = p.get('handoff527', {})
                need(declaration.get('purpose') == 'candidate_review', 'REVIEW_PURPOSE')
                comparisons(root, registration, declaration.get('comparisons', []))
                if registration.get('motion_phases'):
                    motion = motion_phases(root, state['brief'], registration)
                    comparisons(root, {'targets':[dict(id=k) for k in motion]},
                                declaration.get('motion_comparisons', []))
                validate_queue(root, con, state, p)
        return  # Pending human judgment; no legacy phase-PASS contradiction.
    queues = [p for p in proposals if p.get('status') in {'AWAITING_DIRECTOR_AV',
               'AWAITING_DIRECTOR_PHASE_AV', 'AWAITING_DIRECTOR_STATIC_REVIEW'}]
    need(queues, 'REVIEW_QUEUE_REQUIRED')
    for queue in queues:
        declaration = queue.get('handoff527', {})
        need(declaration.get('purpose') == 'candidate_review', 'REVIEW_PURPOSE')
        comparisons(root, registration, declaration.get('comparisons', []))
        if registration.get('motion_phases'):
            motion = motion_phases(root, state['brief'], registration)
            comparisons(root, {'targets':[dict(id=k) for k in motion]},
                        declaration.get('motion_comparisons', []))
        need(not queue.get('open_visible_defects'), 'HANDOFF_OPEN_DEFECTS')
