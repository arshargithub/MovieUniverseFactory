"""Outcome readiness in the existing controller; declarations are not perception.

No native execution, provider calls or new database. Inventories must be produced
by an admitted evidence operation; this module validates their bound contents,
not whether an undeclared physical dependency exists or an observation is true.
"""
from contextlib import closing
from pathlib import Path
import sqlite3
import json

from . import production_knowledge as pk, review_control as rc


def need(ok, reason):
    if not ok:
        raise ValueError('QUALITY511_' + reason)


def policy(root, con=None):
    from . import output_review485 as o
    if root is None:
        return None  # Legacy pure-contract fixtures; native Bridge always supplies its canonical root.
    if con is None:
        db = Path(root) / '.runtime/factory-entry.sqlite3'
        if not db.is_file():
            return None
        with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)) as c:
            return policy(root, c)
    rows = event_rows(con, 'quality_policy511')
    if not rows:
        return None
    need(len(rows) == 1, 'POLICY_CONFLICT')
    rc.binding(root, rows[0]['data']['authority'])
    return rows[0]['data']


def event_rows(con, kind):
    """Read only the small relevant event family, not every old review payload."""
    exists = con.execute("SELECT 1 FROM sqlite_master WHERE name='output_review485_events'").fetchone()
    if not exists:
        return []
    rows = []
    for seq, ident, payload, digest in con.execute(
            'SELECT seq,event_id,payload,digest FROM output_review485_events WHERE kind=? ORDER BY seq', (kind,)):
        data = json.loads(payload)
        need(pk.digest(dict(kind=kind, data=data)) == digest, 'EVENT_CORRUPT')
        rows.append(dict(seq=seq, id=ident, data=data))
    return rows


def adopt(controller, authority, event_id):
    from . import output_review485 as o
    rc.binding(controller.root, authority)
    with controller.transaction() as con:
        need(o.policy(controller.root, con), 'REQUIRES485')
        data = dict(version=1, authority=authority,
                    scope='New admission, promotion and handoff; histories/Director acceptance preserved')
        prior = policy(controller.root, con)
        need(prior is None or prior == data, 'POLICY_ALREADY_ADOPTED')
        if prior is None:
            o.append(con, event_id, 'quality_policy511', data)
    return data


def read(root, binding):
    need(isinstance(binding, dict), 'BOUND_INVENTORY_REQUIRED')
    rc.binding(root, binding)
    path = rc.path(root, binding['path'])
    need(path.suffix == '.json' and path.stat().st_size <= 2_000_000, 'INVENTORY_BOUND')
    return pk.read_json(root, binding['path'])


def video_reference(root, binding):
    """Verify a real local video stream, not a still renamed with .mov suffix.

    Stream metadata does not establish useful action/coverage or natural motion.
    Uses the project's existing ffprobe tool; never installs or downloads one.
    """
    import shutil
    import subprocess
    from fractions import Fraction
    rc.binding(root, binding)
    executable = shutil.which('ffprobe')
    need(executable, 'VIDEO_PROBE_UNAVAILABLE')
    try:
        result = subprocess.run([executable, '-v', 'error', '-select_streams', 'v:0',
            '-show_entries', 'stream=width,height,nb_frames,avg_frame_rate:format=duration',
            '-of', 'json', str(rc.path(root, binding['path']))], capture_output=True,
            text=True, check=True, timeout=15)
        data = json.loads(result.stdout)
        stream = data['streams'][0]
        valid = (int(stream['width']) > 0 and int(stream['height']) > 0
                 and float(data['format']['duration']) > 0
                 and Fraction(stream['avg_frame_rate']) > 0
                 and (stream.get('nb_frames', 'N/A') == 'N/A' or int(stream['nb_frames']) > 1))
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, IndexError, ZeroDivisionError):
        need(False, 'INVALID_VIDEO_REFERENCE')
    need(valid, 'INVALID_VIDEO_REFERENCE')
    rc.binding(root, binding)
    return data


def motion_timing_contract(brief, q, needs):
    """Motion coverage needs per-aspect calibrated clocks, not one speed multiplier."""
    critical = {k: n for k, n in needs.items() if n['critical'] and n['purpose'] == 'motion_mechanics'}
    mapping = q.get('motion_timing', {})
    need(set(mapping) == set(critical), 'MOTION_TIMING_COVERAGE')
    criteria = rc.unique(brief['production_contract397']['criteria'])
    used = set()
    for ident, n in critical.items():
        need(set(mapping[ident]) == set(n['coverage']), 'MOTION_PHASE_COVERAGE')
        for row in mapping[ident].values():
            criterion = criteria.get(row.get('criterion'), {})
            key = (row.get('criterion'), row.get('cell'))
            need(key not in used and criterion.get('kind') == 'measurement'
                 and criterion.get('critical') is True and criterion.get('human_av') is False
                 and row.get('cell') in criterion.get('cells', [])
                 and criterion.get('coordinate_space') == 'elapsed_seconds', 'MOTION_CLOCK_CRITERION')
            used.add(key)


def contract(root, brief, *, required=None):
    if required is None:
        required = bool(policy(root))
    q = brief.get('quality511')
    need(q is not None or not required, 'CONTRACT_REQUIRED')
    if q is None:
        return None
    need(q.get('version') == 1, 'CONTRACT_VERSION')
    need(q.get('source'), 'SOURCE_REQUIRED')
    rc.binding(root, q['source'])
    criteria = rc.unique(brief['production_contract397']['criteria'])
    need(criteria, 'CRITERIA_REQUIRED')
    regions = rc.unique(q.get('regions', []))
    need(regions, 'REGIONS_REQUIRED')
    owners = {}
    for region in regions.values():
        need(region.get('mode') in {'mutable', 'frozen'} and region.get('entities'), 'REGION_MODE_ENTITIES')
        need(isinstance(region['entities'], list) and len(set(region['entities'])) == len(region['entities'])
             and all(isinstance(e, str) and e.strip() for e in region['entities']), 'REGION_ENTITIES')
        for entity in region['entities']:
            need(entity not in owners, 'ENTITY_OWNERSHIP_AMBIGUOUS')
            owners[entity] = region['id']
        selectors = region.get('selectors', {})
        need(set(selectors) == set(region['entities']) and all(isinstance(v, list) and v
             and v[0] == entity and all(type(k) in {str, int} for k in v)
             for entity, v in selectors.items()), 'REGION_READBACK_SELECTORS')
        need(region.get('criteria') and len(set(region['criteria'])) == len(region['criteria'])
             and set(region['criteria']) <= set(criteria), 'REGION_CRITERIA')
    need(isinstance(q.get('dependencies'), list), 'DEPENDENCIES_REQUIRED')
    for edge in q['dependencies']:
        need(isinstance(edge, list) and len(edge) == 2 and edge[0] != edge[1]
             and set(edge) <= set(regions), 'DEPENDENCY_SCOPE')
    need(isinstance(q.get('evidence_conditions'), dict) and q['evidence_conditions'], 'EVIDENCE_CONDITIONS')
    for ident, conditions in q['evidence_conditions'].items():
        need(ident in criteria and isinstance(conditions, dict), 'CONDITION_CRITERION')
        need(set(conditions) == set(criteria[ident]['cells']), 'CONDITION_CELL_COVERAGE')
        for profiles in conditions.values():
            need(isinstance(profiles, list) and profiles
                 and len({pk.digest(x) for x in profiles}) == len(profiles), 'EVIDENCE_PROFILES')
            for row in profiles:
                need(isinstance(row, dict) and row.get('subject') and row.get('engine')
                     and type(row.get('frame')) is int and row.get('view')
                     and type(row.get('width')) is int and row['width'] > 0
                     and type(row.get('height')) is int and row['height'] > 0,
                     'ACTUAL_EVIDENCE_PROFILE')
    # All agent-assessed critical claims and all region checks need conditions.
    needed = {k for k, c in criteria.items() if c['critical'] and not c['human_av'] and c['kind'] == 'judgment'}
    needed |= {k for r in regions.values() for k in r['criteria']
               if not criteria[k]['human_av'] and criteria[k]['kind'] == 'judgment'}
    need(needed <= set(q['evidence_conditions']), 'CRITICAL_CONDITION_COVERAGE')
    from . import reference_readiness as rr
    rr.brief(root, brief, required=True)
    needs = rc.unique(brief['reference_readiness']['scope']['needs'])
    probed = set()
    for ident, c in criteria.items():
        need(ident in brief['reference_mapping'], 'REFERENCE_CLAIM_COVERAGE')
        for key in brief['reference_mapping'][ident]:
            n = needs[key]
            if c['critical'] and n['purpose'] == 'motion_mechanics':
                selected = brief['reference_readiness']['decisions'][key]['references']
                videos = [b for ref in selected for b in ref['evidence']
                          if Path(b['path']).suffix.lower() in {'.mov', '.mp4', '.mkv', '.webm'}]
                need(videos, 'MOTION_VIDEO_REQUIRED')
                for binding in {pk.digest(b): b for b in videos}.values():
                    key = pk.digest(binding)
                    if key not in probed:
                        video_reference(root, binding)
                        probed.add(key)
    motion_timing_contract(brief, q, needs)
    return q


def inventory(root, brief, candidate, report):
    """Derive affected review regions from bound entity changes and dependency edges."""
    q = contract(root, brief, required=True)
    need(isinstance(report, dict) and report.get('contract_digest') == pk.digest(q), 'REPORT_CONTRACT')
    changes = read(root, report.get('changes'))
    need(changes.get('candidate_digest') == pk.digest(candidate)
         and changes.get('source') == q['source'], 'CHANGE_CANDIDATE_SOURCE')
    need(changes.get('native') in candidate['artifacts'].values(), 'CHANGE_NATIVE_OWNER')
    rc.binding(root, changes['native'])
    regions = rc.unique(q['regions'])
    owner = {entity: r['id'] for r in regions.values() for entity in r['entities']}
    entities = rc.unique(changes.get('entities', []))
    need(set(entities) == set(owner), 'CHANGE_INVENTORY_COVERAGE')
    need(all(type(e.get('changed')) is bool and e.get('witness') for e in entities.values()), 'CHANGE_WITNESS')
    # Derive changes from bound before/after readbacks, not a free-form boolean.
    cache = {}
    def cached(binding):
        key = pk.digest(binding)
        if key not in cache:
            cache[key] = read(root, binding)
        return cache[key]
    for entity, e in entities.items():
        witness = cached(e['witness'])
        need(witness.get('source') == q['source'] and witness.get('native') == changes['native'], 'CHANGE_WITNESS_OWNER')
        before, after = cached(witness.get('before')), cached(witness.get('after'))
        need(isinstance(before, dict) and isinstance(after, dict)
             and set(before) == set(after) == set(owner), 'UNMAPPED_READBACK_ENTITY')
        selector = regions[owner[entity]]['selectors'][entity]
        try:
            for key in selector:
                before, after = before[key], after[key]
        except (KeyError, IndexError, TypeError):
            need(False, 'CHANGE_READBACK_SELECTOR')
        need(e['changed'] is (pk.digest(before) != pk.digest(after)), 'CHANGE_BOOLEAN_CONTRADICTS_READBACK')
    changed = {owner[k] for k, e in entities.items() if e['changed']}
    need(not any(regions[k]['mode'] == 'frozen' for k in changed), 'FROZEN_REGION_CHANGED')
    affected = set(changed)
    while True:
        before = set(affected)
        for a, b in q['dependencies']:
            if a in affected:
                affected.add(b)
        if affected == before:
            break
    # Frozen regions are always preserved; changes require coupled quality checks.
    affected |= {k for k, r in regions.items() if r['mode'] == 'frozen'}
    evidence = read(root, report.get('evidence_inventory'))
    need(evidence.get('candidate_digest') == pk.digest(candidate), 'EVIDENCE_CANDIDATE')
    samples = rc.unique(evidence.get('samples', []))
    return q, regions, affected, samples


def verify_sample(root, sample, expected):
    """Check existing worker output, job ownership and decoded dimensions.

    Subject labels still need qualified visual/ownership evidence; this does not
    infer that a hand is actually visible from a filename or bounding rectangle.
    """
    manifest = read(root, sample.get('frame_manifest'))
    rows = manifest.get('frames', []) if isinstance(manifest, dict) else manifest
    need(isinstance(rows, list), 'WORKER_FRAME_MANIFEST')
    matching = [r for r in rows if r.get('frame') == expected['frame'] and r.get('view') == expected['view']]
    need(len(matching) == 1, 'WORKER_FRAME_SCOPE')
    row = matching[0]
    need(row.get('sha256') == sample['image']['sha256'] and row.get('engine') == expected['engine'],
         'WORKER_IMAGE_OR_ENGINE')
    need(isinstance(row.get('camera_matrix'), list) and len(row['camera_matrix']) == 4
         and type(row.get('samples')) is int and row['samples'] > 0, 'WORKER_CAMERA_SAMPLES')
    for key in ('camera_matrix', 'samples'):
        if key in expected:
            need(row[key] == expected[key], 'WORKER_CAMERA_SAMPLES')
    job = read(root, sample.get('job'))
    parent = Path(job.get('parent_native', ''))
    if not parent.is_absolute():
        parent = Path(root) / parent
    need(parent.resolve() == rc.path(root, sample['native']['path']).resolve(), 'WORKER_NATIVE_OWNER')
    recipe = job.get('recipe', {})
    need(recipe.get('view') == expected['view'] and expected['frame'] in recipe.get('frames', [recipe.get('frame')])
         and recipe.get('width') == expected['width'] and recipe.get('height') == expected['height']
         and recipe.get('samples') == row['samples'], 'WORKER_JOB_CONDITIONS')
    from PIL import Image
    with Image.open(rc.path(root, sample['image']['path'])) as image:
        need(image.size == (expected['width'], expected['height']), 'DECODED_IMAGE_SIZE')


@pk.hash_checked
def validate_result(root, brief, candidate, result, *, required=True, packet=None):
    """No new overall-PASS input. Critical and blast-zone checks are conjunctive."""
    if not required and 'quality511' not in brief:
        return None
    q, regions, affected, samples = inventory(root, brief, candidate, result.get('quality511'))
    criteria = rc.unique(brief['production_contract397']['criteria'])
    checks = rc.unique(result.get('contract_checks397', []))
    needed = {k for k, c in criteria.items() if c['critical']}
    needed |= {c for ident in affected for c in regions[ident]['criteria']}
    need(needed <= set(checks), 'INFLUENCE_REVIEW_REQUIRED')
    selected = set()
    for ident in needed:
        c, check = criteria[ident], checks[ident]
        if c['human_av']:
            need(check.get('status') == 'NOT_RUN', 'HUMAN_AV_PENDING_ONLY')
            continue
        need(check.get('status') == 'PASS', 'CRITICAL_OR_INFLUENCE_FAILURE')
        if c['kind'] != 'judgment':
            from . import production_contracts as pc
            subset_result = dict(result, contract_checks397=[check])
            bad, missing, _ = pc.review(root, brief, candidate, subset_result, subset={ident})
            need(not bad and not missing, 'TECHNICAL_VETO')
            continue
        selected.add(ident)
        need(check.get('cells'), 'CELL_COVERAGE')
        cells = rc.unique(check.get('cells', []))
        need(set(cells) == set(c['cells']), 'CELL_COVERAGE')
        for cell_id, cell in cells.items():
            need(cell.get('status') == 'PASS', 'CELL_FAILURE')
            expected = q['evidence_conditions'][ident][cell_id]
            ids = cell.get('evidence', [])
            need(ids and set(ids) <= set(samples), 'CELL_SAMPLE_COVERAGE')
            for sample_id in ids:
                sample = samples[sample_id]
                need(sample.get('conditions') in expected, 'WRONG_FRAME_VIEW_SUBJECT_OR_RENDERER')
                need(sample.get('native') in candidate['artifacts'].values(), 'SAMPLE_NATIVE_OWNER')
                item = result.get('evidence', {}).get(sample_id)
                need(item and item.get('binding') == sample.get('image')
                     and item.get('candidate_digest') == pk.digest(candidate), 'SAMPLE_EVIDENCE_OWNER')
                rc.binding(root, sample['image'])
                verify_sample(root, sample, sample['conditions'])
                if packet is not None and c['kind'] == 'judgment':
                    need(any(v['image'] == sample['image']
                             and ident + ':' + cell_id in v['cells']
                             and v.get('conditions511') == sample['conditions']
                             for v in packet['views']), 'UNREVIEWED_SAMPLE')
            need({pk.digest(samples[k]['conditions']) for k in ids}
                 == {pk.digest(v) for v in expected}, 'MISSING_REQUIRED_PHASE_OR_VIEW')
    need(result.get('open_visible_defects') == [], 'OPEN_VISIBLE_DEFECTS')
    # Closure inventory must exactly retain blockers from the admitted brief.
    blockers = brief.get('output_review485', {}).get('blocking_defects', [])
    raw_closures = result['quality511'].get('closures', [])
    need(isinstance(raw_closures, list), 'DEFECT_CLOSURE_COVERAGE')
    closures = rc.unique(raw_closures) if raw_closures else {}
    need(set(closures) == {d['id'] for d in blockers}, 'DEFECT_CLOSURE_COVERAGE')
    for d in blockers:
        closure = closures[d['id']]
        need(closure.get('criterion') == d['criterion'] and closure.get('cell') == d['cell']
             and closure.get('resolution') == 'fixed' and closure.get('observation')
             and closure.get('evidence') and set(closure['evidence']) <= set(samples), 'DEFECT_NOT_CLOSED')
    outcome = result['quality511'].get('outcome', {})
    need(outcome.get('status') == 'PASS' and outcome.get('observation')
         and outcome.get('counterexample') and outcome.get('evidence')
         and set(outcome['evidence']) <= set(samples), 'ORIGINAL_OUTCOME_REQUIRED')
    return dict(criteria=sorted(selected), affected_regions=sorted(affected),
                contract_digest=pk.digest(q), candidate_digest=pk.digest(candidate),
                limits='Bound declarations and evidence conditions, not anatomical/temporal truth.')


def guard(root, con, state, candidate, result):
    if not policy(root, con):
        return None
    return validate_result(root, state['brief'], candidate, result)


def check_profile(con, profile):
    need(not any(e['data']['profile'] == profile['id'] and e['seq'] > profile['seq']
                 for e in event_rows(con, 'quality_escape511')), 'PROFILE_SUSPENDED_BY_ESCAPE')


def revalidate_sealed(root, receipt):
    need(receipt.get('quality511') and receipt.get('quality511_engine') == pk.file_hash(Path(__file__)),
         'SEALED_REVIEW_REQUIRED_OR_ENGINE_CHANGED')
    result = read(root, receipt.get('quality511_review'))
    need(pk.digest(result.get('candidate')) == receipt['candidate_digest'], 'SEALED_CANDIDATE')
    report = result['quality511']
    need(report['contract_digest'] == receipt['quality511'], 'SEALED_CONTRACT')
    changes = read(root, report['changes'])
    samples = read(root, report['evidence_inventory'])
    for b in [changes['source'], changes['native'], *[e['witness'] for e in changes['entities']],
              *[s['image'] for s in samples['samples']], *[s['native'] for s in samples['samples']],
              *[s['frame_manifest'] for s in samples['samples']], *[s['job'] for s in samples['samples']]]:
        rc.binding(root, b)
    for entity in changes['entities']:
        witness = read(root, entity['witness'])
        rc.binding(root, witness['before']);rc.binding(root, witness['after'])


def renewal(con, report):
    escapes = {e['id'] for e in event_rows(con, 'quality_escape511') if e['data']['domain'] == report['domain']
               and e['data']['model'] == report['model']}
    if escapes:
        need(set(report.get('addressed_quality_escapes511', [])) == escapes, 'ESCAPE_REASSESSMENT_REQUIRED')


def record_escape(controller, pointer, criteria, evidence, human_source, excerpt, event_id):
    """Human-evidenced severe escape suspends the exact reviewer profile.

    Kept in485's log; only matching managed proofs reopen. Historical Director
    acceptance and old artifacts are not edited. Attribution remains trusted.
    """
    from . import output_review485 as o
    rc.binding(controller.root, human_source)
    need(excerpt and excerpt in rc.path(controller.root, human_source['path']).read_text(), 'ESCAPE_HUMAN_SOURCE')
    need(evidence, 'ESCAPE_EVIDENCE')
    for b in evidence.values():
        rc.binding(controller.root, b)
    with controller.transaction() as con:
        need(policy(controller.root, con), 'NOT_ADOPTED')
        receipts = [e for e in o.events(con) if e['kind'] == 'receipt' and e['id'] == pointer.get('id')]
        need(len(receipts) == 1 and pk.digest(receipts[0]['data']['receipt']) == pointer.get('digest'), 'ESCAPE_RECEIPT')
        receipt = receipts[0]['data']['receipt']
        need(criteria and set(criteria) <= set(receipt['criteria']), 'ESCAPE_CRITERIA')
        request = o._one(con, 'request', receipt['request'])['data']['packet']
        observation = o._one(con, 'observations', receipt['request'])['data']
        data = dict(task=receipt['task'], criteria=sorted(criteria), profile=receipt['profile'],
                    domain=request['domain'], model=observation['runtime']['model'], evidence=evidence,
                    human_source=human_source, excerpt=excerpt, severity='blocking', receipt=pointer)
        o.append(con, event_id, 'quality_escape511', data)
        state = dict(task=receipt['task'])
        o.expose(controller.root, con, state, list(request['candidate']['artifacts'].values()), criteria,
                 evidence, event_id + ':exposure')
    return data


def current_authority(root, task):
    """Compact live overlay; never treat a historical retrieval action as a grant."""
    adopted = policy(root)
    if not adopted:
        return None
    status_path = 'docs/planning/RELEASE_01_STATUS.json'
    status = pk.read_json(root, status_path)
    result = dict(policy=adopted['authority'], engine_sha256=pk.file_hash(Path(__file__)),
                  status=dict(path=status_path, sha256=pk.file_hash(Path(root) / status_path)),
                  exchange=status['substantive_exchange_count'],
                  next=status.get('current_next_action'),
                  execution_authority=task.get('execution_authority'),
                  canonical_task=task.get('canonical_task'),
                  scope='Current records supersede historical capsules; no source grants authority by implication.')
    if task.get('canonical_task'):
        from . import production_governance as gov
        db = Path(root) / '.runtime/factory-entry.sqlite3'
        with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)) as con:
            snapshot = gov.snapshot(con)
            need(task['canonical_task'] in snapshot['tasks'], 'CURRENT_TASK_UNKNOWN')
            progress = gov.task_progress(snapshot, task['canonical_task'])
            result['limits'] = {k: progress[k] for k in ('decision', 'spent', 'remaining', 'blocked_features', 'retirement')}
    return result


def retrospective(root, state, key, gate, data):
    if 'quality511' not in state.get('brief', {}):
        return
    witness = data.get('quality511', {})
    need(witness.get('gate') == key and witness.get('gate_digest') == pk.digest(gate), 'RETRO_GATE_WITNESS')
    need(witness.get('category') in {'reference', 'construction', 'implementation', 'evidence', 'judgment', 'regression'}, 'RETRO_FAILURE_CLASS')
    need(witness.get('signal') and witness.get('expected') and witness.get('counterfactual'), 'RETRO_DISCRIMINATING_PREDICTION')
    need(witness.get('witness') in data.get('evidence', {}).values(), 'RETRO_BOUND_WITNESS')
    rc.binding(root, witness['witness'])


def retrospective_effect(root, state, response, evaluation):
    if 'quality511' not in state.get('brief', {}):
        return
    expected = response.get('quality511', {})
    actual = evaluation.get('quality511', {})
    need(expected.get('signal') and actual.get('signal') == expected['signal'], 'RETRO_EFFECT_SIGNAL')
    need(actual.get('actual') and actual.get('witness') in evaluation.get('evidence', {}).values(),
         'RETRO_EFFECT_OBSERVATION')
    rc.binding(root, actual['witness'])
    if 'learning_transfer517' in state.get('brief', {}):
        from .qualification517 import validate_intervention
        need(isinstance(evaluation.get('intervention517'),dict),'INTERVENTION517_REQUIRED')
        intervention=evaluation['intervention517']
        need(intervention.get('signal')==expected['signal']
             and intervention.get('after',{}).get('evidence')==actual['witness'],
             'INTERVENTION517_SIGNAL_WITNESS')
        effect=validate_intervention(root,intervention)
        if evaluation.get('result')=='effective':
            need(effect['signal_changed'],'INTERVENTION517_NO_OBSERVED_CHANGE')
