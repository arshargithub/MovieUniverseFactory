"""Typed397 contracts: deterministic evidence/order checks, fallible art judgment."""
import json
import math
from . import production_knowledge as pk
from . import review_control as rc
from .production_governance import need

KINDS = {'measurement', 'evidence', 'judgment', 'authority'}
PROOFS = {'transport', 'target_form', 'pose_form', 'continuous', 'finish'}


def text(v):
    return isinstance(v, str) and bool(v.strip())


def metric_conditions(c):
    return {k: c[k] for k in ('metric_key', 'comparator', 'threshold',
                              'coordinate_space', 'profile', 'cells')}


def calibrated_metric(root, c):
    """Bound comparator controls, not a scientific or artistic truth oracle.

    The positive and negative control must have real, bound measurements and
    candidate artifacts in exactly the criterion's declared use conditions.
    """
    for name, expected in (('calibration', True), ('negative_control', False)):
        b = c.get(name)
        need(isinstance(b, dict), 'METRIC_CALIBRATION_BINDING')
        rc.binding(root, b)
        p = rc.path(root, b['path'])
        need(p.suffix == '.json' and p.stat().st_size <= 1024*1024, 'METRIC_CALIBRATION_BOUND')
        d = json.loads(p.read_text())
        need(type(d.get('schema')) is int and d['schema'] == 1 and d.get('purpose') == name and
             d.get('conditions') == metric_conditions(c) and text(d.get('applicability')),
             'METRIC_CALIBRATION_CONDITIONS')
        control = d.get('control', {})
        candidate = control.get('candidate', {})
        need(text(candidate.get('version')) and isinstance(candidate.get('artifacts'),dict)
             and candidate['artifacts'], 'METRIC_CONTROL_CANDIDATE')
        for artifact in candidate['artifacts'].values(): rc.binding(root, artifact)
        measurement = control.get('measurement')
        need(isinstance(measurement, dict), 'METRIC_CONTROL_MEASUREMENT')
        rc.binding(root, measurement)
        q = rc.path(root, measurement['path'])
        need(q.suffix == '.json' and q.stat().st_size <= 1024*1024, 'METRIC_CONTROL_BOUND')
        raw = json.loads(q.read_text())
        need(control.get('cell') in c['cells'] and raw.get('cell') == control['cell'] and
             raw.get('candidate_digest') == pk.digest(candidate) and
             raw.get('coordinate_space') == c['coordinate_space'] and raw.get('profile') == c['profile'],
             'METRIC_CONTROL_CONDITIONS')
        value = raw.get(c['metric_key'])
        need(type(value) in {int, float} and math.isfinite(value), 'METRIC_CONTROL_VALUE')
        threshold = c['threshold']
        actual = {'eq': value == threshold, 'lte': value <= threshold, 'gte': value >= threshold}[c['comparator']]
        need(actual is expected, 'METRIC_CONTROL_DOES_NOT_DISCRIMINATE')


def scope_contract(root, d):
    for k in ('question', 'first_operation', 'success_next', 'failure_next',
              'smaller_proof', 'coupling_counterexample', 'discriminator'):
        need(text(d.get(k)), 'SCOPE_' + k.upper())
    need(d['success_next'] != d['failure_next'], 'NONDISCRIMINATING_SCOPE')
    need(d.get('decision') in {'split', 'keep', 'merge', 'change_method', 'retire'}, 'SCOPE_DECISION')
    need(isinstance(d.get('prerequisites'), list), 'SCOPE_PREREQUISITES')
    if d['decision']=='split':
        children=rc.unique(d.get('children',[]));need(len(children)>=2,'SPLIT_NEEDS_CHILD_PROOFS')
        seen=set()
        for child in children.values():
            need(text(child.get('question')) and text(child.get('acceptance')) and
                 isinstance(child.get('depends_on'),list) and set(child['depends_on'])<=seen,'CHILD_PROOF_DEPENDENCY')
            need(child.get('proof_kind') in PROOFS and child.get('criteria') and
                 len(set(child['criteria'])) == len(child['criteria']) and
                 all(text(x) for x in child['criteria']), 'CHILD_PROOF_CONTRACT')
            need(child.get('operation_ids') and len(set(child['operation_ids'])) == len(child['operation_ids'])
                 and all(text(x) for x in child['operation_ids']), 'CHILD_OPERATION_CONTRACT')
            seen.add(child['id'])
        operation_ids = [op for child in children.values() for op in child['operation_ids']]
        need(len(operation_ids) == len(set(operation_ids)), 'CHILD_OPERATION_OWNERSHIP')
        need(d.get('current_child') in children,'CURRENT_CHILD_REQUIRED')
    need(d.get('changes') and all(text(x.get('domain')) and text(x.get('control'))
                                 for x in d['changes']), 'CAUSAL_CHANGE_SET')
    groups = {x['control'] for x in d['changes']}
    need(len(groups) == 1 or text(d.get('necessary_coupling')), 'UNCONTROLLED_MULTIPLE_CONTRASTS')
    need(d.get('invariants') and all(x.get('owner') in {'director', 'consumer', 'method', 'numeric'}
            and text(x.get('condition')) for x in d['invariants']), 'INVARIANT_OWNERSHIP')
    need(isinstance(d.get('evidence'), dict) and d['evidence'], 'SCOPE_EVIDENCE')
    for b in d['evidence'].values(): rc.binding(root, b)


def validate(root, brief, steps=None, *, required=False):
    d = brief.get('production_contract397')
    need(d is not None or not required, 'STAGE_CONTRACT_REQUIRED')
    if d is None: return None
    from . import outcome_review463 as outcome
    outcome.contract(root, brief)
    for proof in d.get('input_proofs', []):
        if proof.get('requires_outcome_claims463'):
            outcome.compatible_proof(brief, proof.get('conditions', {}),
                                     proof['requires_outcome_claims463'])
    from .failure_recovery438 import validate_policy
    validate_policy(root, brief)
    need(d.get('version') == 1 and text(d.get('family')) and text(d.get('capability')),
         'CONTRACT_VERSION_LINEAGE')
    criteria = rc.unique(d.get('criteria', []))
    reqs = rc.unique(brief['requirements'])
    need(set(criteria) == set(reqs), 'CRITERION_COVERAGE')
    refs = rc.unique(brief['references'])
    for k, c in criteria.items():
        need(type(c.get('critical')) is bool and c.get('kind') in KINDS, 'CRITERION_TYPE')
        for key in ('anchor', 'assessor', 'coordinate_space', 'profile', 'invalidation'):
            need(text(c.get(key)), 'CRITERION_' + key.upper())
        need(c.get('references') and set(c['references']) <= set(refs), 'CRITERION_REFERENCE')
        need(c.get('cells') and len(set(c['cells'])) == len(c['cells']) and
             all(text(x) for x in c['cells']), 'CRITERION_CELLS')
        need(type(c.get('human_av')) is bool and c['human_av'] == reqs[k]['director_av'], 'CRITERION_OWNER')
        if c['kind'] == 'measurement':
            need(c.get('comparator') in {'eq', 'lte', 'gte'} and type(c.get('threshold')) in {int, float}
                 and math.isfinite(c['threshold']) and text(c.get('metric_key')), 'METRIC_DEFINITION')
            calibrated_metric(root, c)
        else:
            need(c.get('threshold') is None and c.get('comparator') is None, 'SUBJECTIVE_NUMBER_IS_NOT_MEASUREMENT')
    need(set(d.get('feature_map', {})) == set(reqs) and all(isinstance(v, list) and v
         and all(text(x) for x in v) for v in d['feature_map'].values()), 'FEATURE_MAP')
    scope_contract(root, d['scope'])
    operations = d.get('operations')
    need(isinstance(operations, list) and operations, 'OPERATION_CONTRACT')
    seen, available = set(), {p['kind'] for p in d.get('input_proofs', [])}
    need(available <= PROOFS,'INPUT_PROOF_KIND')
    plan_steps = rc.unique(steps) if steps is not None else None
    for op in operations:
        need(text(op.get('id')) and op['id'] not in seen, 'OPERATION_ID')
        need(isinstance(op.get('requires'), list) and set(op['requires']) <= available, 'UNQUALIFIED_PREREQUISITE_ORDER')
        need(isinstance(op.get('produces'), list) and set(op['produces']) <= PROOFS, 'PROOF_KIND')
        need(op.get('class') in {'control', 'target', 'fit', 'binding', 'cache', 'finish', 'integration'}, 'OPERATION_CLASS')
        if op['class'] in {'fit', 'binding'}: need('target_form' in op['requires'], 'TARGET_BEFORE_FITTING')
        if op['class'] in {'cache', 'finish'}: need('pose_form' in op['requires'], 'POSE_BEFORE_DENSE_FINISH')
        need(set(op.get('prerequisite_steps', [])) <= seen, 'PROOF_STEP_ORDER')
        if plan_steps is not None:
            need(op['id'] in plan_steps and set(op.get('prerequisite_steps', [])) <= set(plan_steps[op['id']]['depends_on']),
                 'ACTUAL_STEP_DEPENDENCY_MISMATCH')
            need(op.get('recipe') == plan_steps[op['id']].get('native_recipe'), 'ACTUAL_OPERATION_BINDING')
        seen.add(op['id']); available.update(op['produces'])
    if plan_steps is not None: need(seen == set(plan_steps), 'UNCONTRACTED_OPERATION')
    need(d['scope']['first_operation'] == operations[0]['id'], 'FIRST_PROOF_NOT_EXECUTABLE')
    split_execution(d, criteria, refs)
    from . import quality_readiness511 as quality
    quality.contract(root, brief)
    from . import qualification517
    qualification517.transfer_contract(root, brief, required=required and bool(qualification517.policy(root)))
    return d


def split_execution(d, criteria, refs):
    """One eligible child per plan; its predecessor artifacts come from governance.

    Future children remain a scope DAG, not permission to execute them early.
    Canonical existence/qualification of the input proofs is checked separately
    by governance.validate_plan at admission and again at native dispatch.
    """
    scope = d['scope']
    if scope['decision'] != 'split': return
    children = rc.unique(scope['children'])
    current = children[scope['current_child']]
    for child in children.values():
        need(set(child['criteria']) <= set(criteria), 'CHILD_CRITERION_UNKNOWN')
    ops = d['operations']
    need(set(current['operation_ids']) == {o['id'] for o in ops}, 'CHILD_EXECUTION_MAPPING')
    need(current['proof_kind'] in {p for o in ops for p in o['produces']}, 'CHILD_PROOF_NOT_PRODUCED')
    proofs = d.get('input_proofs', [])
    for predecessor in current['depends_on']:
        child = children[predecessor]
        matches = [p for p in proofs if p.get('child') == predecessor and
                   p.get('kind') == child['proof_kind'] and
                   p.get('conditions', {}).get('child') == predecessor and
                   p['conditions'].get('child_digest') == pk.digest(child) and
                   p['conditions'].get('child_criteria_digest') == child_criteria_digest(d,child) and
                   p['conditions'].get('child_reference_digest') == child_reference_digest(d,child,refs)]
        need(len(matches) == 1, 'CHILD_PREREQUISITE_UNQUALIFIED')
        need(child['proof_kind'] in ops[0]['requires'], 'CHILD_PREREQUISITE_NOT_CONSUMED')
        need(ops[0]['id'] in matches[0].get('consumer_steps',[]) and
             isinstance(matches[0].get('artifact'),dict), 'CHILD_INPUT_ARTIFACT_BINDING')


def child_criteria_digest(d, child):
    criteria = rc.unique(d['criteria'])
    return pk.digest([criteria[k] for k in child['criteria']])


def child_reference_digest(d, child, refs):
    criteria = rc.unique(d['criteria'])
    used = {r for k in child['criteria'] for r in criteria[k]['references']}
    return pk.digest({r:refs[r] for r in sorted(used)})


def child_proof(d, criteria, kind, references):
    """Conditions are parent-derived, not supplied as a builder PASS assertion."""
    if d['scope']['decision'] != 'split': return {}
    child = rc.unique(d['scope']['children'])[d['scope']['current_child']]
    need(set(criteria) == set(child['criteria']) and kind == child['proof_kind'], 'CHILD_PROOF_COVERAGE')
    return dict(child=child['id'], child_digest=pk.digest(child),
                child_criteria_digest=child_criteria_digest(d,child),
                child_reference_digest=child_reference_digest(d,child,rc.unique(references)))


def native_operation(root, state, step, recipe, prior_runs, prior_reviews, *, parent=None):
    from . import quality_readiness511 as quality
    quality.contract(root, state['brief'])
    d = state['brief'].get('production_contract397')
    need(d is not None, 'NATIVE_CONTRACT_REQUIRED')
    op = next((x for x in d['operations'] if x['id'] == step), None)
    need(op is not None, 'NATIVE_OPERATION_NOT_CONTRACTED')
    kinds = {e['kind'] for e in (recipe or {}).get('edits', [])}
    # A conservative reviewed classification, not inference from a model's label.
    # Broad inherited custom handlers require a positive form; new classifications
    # need reviewed integration. Raw numeric controls are not an art proof.
    if kinds == {'abhay_import402'}:
        need(op['class']=='control' and not op['requires'] and op['produces']==['transport'], 'SOURCE_IMPORT_IS_TRANSPORT_ONLY')
    elif kinds == {'mounted_original_material417'}:
        need(op['class']=='control' and not op['requires'] and op['produces']==['transport'], 'MATERIAL417_CONTROL_ONLY')
    elif kinds == {'mounted_manual412_field','mounted_original_material417'}:
        need(op['class']=='target' and set(op['requires'])<= {'transport'} and op['produces']==['transport'], 'MATERIAL417_MANUAL_TARGET_ONLY')
    elif kinds == {'mounted_anatomy386_clay'}:
        need(op['class']=='control' and not op['requires'] and op['produces']==['transport'], 'CLAY412_DIAGNOSTIC_ONLY')
    elif kinds in ({'mounted_pivot416'},{'mounted_pivot416','mounted_anatomy386_clay'}):
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'PIVOT416_DIAGNOSTIC_TARGET')
    elif kinds == {'mounted_manual412_field','mounted_anatomy386_clay'}:
        need(op['class']=='target' and set(op['requires'])<= {'transport'} and op['produces']==['transport'], 'CLAY412_UNQUALIFIED_MANUAL_TARGET_ONLY')
    elif kinds == {'mounted_manual412_field'}:
        need(op['class']=='target' and set(op['requires'])<= {'transport'} and op['produces']==['transport'], 'MANUAL412_UNQUALIFIED_TARGET_ONLY')
    elif kinds in ({'mounted_causal409_export'},{'mounted_forward412_inspect'},
                   {'mounted_tail426_inspect'},{'mounted_leader429_inspect'}):
        need(op['class']=='control' and not op['requires'] and op['produces']==['transport'], 'CAUSAL_EXPORT_IS_TRANSPORT_ONLY')
    elif kinds == {'mounted_rein_transition454_repair'}:
        need(op['class']=='integration' and set(op['requires'])=={'target_form'} and op['produces']==['transport'], 'REPAIR454_QUALIFIED_STATIC_SOURCE_REQUIRED')
    elif kinds == {'mounted_grip475_field'}:
        need(state['brief'].get('outcome_review463'), 'FIELD475_OUTCOME_REQUIRED')
        need(op['produces']==['transport'], 'FIELD475_NOT_ART_PASS')
        if recipe['edits'][0]['phase']=='inspect':
            need(op['class']=='control' and not op['requires'],'FIELD475_READONLY_FIRST')
        else:
            need(op['class']=='integration' and set(op['requires'])=={'target_form'},'FIELD475_ACTUAL_FORM_REQUIRED')
    elif kinds == {'mounted_connection519'}:
        if recipe['edits'][0]['phase'] in {'inspect_owners530','inspect_props530','inspect_hoist530','inspect_quality528','inspect_boundary528','inspect_wrist528','inspect','inspect_staging527','inspect_drop524'}:
            need(op['class']=='control' and not op['requires'] and op['produces']==['transport'],
                 'CONNECTION519_INSPECTION_ONLY')
        else:
            need(op['class']=='binding' and op['requires']==['target_form'] and op['produces']==['transport'],
                 'CONNECTION519_EXACT_STATIC_FORM_BEFORE_BINDING')
    elif kinds == {'mounted_grip_fk482'} and recipe['edits'][0]['phase'] in {'diagnose501','verify501','anatomy502','source502'}:
        need(state['brief'].get('outcome_review463'), 'GRIP501_OUTCOME_REQUIRED')
        need(op['class']=='control' and not op['requires'] and op['produces']==['transport'], 'GRIP501_DIAGNOSTIC_TRANSPORT_ONLY')
    elif kinds in ({'mounted_grip_fk482'},{'mounted_powergrip481'},{'mounted_grip479'},{'mounted_spear469'},{'mounted_spear471'},{'mounted_grip474'},{'mounted_grip475'},{'mounted_thumb475'},{'mounted_thumb477'}):
        need(state['brief'].get('outcome_review463'), 'SPEAR469_OUTCOME_REQUIRED')
        need(op['produces']==['transport'], 'SPEAR469_NOT_ART_PASS')
        if recipe['edits'][0]['phase']=='inspect':
            need(op['class']=='control' and not op['requires'], 'SPEAR469_INSPECT_ONLY')
        else:
            need(op['class']=='target' and set(op['requires'])=={'transport'}, 'SPEAR469_INSPECTION_BEFORE_CARRY')
    elif kinds == {'mounted_rein466'}:
        need(state['brief'].get('outcome_review463'), 'REIN466_OUTCOME_REQUIRED')
        phase=recipe['edits'][0]['phase']
        need(op['produces']==['transport'], 'REIN466_NOT_ART_PASS')
        if phase in {'inspect','start_inspect'}:
            need(op['class']=='control' and not op['requires'], 'REIN466_INSPECT_ONLY')
        else:
            need(op['class']=='target' and set(op['requires'])=={'transport'}, 'REIN466_INSPECTION_BEFORE_RESPONSE')
    elif kinds == {'mounted_arms463'}:
        phase=recipe['edits'][0]['phase']
        need(state['brief'].get('outcome_review463'), 'ARMS463_PAIRED_OUTCOME_REQUIRED')
        if phase=='transfer':
            need(op['class']=='integration' and set(op['requires'])=={'target_form'} and op['produces']==['transport'], 'ARMS463_TARGET_BEFORE_TRANSFER')
        else:
            need(op['class']=='target' and set(op['requires'])<= {'transport','target_form'} and op['produces']==['transport'], 'ARMS463_TARGET_NOT_ART_PROOF')
    elif kinds == {'mounted_lift457'}:
        phase=recipe['edits'][0]['phase']
        need(op['produces']==['transport'], 'LIFT457_NOT_ART_PASS')
        if phase=='transfer':
            need(op['class']=='integration' and set(op['requires'])=={'target_form'}, 'LIFT457_FORM_BEFORE_TRANSFER')
        else:
            need(op['class']=='target' and set(op['requires'])=={'pose_form'}, 'LIFT457_RETAINED_WRIST_POSE_REQUIRED')
    elif kinds == {'mounted_flag457_refresh'}:
        need(op['class']=='integration' and set(op['requires'])=={'pose_form'} and op['produces']==['transport'], 'FLAG457_POSE_BEFORE_CLOTH')
    elif kinds == {'mounted_wrist457'}:
        phase=recipe['edits'][0]['phase']
        if phase=='transfer':
            need(op['class']=='integration' and set(op['requires'])=={'target_form'} and op['produces']==['transport'], 'WRIST457_FORM_BEFORE_TRANSFER')
        else:
            need(op['class']=='target' and set(op['requires'])<= {'transport'} and op['produces']==['transport'], 'WRIST457_STATIC_ONLY_TARGET')
    elif kinds == {'mounted_flag455_refresh'}:
        need(op['class']=='integration' and set(op['requires'])=={'pose_form'} and op['produces']==['transport'], 'FLAG455_QUALIFIED_POSE_BEFORE_REFRESH')
    elif kinds == {'mounted_spear455_station'}:
        phase=recipe['edits'][0]['phase']
        if phase=='transfer':
            need(op['class']=='integration' and set(op['requires'])=={'target_form'} and op['produces']==['transport'], 'STATION455_QUALIFIED_FORM_BEFORE_TRANSFER')
        else:
            need(op['class']=='target' and set(op['requires'])<= {'transport'} and op['produces']==['transport'], 'STATION455_STATIC_TARGET_NOT_ART_PASS')
    elif kinds == {'mounted_spear455_inspect'}:
        need(op['class']=='control' and not op['requires'] and op['produces']==['transport'], 'SPEAR455_READONLY_DIAGNOSTIC_ONLY')
    elif kinds == {'mounted_hand454_transition_inspect'}:
        need(op['class']=='control' and not op['requires'] and op['produces']==['transport'], 'TRANSITION454_READONLY_DIAGNOSTIC_ONLY')
    elif kinds == {'mounted_right_support454'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'SUPPORT454_TARGET_NOT_ART_PASS')
    elif kinds == {'mounted_rein441_pose'}:
        phase=recipe['edits'][0]['phase']
        if phase=='transfer':
            need(op['class']=='integration' and set(op['requires'])=={'target_form'} and op['produces']==['transport'], 'REIN441_QUALIFIED_FORM_BEFORE_TRANSFER')
        else:
            need(op['class']=='target' and set(op['requires'])<= {'transport','pose_form'} and op['produces']==['transport'], 'REIN441_STATIC_TARGET_NOT_ART_PASS')
    elif kinds == {'mounted_grasp440_transfer'}:
        need(op['class']=='integration' and set(op['requires'])=={'target_form'} and op['produces']==['transport'], 'GRASP440_QUALIFIED_FORM_BEFORE_TRANSFER')
    elif kinds == {'mounted_grasp439_pose'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'GRASP439_TARGET_NOT_ART_PASS')
    elif kinds == {'mounted_spear436_skinfit'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'SPEAR436_OPTIMIZER_NOT_ART_PASS')
    elif kinds == {'mounted_spear435_fingers'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'SPEAR435_TARGET_NOT_GRASP_PASS')
    elif kinds == {'mounted_spear434_alignment'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'SPEAR434_TARGET_NOT_GRIP_PASS')
    elif kinds == {'mounted_hand433_control'}:
        need(op['class']=='control' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'HAND433_DIAGNOSTIC_NOT_ART')
    elif kinds == {'mounted_leader432_balance'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport','pose_form'} and op['produces']==['transport'], 'BALANCE432_TARGET_NOT_ART_PROOF')
    elif kinds == {'mounted_leader431_plant'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'PLANT431_TARGET_NOT_ART_PROOF')
    elif kinds == {'mounted_tail426_build'}:
        need(op['class']=='target' and set(op['requires']) <= {'transport'} and op['produces']==['transport'], 'TAIL426_TARGET_NOT_ART_PROOF')
    elif 'mounted_horse_cache376' in kinds:
        need(op['class'] == 'cache' and 'pose_form' in op['requires'], 'ACTUAL_CACHE_REQUIRES_POSE_PROOF')
    elif kinds in ({'sikh_rider_dressed_head'},{'sikh_rider_surface_loft'}):
        unit_id = state['brief']['work_unit']['id']
        crown_fit = (unit_id == 'crown_fit_and_winding' and kinds == {'sikh_rider_surface_loft'}
                     and recipe['edits'][0].get('phase') == 'smooth_groom_and_wrap'
                     and state['brief'].get('micro_unit555', {}).get('unit') == 'crown')
        winding_fit = (unit_id == 'crown_fit_and_winding'
                       and kinds == {'sikh_rider_surface_loft'}
                       and recipe['edits'][0].get('phase') == 'continuous_winding_proof'
                       and state['brief'].get('micro_unit555', {}).get('unit') == 'cloth_winding'
                       and bool(state['brief'].get('checkpoint569')))
        shamla_fit = (unit_id == 'released_shamla_fit' and kinds == {'sikh_rider_surface_loft'}
                      and recipe['edits'][0].get('phase') == 'released_shamla_shoulder_fit'
                      and state['brief'].get('micro_unit555', {}).get('unit') == 'released_shamla'
                      and bool(state['brief'].get('checkpoint569')))
        jacket_fit = (unit_id == "seated_jacket_shoulder" and kinds == {"sikh_rider_surface_loft"}
                      and recipe["edits"][0].get("phase") in {"seated_weighted_jacket", "posed_shoulder_and_independent_leather", "pattern_cut_riding_coat", "outer_wrap_over_riding_tunic"}
                      and state["brief"].get("micro_unit555", {}).get("unit") == "seated_jacket"
                      and bool(state["brief"].get("checkpoint569")))
        pattern_fit = (unit_id == 'fixed_width_shamla_fit' and kinds == {'sikh_rider_surface_loft'}
                       and recipe['edits'][0].get('phase') in {'fixed_width_shamla_endpoints', 'fixed_width_on_mounted_wrap', 'fit_end_under_current_turban', 'bias_cut_mounted_cotton', 'wrapping_on_registered_dressed_neck'}
                       and state['brief'].get('micro_unit555', {}).get('unit') == 'fixed_width_shamla'
                       and bool(state['brief'].get('checkpoint569')))
        need(state['task'] == 'sikh552-rider-face-turban' and op['class']=='target'
             and not op['requires'] and op['produces']==['transport'] and (unit_id == 'rider_dressed_proof' or crown_fit or winding_fit or shamla_fit or pattern_fit or jacket_fit),
             'SIKH_RIDER_DRESS_DIAGNOSTIC_ONLY')
    elif kinds == {'sikh_rider_facebuilder_fit'}:
        need(state['task'] == 'sikh552-rider-face-turban' and op['class'] == 'target'
             and not op['requires'] and op['produces'] == ['transport'], 'SIKH_RIDER_FIT_IS_SOURCE_ONLY')
    elif kinds - {'bone_pose', 'bone_location', 'bone_scale', 'mesh'}:
        need(op['class'] in {'fit', 'binding', 'integration'} and 'target_form' in op['requires'],
             'CUSTOM_AUTHORING_REQUIRES_TARGET_PROOF')
    elif 'mesh' in kinds:
        need(op['class'] in {'target', 'fit'}, 'GEOMETRY_IS_NOT_TRANSPORT')
    supplied = set()
    for proof in d.get('input_proofs', []):
        if step in proof.get('consumer_steps',[]):
            need(proof.get('artifact') == parent, 'INPUT_PROOF_NATIVE_SOURCE_MISMATCH')
            if proof.get('diagnostic528'):
                from .standing_authority528 import diagnostic_input
                diagnostic_input(root, state['brief'], proof, step, state)
            supplied.add(proof['kind'])
    for dep in op.get('prerequisite_steps', []):
        need(dep in prior_runs and dep in prior_reviews, 'PREREQUISITE_NOT_REVIEWED')
        prior = next(x for x in d['operations'] if x['id'] == dep)
        verdict = prior_reviews[dep]
        need(verdict['verdict'] == 'PASS' and not verdict['open_defects'], 'PREREQUISITE_FAILED')
        for kind in prior['produces']:
            if kind != 'transport' and kind in op['requires']:
                from . import output_review485
                output_review485.require_prerequisite(root, verdict)
            if kind != 'transport':
                need(any(k == 'frame' or k.startswith('frame_') for k in prior_runs[dep]['artifacts']),
                     'ART_PROOF_REQUIRES_NATIVE_IMAGE')
                need(verdict.get('proof_kinds397') and kind in verdict['proof_kinds397'], 'UNQUALIFIED_PROOF_KIND')
                if kind in op['requires']:
                    source = prior_runs[dep]['artifacts'].get('native',prior_runs[dep].get('parent'))
                    need(source == parent, 'PREREQUISITE_NATIVE_SOURCE_MISMATCH')
            supplied.add(kind)
    need(set(op['requires']) <= supplied, 'ACTUAL_PROOF_PREREQUISITE_MISSING')
    return op


def native_review(state, step, run, verdict):
    d = state['brief'].get('production_contract397')
    if d is None: return []
    op = next(x for x in d['operations'] if x['id'] == step)
    claimed = verdict.get('proof_kinds397', [])
    need(isinstance(claimed, list) and set(claimed) <= set(op['produces']), 'UNPLANNED_PROOF_CLAIM')
    if verdict['verdict'] != 'PASS': need(not claimed, 'FAILED_PROOF_CANNOT_QUALIFY')
    if set(claimed) - {'transport'}:
        need(any(k == 'frame' or k.startswith('frame_') for k in run['artifacts']), 'ART_PROOF_REQUIRES_NATIVE_IMAGE')
        need('continuous' not in claimed, 'CONTINUOUS_MOTION_REQUIRES_DIRECTOR_AV')
        need(set(claimed)-{'transport'} <= {x.get('proof_kind') for x in verdict.get('subproofs397',[])},
             'ART_PROOF_NEEDS_TYPED_SUBPROOF')
    return claimed


def review(root, brief, candidate, result, *, subset=None):
    d = brief.get('production_contract397')
    if d is None: return [], [], []
    from . import outcome_review463 as outcome
    outcome.review(root, brief, candidate, result, subset=subset)
    criteria = rc.unique(d['criteria'])
    if subset is not None: criteria = {k: criteria[k] for k in subset}
    checks = rc.unique(result.get('contract_checks397', []))
    need(set(checks) == set(criteria), 'TYPED_REVIEW_COVERAGE')
    evidence = result.get('evidence', {})
    bad, missing, passed_features = [], [], []
    digest = pk.digest(candidate)
    rejected={r['binding']['sha256'] for r in brief['references'] if r['role']=='negative_control'}
    need(not rejected.intersection(b['sha256'] for b in candidate['artifacts'].values()),'KNOWN_REJECTED_ARTIFACT')
    reqs = rc.unique(brief['requirements'])
    for key, c in criteria.items():
        v = checks[key]
        need(v.get('status') in {'PASS', 'FAIL', 'UNKNOWN', 'NOT_RUN'}, 'TYPED_VERDICT')
        need(text(v.get('observation')), 'TYPED_OBSERVATION')
        cells = rc.unique(v.get('cells', []))
        need(set(cells) == set(c['cells']), 'TYPED_CELL_COVERAGE')
        failed, unknown = False, False
        for cell in cells.values():
            need(cell.get('status') in {'PASS', 'FAIL', 'UNKNOWN', 'NOT_RUN'}, 'CELL_VERDICT')
            if cell['status'] in {'NOT_RUN', 'UNKNOWN'}:
                unknown = True; continue
            ids = cell.get('evidence', [])
            need(ids and set(ids) <= set(evidence), 'CELL_EVIDENCE')
            for eid in ids:
                e = evidence[eid]; rc.binding(root, e['binding'])
                need(e.get('candidate_digest') == digest and e.get('mode') in reqs[key]['modes'], 'CELL_CANDIDATE_MODE')
            need(set(reqs[key]['modes']) <= {evidence[x]['mode'] for x in ids}, 'CELL_MODALITY_COVERAGE')
            if c['kind'] == 'measurement':
                calibrated_metric(root, c)
                measurement = next((evidence[x] for x in ids if evidence[x]['mode'] == 'technical'), None)
                need(measurement is not None, 'MEASUREMENT_ARTIFACT_REQUIRED')
                p = rc.path(root, measurement['binding']['path'])
                need(p.stat().st_size <= 1024*1024 and p.suffix == '.json', 'MEASUREMENT_BOUND')
                raw = json.loads(p.read_text())
                need(raw.get('coordinate_space') == c['coordinate_space'] and raw.get('profile') == c['profile']
                     and raw.get('candidate_digest') == digest and raw.get('cell') == cell['id'], 'MEASUREMENT_CONDITIONS')
                value = raw.get(c['metric_key'])
                need(type(value) in {int, float} and math.isfinite(value), 'MEASUREMENT_VALUE')
                t = c['threshold']; computed = {'eq': value == t, 'lte': value <= t, 'gte': value >= t}[c['comparator']]
                need((cell['status'] == 'PASS') is computed, 'MEASUREMENT_VERDICT_CONTRADICTION')
            if cell['status'] == 'FAIL': failed = True
        if c['human_av']:
            need(v['status'] != 'PASS' and all(x['status'] != 'PASS' for x in cells.values()), 'HUMAN_AV_CANNOT_SELF_PASS')
        need(not (v['status'] == 'PASS' and (failed or unknown)), 'AGGREGATE_CONTRADICTS_CELLS')
        if failed or v['status'] == 'FAIL': bad.append(key)
        elif unknown or v['status'] in {'UNKNOWN', 'NOT_RUN'}:
            if not c['human_av']: missing.append(key)
        else: passed_features.extend(d['feature_map'][key])
    # Contradictions with the existing review are checked, not overridden.
    if subset is None:
        old = rc.unique(result['checks'])
        for k in checks:
            need(not (old[k]['status'] == 'PASS' and checks[k]['status'] != 'PASS'), 'LEGACY_AGGREGATE_CONTRADICTION')
    return bad, missing, sorted(set(passed_features))


def compact_packet(packet, governance, *, maximum=24576, source_transport402=False):
    """Lossless dependency manifest, stage-specific bodies, hard mandatory floor.

    Does not shrink host conversation. Overflow blocks; it never drops rules.
    """
    p = json.loads(json.dumps(packet))
    bodies = p.get('planning_inputs', {})
    dependencies = {k: pk.digest(v) for k, v in bodies.items()}
    step = p.get('planning_step')
    needed = {'GROUNDING': [], 'DERIVING': ['GROUNDING'],
              'STRATEGIZING': ['GROUNDING', 'DERIVING'],
              'CHALLENGING': list(bodies)}.get(step, [])
    p['planning_inputs'] = {k: bodies[k] for k in needed if k in bodies}
    if step == 'CHALLENGING' and 'STRATEGIZING' in p['planning_inputs']:
        # The brief is already in STRATEGIZING; no duplicated top-level copy.
        p.pop('brief', None)
    if source_transport402:
        #402: source metadata is already a separate, explicitly supplied context
        # envelope. Losslessly share duplicated authority/binding/reference tables;
        # never move requirements, judgments, operation contracts or free prose.
        # This lowers transport duplication, not total LLM context or rule coverage.
        if isinstance(p.get('source_context'), dict) and len(json.dumps({k:v for k,v in p.items() if k not in {'source_context','grounding_knowledge'}}).encode()) > maximum:
            shared = p['source_context'].setdefault('shared_metadata402', {})
            def binding_table(v):
                def bound(x):
                    return isinstance(x,dict) and set(x)=={'path','sha256'} and all(isinstance(y,str) for y in x.values())
                return (bound(v) or isinstance(v,list) and bool(v) and all(bound(x) for x in v) or
                        isinstance(v,dict) and bool(v) and all(bound(x) for x in v.values()))
            def project(value, path='packet'):
                if isinstance(value, dict):
                    for key, child in list(value.items()):
                        if key == 'source_context': continue
                        # Pure path/hash evidence is the same source metadata wherever
                        # it occurs. Never move observations, decisions or metrics.
                        if (binding_table(child) and len(json.dumps(child))>120 or
                            key in {'context_sources', 'source_bindings', 'references', 'reference_readiness'} and isinstance(child, (dict,list)) and len(json.dumps(child)) > 800):
                            ident = pk.digest(child)
                            shared.setdefault(ident, child)
                            value[key] = {'source_metadata402': ident}
                        else: project(child, path+'/'+key)
                elif isinstance(value,list):
                    for child in value: project(child,path)
            project(p)
            if shared:
                p['metadata_instruction402'] = 'Source metadata tables are shared without omission in source_context.shared_metadata402. Use expand_packet402 before machine consumption; read applicable exact tables for semantic review. Requirements, operations and judgments remain in phase bodies. No total-context saving is implied.'
            else: p['source_context'].pop('shared_metadata402',None)
        triggers=p.get('retrospective',{}).get('trigger_events386')
        if triggers and isinstance(p.get('source_context'),dict) and (isinstance(triggers,list) or isinstance(triggers,dict) and 'prefix_table502' in triggers):
            if isinstance(triggers,dict):
                from .retro_trigger_codec502 import decode_table
                decode_table(triggers)
            # Opaque historical IDs are dependency metadata, not review instructions.
            # All gates/statuses/digests remain hot; the full ID table remains inline.
            ident=pk.digest(triggers)
            p['source_context'].setdefault('trigger_tables402',{})[ident]=triggers
            p['retrospective']['trigger_events386']={'source_trigger_table402':ident}
            p['trigger_instruction402']='Expand exact opaque trigger IDs from source_context.trigger_tables402 with expand_packet402 before gate inspection. All active findings/statuses and exact digests remain in the stage body.'
        if isinstance(p.get('source_context'),dict) and 'metadata_instruction402' in p:
            for gate in p.get('retrospective',{}).get('gates',{}).values():
                if isinstance(gate.get('triggers'),list) and len(json.dumps(gate['triggers']))>100:
                    ident=pk.digest(gate['triggers'])
                    p['source_context'].setdefault('gate_trigger_tables402',{})[ident]=gate['triggers']
                    gate['triggers']={'source_gate_triggers402':ident}
            # Fixed factory contract schemas and opaque integrity maps belong beside
            # exact source metadata. They stay inline and mandatory, never summarized.
            for name in ('reference_contract','expert_contract','planning_contract','reference_digests'):
                if name in p and isinstance(p[name],dict):
                    ident=pk.digest(p[name]);p['source_context'].setdefault('shared_metadata402',{})[ident]=p[name]
                    p[name]={'source_metadata402':ident}
            retro=p.get('retrospective',{})
            if isinstance(retro.get('gate_digests386'),dict):
                ident=pk.digest(retro['gate_digests386']);p['source_context'].setdefault('shared_metadata402',{})[ident]=retro['gate_digests386'];retro['gate_digests386']={'source_metadata402':ident}
            revision=p.get('direction_revision',{})
            if isinstance(revision.get('source_context'),dict):
                ident=pk.digest(revision['source_context'])
                p['source_context'].setdefault('shared_metadata402',{})[ident]=revision['source_context']
                revision['source_context']={'source_metadata402':ident}
        # Repeated prose is shown once with exact hash references, never summarized.
        # This applies only to overflow; ordinary packets keep their old shape.
        if len(json.dumps({k:v for k,v in p.items() if k not in {'source_context','grounding_knowledge'}}).encode()) > maximum:
            counts={}
            def count_text(v):
                if isinstance(v,str) and len(v)>=32:counts[v]=counts.get(v,0)+1
                elif isinstance(v,dict):
                    for k,x in v.items():
                        if k!='source_context':count_text(x)
                elif isinstance(v,list):
                    for x in v:count_text(x)
            count_text(p)
            # Interning a twice-used64-byte hash costs more than showing it twice:
            # the table also carries its own64-byte integrity hash and references.
            # Share only when the serialized text table is conservatively smaller.
            # All text/metadata stays present and the existing hard cap is unchanged.
            repeated=[v for v,n in counts.items() if n>1 and
                n*len(json.dumps(v,ensure_ascii=False).encode()) >
                len(json.dumps({'text':v,'sha256':pk.digest(v)},ensure_ascii=False).encode())+n*24+8]
            text_ids={v:i for i,v in enumerate(repeated)}
            texts=[{'text':v,'sha256':pk.digest(v)} for v in repeated]
            def share_text(v):
                if isinstance(v,str) and v in text_ids:return {'t402':text_ids[v]}
                if isinstance(v,dict):return {k:(x if k=='source_context' else share_text(x)) for k,x in v.items()}
                if isinstance(v,list):return [share_text(x) for x in v]
                return v
            if texts:
                p=share_text(p);p['shared_text402']=texts
                p['shared_text_instruction402']='Repeated prose is supplied once in shared_text402; expand_packet402 restores every exact occurrence before machine consumption. No summary or rule omission.'
        # Exact repeated structured applications (e.g. one historical-source
        # disposition repeated across many IDs) are one visible value, not summaries.
        counts_v={};values_v={}
        def count_value(v):
            if isinstance(v,(dict,list)):
                key=pk.digest(v)
                if len(json.dumps(v))>=48:counts_v[key]=counts_v.get(key,0)+1;values_v[key]=v
                if isinstance(v,dict):
                    for k,x in v.items():
                        if k not in {'source_context','shared_text402'}:count_value(x)
                else:
                    for x in v:count_value(x)
        if 'shared_text402' in p or 'metadata_instruction402' in p:count_value(p)
        table_v=[];ids_v={}
        def share_value(v):
            if isinstance(v,(dict,list)) and counts_v.get(pk.digest(v),0)>1 and (
                counts_v[pk.digest(v)]*len(json.dumps(v,ensure_ascii=False).encode()) >
                len(json.dumps({'value':v,'sha256':pk.digest(v)},ensure_ascii=False).encode())+
                counts_v[pk.digest(v)]*24+8):
                key=pk.digest(v)
                if key not in ids_v:ids_v[key]=len(table_v);table_v.append({'value':v,'sha256':key})
                return {'v402':ids_v[key]}
            if isinstance(v,dict):return {k:(x if k in {'source_context','shared_text402'} else share_value(x)) for k,x in v.items()}
            if isinstance(v,list):return [share_value(x) for x in v]
            return v
        p=share_value(p)
        if table_v:p['shared_values402']=table_v
    p['dependency_manifest397'] = dependencies
    p['governance397'] = governance
    p['packet_digest397'] = pk.digest(p)
    dynamic = {k: v for k, v in p.items() if k not in {'source_context', 'grounding_knowledge'}}
    encoded = json.dumps(dynamic, sort_keys=True, ensure_ascii=False).encode()
    need(len(encoded) <= maximum, 'CONTEXT_OVERFLOW_RECONCILE_NO_TRUNCATION')
    return p


def expand_packet402(packet):
    """Restore exact source metadata. No instruction/reference can disappear."""
    import copy
    p=copy.deepcopy(packet)
    values=p.pop('shared_values402',[])
    def expand_value(v):
        if isinstance(v,dict):
            if set(v)=={'v402'}:
                i=v['v402'];need(type(i) is int and 0<=i<len(values) and pk.digest(values[i]['value'])==values[i]['sha256'],'CORRUPT_SHARED_VALUE402');return copy.deepcopy(values[i]['value'])
            return {k:expand_value(x) for k,x in v.items()}
        if isinstance(v,list):return [expand_value(x) for x in v]
        return v
    p=expand_value(p)
    texts=p.pop('shared_text402',[])
    def expand_text(v):
        if isinstance(v,dict):
            if set(v)=={'t402'}:
                key=v['t402'];need(type(key) is int and 0<=key<len(texts) and pk.digest(texts[key]['text'])==texts[key]['sha256'],'CORRUPT_SHARED_TEXT402');return texts[key]['text']
            return {k:expand_text(x) for k,x in v.items()}
        if isinstance(v,list):return [expand_text(x) for x in v]
        return v
    p=expand_text(p);p.pop('shared_text_instruction402',None)
    shared=p.get('source_context',{}).get('shared_metadata402',{})
    def expand(value,depth=0):
        need(depth<64,'METADATA_RECURSION402')
        if isinstance(value,dict):
            if set(value)=={'source_metadata402'}:
                key=value['source_metadata402'];need(key in shared and pk.digest(shared[key])==key,'CORRUPT_SHARED_METADATA402')
                return expand(copy.deepcopy(shared[key]),depth+1)
            return {k:expand(v,depth+1) for k,v in value.items()}
        if isinstance(value,list):return [expand(v,depth+1) for v in value]
        return value
    for key in list(p):
        if key!='source_context':p[key]=expand(p[key])
    triggers=p.get('retrospective',{}).get('trigger_events386')
    if isinstance(triggers,dict) and 'prefix_table502' in triggers:
        need(p['retrospective'].get('trigger_encoding386')=='indexed_events_prefix_delta_v3','TRIGGER_TABLE_CODEC502')
        from .retro_trigger_codec502 import decode_table
        decode_table(triggers)
    elif isinstance(triggers,dict):
        need(set(triggers)=={'source_trigger_table402'},'TRIGGER_CODEC402')
        key=triggers['source_trigger_table402'];tables=p.get('source_context',{}).get('trigger_tables402',{})
        need(key in tables and pk.digest(tables[key])==key,'CORRUPT_TRIGGER_TABLE402')
        p['retrospective']['trigger_events386']=copy.deepcopy(tables[key])
        p['source_context'].pop('trigger_tables402')
    for gate in p.get('retrospective',{}).get('gates',{}).values():
        item=gate.get('triggers')
        if isinstance(item,dict):
            if set(item)=={'delta64','count'}:
                need(p['retrospective'].get('trigger_encoding386') in {'indexed_events_delta64_v2','indexed_events_prefix_delta_v3'},'GATE_TRIGGER_CODEC502')
                from .retro_trigger_codec502 import decode
                table=p['retrospective']['trigger_events386']
                if isinstance(table,dict):
                    from .retro_trigger_codec502 import decode_table
                    table=decode_table(table)
                decode(item,len(table))
                continue
            need(set(item)=={'source_gate_triggers402'},'GATE_TRIGGER_CODEC402')
            key=item['source_gate_triggers402'];tables=p.get('source_context',{}).get('gate_trigger_tables402',{})
            need(key in tables and pk.digest(tables[key])==key,'CORRUPT_GATE_TRIGGERS402')
            gate['triggers']=copy.deepcopy(tables[key])
    p.get('source_context',{}).pop('gate_trigger_tables402',None)
    if p.get('retrospective',{}).get('trigger_encoding386') in {'indexed_events_delta64_v2','indexed_events_prefix_delta_v3'}:
        from .retrospective import expand_packet_gates
        expand_packet_gates(p['retrospective'])
    p.pop('trigger_instruction402',None)
    p.pop('metadata_instruction402',None)
    if 'shared_metadata402' in p.get('source_context',{}):p['source_context'].pop('shared_metadata402')
    return p
