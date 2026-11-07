"""Scoped transfer/assessment contracts. No semantic oracle or new database.

These checks preserve evidence identity and explicit limits. Catalog expectations
are curator-authored challenges, not independent artistic ground truth.
"""
from collections import Counter
from contextlib import closing
import math
from pathlib import Path
import sqlite3

from . import production_knowledge as pk, review_control as rc


def need(ok, reason):
    if not ok:
        raise ValueError('QUALIFICATION517_' + reason)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def unique(items):
    return rc.unique(items)


def policy(root, con=None):
    if root is None:
        return None
    if con is None:
        db = Path(root) / '.runtime/factory-entry.sqlite3'
        if not db.exists(): return None
        with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)) as c:
            return policy(root, c)
    from .quality_readiness511 import event_rows
    records = event_rows(con, 'qualification_policy517')
    if not records: return None
    need(len(records) == 1, 'POLICY_CONFLICT')
    rc.binding(root, records[0]['data']['authority'])
    active=dict(records[0]['data'])
    for amendment in event_rows(con,'qualification_protocol517_amendment'):
        data=amendment['data'];need(data['before']==pk.digest(active),'PROTOCOL_AMENDMENT_CHAIN')
        rc.binding(root,data['protocol'])
        for binding in data['evidence']:rc.binding(root,binding)
        active['protocol']=data['protocol']
    return active


def adopt(controller, authority, event_id, *, principles=None, protocol=None):
    from . import output_review485 as o
    rc.binding(controller.root, authority)
    data = dict(version=1, authority=authority,
                scope='New scoped transfer, broader review and evidence use; no artistic qualification or renewed budgets')
    if principles is not None:
        rc.binding(controller.root, principles)
        data['principles']=principles
    if protocol is not None:
        rc.binding(controller.root,protocol);data['protocol']=protocol
    with controller.transaction() as con:
        need(o.policy(controller.root, con), 'REQUIRES485')
        old = policy(controller.root, con)
        need(old is None or old == data, 'POLICY_ALREADY_ADOPTED')
        if old is None: o.append(con, event_id, 'qualification_policy517', data)
    return data


def amend_protocol(controller, protocol, reason, evidence, event_id):
    """Verified protocol correction; cannot change authority, scope or budgets."""
    from . import output_review485 as o
    need(text(reason) and evidence,'PROTOCOL_CORRECTION_EVIDENCE')
    rc.binding(controller.root,protocol)
    for binding in evidence:rc.binding(controller.root,binding)
    with controller.transaction() as con:
        active=policy(controller.root,con);need(active,'POLICY_REQUIRED')
        data=dict(before=pk.digest(active),protocol=protocol,reason=reason,evidence=evidence)
        o.append(con,event_id,'qualification_protocol517_amendment',data)
    return data


def context(root, selected=None):
    active=policy(root)
    if not active or not active.get('principles'):return None
    binding=active['principles'];rc.binding(root,binding)
    if active.get('protocol'):rc.binding(root,active['protocol'])
    data=pk.read_json(root,binding['path'])
    for p in data['principles']:
        rc.binding(root,p['source'])
        excerpt=p['source_excerpt'];lines=rc.path(root,p['source']['path']).read_text().splitlines()
        need(excerpt['text']=='\n'.join(lines[excerpt['start_line']-1:excerpt['end_line']]),'PRINCIPLE_EXCERPT')
    ids={p['id'] for p in data['principles']}
    need(selected is None or set(selected)<=ids,'CONTEXT_UNKNOWN_PRINCIPLE')
    chosen=[p for p in data['principles'] if selected is None or p['id'] in selected]
    return dict(binding=binding,principles=chosen,
                protocol=active.get('protocol'),
                protocol_text=rc.path(root,active['protocol']['path']).read_text() if active.get('protocol') else None,
                excluded_ids=sorted(ids-{p['id'] for p in chosen}),
                limits='Apply or reject causal principles with action-specific reasoning; not universal poses or automatic expert truth.')


def validate_catalog(data):
    need(data.get('version') == 1, 'CATALOG_VERSION')
    cases = unique(data.get('scenarios', []))
    need(len(cases) >= 50, 'SCENARIO_COVERAGE')
    counts = Counter(c['modality'] for c in cases.values())
    need(counts['motion'] >= 25 and counts['appearance'] >= 25 and set(counts) <= {'motion', 'appearance'},
         'MODALITY_COVERAGE')
    families = {}; mechanisms = set()
    for case in cases.values():
        need(case.get('split') in {'development', 'reserved'}, 'SPLIT')
        need(text(case.get('family')) and text(case.get('mechanism')), 'FAMILY_MECHANISM')
        family = case['family']; mechanisms.add(case['mechanism'])
        need(family not in families or families[family] == case['split'], 'FAMILY_SPLIT_LEAK')
        families[family] = case['split']
        need(text(case.get('brief')) and text(case.get('context')) and text(case.get('audience_outcome')),
             'ORDINARY_BRIEF')
        need(case.get('label_authority') in {'construction', 'curator_hypothesis', 'director', 'reference_corrob'},
             'LABEL_AUTHORITY')
        need(text(case.get('oracle_basis')) and text(case.get('limits')), 'LABEL_LIMITS')
        need(case.get('expected_mechanisms') and case.get('critical_questions')
             and case.get('reference_questions') and case.get('influence_regions'), 'CASE_REQUIREMENTS')
        variants = unique(case.get('variants', []))
        need(set(v['expected'] for v in variants.values()) >= {'FAIL', 'PASS', 'NOT_RUN'},
             'BALANCED_VARIANTS')
        for variant in variants.values():
            need(variant['expected'] in {'FAIL', 'PASS', 'NOT_RUN'}
                 and text(variant.get('construction')) and text(variant.get('why')),
                 'VARIANT_BASIS')
        need(case.get('test_layers') == ['anticipation', 'perception', 'enforcement'], 'TEST_LAYERS')
        need(case.get('actual_media_status') in {'NOT_BUILT', 'AVAILABLE_UNQUALIFIED', 'SOURCE_BOUND'},
             'MEDIA_STATUS')
    need(any(c['split'] == 'reserved' for c in cases.values()) and
         any(c['split'] == 'development' for c in cases.values()), 'DEVELOPMENT_AND_RESERVED')
    need(len({(c['modality'],c['brief'],c['context']) for c in cases.values()})==len(cases),
         'DUPLICATED_ORDINARY_CASES')
    return dict(scenarios=len(cases), modalities=dict(counts), families=len(families),
                mechanisms=len(mechanisms), variants=sum(len(c['variants']) for c in cases.values()),
                reserved=sum(c['split'] == 'reserved' for c in cases.values()),
                perceptual_qualification=False)


def planner_input(cases, principles=None):
    """No oracle, hidden defect, expected mechanism or verdict enters planning."""
    from . import planning_pipeline,expert_planning
    result=dict(purpose='novel_brief_criteria_derivation',
        actual_derivation_stage_goal=planning_pipeline.GOALS['DERIVING'],
        expertise_lenses=list(expert_planning.LENSES),
        diagnostic_boundary='Exercise criteria derivation only, not a full native plan or artistic admission.',
        instruction='Use the ordinary brief and context to derive action-specific audience-critical requirements. '
        'Apply relevant craft perspectives. Identify reference questions, positive observable targets, '
        'failure probes, wider coupled regions and evidence needed. Do not claim reference adequacy '
        'or motion perception without evidence. Avoid universal joint angles or fixed pose rules. '
        'Return cases with id, requirements (criterion, mechanism, observable_target, failure_probe, '
        'reference_question, influence_regions, learning_principles (source IDs or craft_inference), limits), '
        'and gaps. Be concise and action-specific without dropping critical mechanisms. Do not request routine algorithm approval.',
        cases=[{k: c[k] for k in ('id', 'brief', 'context', 'audience_outcome')} for c in cases])
    if principles is not None:result['applicable_learning_sources']=principles
    return result


def transfer_contract(root, brief, *, required=False):
    """Traceability and relevance declarations, not quality inferred from keywords."""
    data = brief.get('learning_transfer517')
    if data is None:
        need(not required, 'TRANSFER_CONTRACT_REQUIRED')
        return
    need(data.get('version') == 1, 'TRANSFER_VERSION')
    principles = unique(data.get('principles', []))
    requirements = unique(brief['requirements'])
    derivations = unique(data.get('derivations', []))
    need(set(derivations) == set(requirements), 'DERIVATION_COVERAGE')
    for p in principles.values():
        for key in ('principle', 'applies_when', 'counterexample', 'limits'):
            need(text(p.get(key)), 'PRINCIPLE_' + key.upper())
        rc.binding(root, p['source'])
    need_ids = {n['id'] for n in brief.get('reference_readiness', {}).get('scope', {}).get('needs', [])}
    for key, d in derivations.items():
        need(d.get('origin') in {'learning', 'craft_inference', 'director'}, 'DERIVATION_ORIGIN')
        need(set(d.get('principles', [])) <= set(principles), 'UNKNOWN_PRINCIPLE')
        if d['origin'] == 'learning':
            need(d.get('principles'), 'MISSING_LEARNING_SOURCE')
        for field in ('applicability', 'mechanism', 'observable_target', 'failure_probe', 'limits'):
            need(text(d.get(field)), 'DERIVATION_' + field.upper())
        need(d.get('influence_regions') and all(text(r) for r in d['influence_regions']), 'INFLUENCE_REGIONS')
        need(d.get('reference_needs') and set(d['reference_needs']) <= need_ids, 'REFERENCE_QUESTION_LINK')
    need(data.get('semantic_status') == 'REQUIRES_ACTUAL_CHALLENGE', 'SCHEMA_NOT_SEMANTIC_PROOF')


def validate_capability(root, data):
    need(data.get('version') == 1 and text(data.get('task')), 'CAPABILITY_SCOPE')
    for b in data.get('sources', []):
        rc.binding(root, b)
    claims = unique(data.get('claims', []))
    need(data.get('authority') and data.get('accepted') and data.get('open_findings'), 'CAPABILITY_CONTEXT')
    for claim in claims.values():
        need(claim.get('route') in {'technical', 'image_review', 'director_av'}, 'ASSESSMENT_ROUTE')
        need(claim.get('status') in {'QUALIFIED', 'ACCEPTED_EXACT', 'DIAGNOSTIC_ONLY', 'NOT_RUN', 'PENDING_DIRECTOR'},
             'ASSESSMENT_STATUS')
        need(text(claim.get('scope')) and text(claim.get('limits')), 'CLAIM_LIMITS')
        if claim['route'] == 'director_av':
            need(claim['status'] == 'PENDING_DIRECTOR', 'AV_NOT_SELF_PASSED')
        if claim['status'] in {'QUALIFIED', 'ACCEPTED_EXACT'}:
            rc.binding(root, claim['receipt'])
    need(data.get('new_native_art_authority') is False and data.get('item9_excluded') is True,
         'NO_ART_AUTHORITY')
    return dict(blocked_claims=[c['id'] for c in claims.values()
                  if c['status'] in {'DIAGNOSTIC_ONLY', 'NOT_RUN'}], director_pending=[c['id'] for c in claims.values()
                  if c['status'] == 'PENDING_DIRECTOR'], production_ready=False)


def broader_review(result, required_views):
    """Mandatory extra findings cannot be silently averaged into local PASS."""
    outcome = result.get('outcome_review517')
    need(isinstance(outcome, dict), 'BROADER_OUTCOME_REQUIRED')
    need(outcome.get('status') in {'PASS', 'FAIL', 'NOT_RUN'} and text(outcome.get('observation')),
         'BROADER_OUTCOME_OBSERVATION')
    need(set(outcome.get('views', [])) >= set(required_views), 'BROADER_VIEW_COVERAGE')
    findings = outcome.get('unlisted_findings')
    need(isinstance(findings, list), 'UNLISTED_FINDINGS_REQUIRED')
    for f in findings:
        need(text(f.get('region')) and text(f.get('observation')) and f.get('views')
             and set(f['views']) <= set(outcome['views'])
             and f.get('severity') in {'blocking', 'optional', 'uncertain'}, 'UNLISTED_FINDING')
    if any(f['severity'] in {'blocking', 'uncertain'} for f in findings):
        need(outcome['status'] != 'PASS', 'UNLISTED_BLOCKER_CANNOT_PASS')
    return outcome['status']


def compare_events(reference, candidate, phase_limits):
    """Elapsed source-time intervals; no global time warp or fluidity assertion."""
    need(isinstance(phase_limits,list) and phase_limits,'PHASES_REQUIRED')
    for data in (reference, candidate):
        need(data.get('space') == 'elapsed_seconds' and data.get('playback_rate') == 1,
             'ACTUAL_PLAYBACK_CLOCK')
        need(data.get('events') and data.get('source') and text(data.get('event_method')),
             'EVENT_PROVENANCE')
        values = []
        for key, interval in data['events'].items():
            need(isinstance(interval, list) and len(interval) == 2 and
                 all(type(v) in {int, float} and math.isfinite(v) and v >= 0 for v in interval)
                 and interval[0] <= interval[1], 'EVENT_INTERVAL')
            values.append((key, interval))
    rows = []
    for phase in phase_limits:
        start, end = phase['start'], phase['end']
        need(start in reference['events'] and end in reference['events']
             and start in candidate['events'] and end in candidate['events'], 'MISSING_PHASE_EVENT')
        def duration(data):
            a, b = data['events'][start], data['events'][end]
            need(b[1] >= a[0], 'PHASE_EVENT_ORDER')
            return [max(0, b[0] - a[1]), b[1] - a[0]]
        ref, got = duration(reference), duration(candidate)
        need(phase.get('calibration') and type(phase.get('minimum_ratio')) in {int, float}
             and type(phase.get('maximum_ratio')) in {int, float}
             and 0 < phase['minimum_ratio'] <= phase['maximum_ratio'] and ref[0] > 0,
             'PHASE_CALIBRATION')
        allowed = [ref[0] * phase['minimum_ratio'], ref[1] * phase['maximum_ratio']]
        status = ('FAIL' if got[1] < allowed[0] or got[0] > allowed[1]
                  else 'PASS' if allowed[0] <= got[0] <= got[1] <= allowed[1] else 'NOT_RUN')
        rows.append(dict(id=phase['id'], reference=ref, candidate=got, allowed=allowed, status=status))
    return dict(phases=rows, status='FAIL' if any(r['status'] == 'FAIL' for r in rows)
                else 'NOT_RUN' if any(r['status'] == 'NOT_RUN' for r in rows) else 'PASS',
                timing_qualification=False,fluidity_qualified=False)


def diagnose_control(expected, observed):
    """A failed unrelated hash is not successful perception of a twisted limb."""
    need(observed.get('status') in {'PASS', 'FAIL', 'NOT_RUN'}, 'CONTROL_STATUS')
    verdict_match = observed['status'] == expected['status']
    mechanism_match = expected['signal'] == observed.get('signal')
    return dict(verdict_match=verdict_match, mechanism_match=mechanism_match,
                detected=verdict_match and mechanism_match, qualified=False)


def validate_intervention(root, data):
    need(data.get('category') in {'reference', 'representation', 'implementation', 'evidence', 'judgment', 'regression'},
         'INTERVENTION_CATEGORY')
    for field in ('hypothesis', 'prediction', 'counterfactual', 'signal'):
        need(text(data.get(field)), 'INTERVENTION_' + field.upper())
    for key in ('before', 'after'):
        rc.binding(root, data[key]['evidence'])
        source = pk.read_json(root, data[key]['evidence']['path'])
        value = source
        for part in data[key]['selector']:
            need(isinstance(value, dict) and part in value, 'INTERVENTION_SELECTOR')
            value = value[part]
        need(value == data[key]['observed'], 'INTERVENTION_VALUE_REWRITTEN')
    need(data['before']['selector']==data['after']['selector']
         and data['before']['selector'][-1]==data['signal'],'INTERVENTION_SIGNAL_SELECTOR')
    return dict(signal_changed=data['before']['observed'] != data['after']['observed'], cause_proven=False)
