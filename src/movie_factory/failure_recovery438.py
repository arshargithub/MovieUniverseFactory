"""Source-bound failure evidence and bounded continuation; never an art oracle.

This module is stdlib-only so the same receipt writer runs in trusted Blender
handlers. Native execution and existing cycle accounting remain with the bridge.
"""
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import tempfile


class RecoveryError(ValueError):
    pass


def need(ok, message):
    if not ok:
        raise RecoveryError('RECOVERY438_' + message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                    allow_nan=False).encode()).hexdigest()


def binding(root, item):
    root = Path(root).resolve()
    path = (root / item['path']).resolve()
    need(path.is_relative_to(root) and path.is_file(), 'EVIDENCE_PATH')
    need(hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], 'STALE_EVIDENCE')
    return json.loads(path.read_text())


def atomic_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.' + path.name, dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as out:
            json.dump(value, out, sort_keys=True, indent=2, allow_nan=False)
            out.write('\n')
            out.flush()
            os.fsync(out.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def native_context(out, handler):
    out, handler = Path(out), Path(handler)
    job = out / 'job.json'
    data = json.loads(job.read_text())
    source=Path(data['parent_native']);source_hash=hashlib.sha256()
    with source.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):source_hash.update(chunk)
    return dict(run=out.name, job_sha256=hashlib.sha256(job.read_bytes()).hexdigest(),job_digest=digest(data),
                handler_sha256=hashlib.sha256(handler.read_bytes()).hexdigest(),
                recipe_digest=digest(data['recipe']), source=dict(path=str(source),sha256=source_hash.hexdigest()))


def matrix_error(actual, expected, frame, entity):
    actual, expected = [list(r) for r in actual], [list(r) for r in expected]
    cells = [(abs(actual[i][j] - expected[i][j]), i, j) for i in range(4) for j in range(4)]
    value, i, j = max(cells)
    need(math.isfinite(value), 'NONFINITE_RESIDUAL')
    return dict(value=value, frame=frame, entity=entity, cell=[i, j],
                expected=expected, actual=actual)


def maximum(previous, current):
    return current if previous is None or current['value'] > previous['value'] else previous


def write_guard(out, context, guard, phase, metrics, checkpoint=None):
    """Write actual measurements before throwing. Classification stays UNKNOWN."""
    for row in metrics.values():
        need(type(row['value']) in (int, float) and math.isfinite(row['value']), 'METRIC_VALUE')
        need(type(row['threshold']) in (int, float) and math.isfinite(row['threshold']), 'THRESHOLD')
        need(all(k in row for k in ('frame', 'entity', 'expected', 'actual', 'space')), 'METRIC_EVIDENCE')
    failed = [k for k, v in metrics.items() if v['value'] > v['threshold']]
    receipt = dict(schema=1, kind='native_guard438', context=context, guard=guard,
                   phase=phase, metrics=metrics, failed=failed, classification='UNKNOWN',
                   artifact_qualified=False, checkpoint=checkpoint)
    name = 'failure-receipt438.json' if failed else 'guard-receipt438.json'
    try:
        atomic_json(Path(out) / name, receipt)
    except (OSError, ValueError) as exc:
        print(json.dumps(dict(diagnostic_write_failed=True, guard=guard, phase=phase,
                              error=type(exc).__name__, artifact_qualified=False)), file=sys.stderr)
        raise RecoveryError('RECOVERY438_DIAGNOSTIC_WRITE_FAILED') from exc
    return receipt


def scope_digest(brief):
    """Frozen perceptual/technical target, independent of incidental recipe names."""
    d = brief['production_contract397']
    return digest(dict(intent=brief['intent'], protected=brief['protected'],
                       references=brief['references'], criteria=d['criteria'],
                       allowed=brief['work_unit']['allowed_domains'],
                       frozen=brief['work_unit']['frozen_domains']))


def validate_policy(root, brief):
    policy = brief.get('production_contract397', {}).get('failure_policy438')
    if policy is None:
        return None
    need(policy.get('version') == 1 and policy.get('scope_digest') == scope_digest(brief), 'TARGET_CHANGED')
    authority = policy['authority']
    path = (Path(root) / authority['path']).resolve()
    need(path.is_relative_to(Path(root).resolve()) and path.is_file() and
         hashlib.sha256(path.read_bytes()).hexdigest() == authority['sha256'], 'AUTHORITY')
    need(policy.get('purpose') in {'production', 'diagnostic', 'implementation_repair'}, 'PURPOSE')
    guards = policy.get('guards', [])
    need(guards and len({g['id'] for g in guards}) == len(guards), 'GUARD_COVERAGE')
    for guard in guards:
        proof = binding(root, guard['qualification'])
        need(proof.get('status') == 'PASS' and proof.get('guard') == guard['id'] and
             proof.get('definition') == guard['definition'], 'GUARD_NOT_QUALIFIED')
        for code in ('handler', 'writer'):
            item = guard[code]
            p = Path(root) / item['path']
            need(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == item['sha256'] and
                 proof.get(code) == item, 'GUARD_CODE_DRIFT')
        need(proof.get('checks') and all(proof['checks'].values()), 'GUARD_TESTS_MISSING')
    return policy


def classify(root, run, evidence):
    """A receipt cannot certify its own cause. Missing diagnostics remain UNKNOWN."""
    need(run['status'] == 'FAILED', 'NOT_FAILED_RUN')
    if evidence is None:
        return dict(classification='UNKNOWN', run=run['id'], reason='No complete diagnostic receipt')
    data = binding(root, evidence)
    need(data.get('kind') == 'native_guard438' and data.get('schema') == 1 and
         data.get('context', {}).get('run') == run['id'], 'FAILURE_PROVENANCE')
    need(data['context'].get('job_digest')==run['job_digest'] and
         data['context'].get('source',{}).get('sha256')==run['parent']['sha256'],'FAILURE_SOURCE_PROVENANCE')
    need(data.get('artifact_qualified') is False and data.get('failed'), 'FAILURE_RECEIPT')
    for name in data['failed']:
        row = data['metrics'][name]
        need(row['value'] > row['threshold'] and all(k in row for k in
             ('frame', 'entity', 'expected', 'actual', 'space')), 'FAILURE_METRIC')
    return dict(classification='UNKNOWN', run=run['id'], evidence=evidence,
                reason='Measured rejection; cause needs separate source-bound diagnosis')


def admit_action(root, state, run, action, prior, *, diagnosis=None):
    policy = validate_policy(root, state['brief'])
    need(policy is not None and policy['purpose'] == action['purpose'], 'NO_ENVELOPE')
    need(run['task'] == state['task'] and run['cycle'] < state['cycle'] and
         run['status'] == 'FAILED', 'ORIGINAL_FAILURE')
    need(action.get('origin') == run['id'] and action.get('scope_digest') == policy['scope_digest'], 'RECOVERY_SCOPE')
    original = binding(root, action['origin_brief'])
    need(scope_digest(original) == policy['scope_digest'], 'RECOVERY_TARGET_CHANGED')
    need(action.get('question') and action.get('evidence'), 'DIAGNOSTIC_QUESTION')
    binding(root, action['evidence'])
    same = [p for p in prior if p['origin'] == action['origin'] and
            p['purpose'] == action['purpose'] and p['question'] == action['question'] and
            p['scope_digest'] == action['scope_digest']]
    need(not same, 'UNCHANGED_REPLAY_ALREADY_USED')
    need(action['purpose'] in {'diagnostic', 'implementation_repair'}, 'ACTION_PURPOSE')
    if action['purpose'] == 'implementation_repair':
        need(diagnosis is not None, 'UNKNOWN_DIAGNOSIS_ONLY')
        finding = binding(root, diagnosis)
        need(finding.get('classification') == 'IMPLEMENTATION_FAULT' and
             finding.get('origin') == run['id'] and finding.get('scope_digest') == policy['scope_digest'] and
             finding.get('target_unchanged') is True and finding.get('thresholds_unchanged') is True and
             finding.get('evidence'), 'REPAIR_NOT_PROVEN')
        for b in finding['evidence'].values():
            binding(root, b)
    return dict(action, diagnosis=diagnosis, run_cycle=state['cycle'])


def install(con):
    con.executescript('''CREATE TABLE IF NOT EXISTS recovery_actions438 (
        id TEXT PRIMARY KEY, task TEXT NOT NULL, cycle INTEGER NOT NULL,
        payload TEXT NOT NULL);
        CREATE TRIGGER IF NOT EXISTS recovery438_no_update BEFORE UPDATE ON recovery_actions438
        BEGIN SELECT RAISE(ABORT,'immutable recovery'); END;
        CREATE TRIGGER IF NOT EXISTS recovery438_no_delete BEFORE DELETE ON recovery_actions438
        BEGIN SELECT RAISE(ABORT,'immutable recovery'); END;''')


def native_admission(root, con, state, step, recipe, *, record_id=None):
    """Called by the bridge, never a recovery bypass of its governance guard."""
    kinds = {e.get('kind') for e in recipe.get('edits', [])}
    required = bool(kinds & {'mounted_grip_fk482','mounted_powergrip481','mounted_grip479','mounted_grip475_field','mounted_thumb477','mounted_thumb475','mounted_grip475','mounted_grip474','mounted_spear471','mounted_spear469','mounted_rein466','mounted_arms463','mounted_lift457','mounted_flag457_refresh','mounted_wrist457','mounted_flag455_refresh','mounted_spear455_station','mounted_rein_transition454_repair','mounted_right_support454','mounted_rein441_pose','mounted_spear436_skinfit', 'mounted_grasp439_pose', 'mounted_grasp440_transfer'})
    policy = validate_policy(root, state['brief'])
    need(not required or policy is not None, 'CRITICAL_GUARD_CONTRACT_REQUIRED')
    if policy is None:
        return None
    for kind,filename in [('mounted_grip_fk482','nihang_grip_fk482'),('mounted_powergrip481','nihang_powergrip481'),('mounted_grip479','nihang_grip479'),('mounted_grip475_field','nihang_grip475_field'),('mounted_thumb477','nihang_thumb477'),('mounted_thumb475','nihang_thumb475'),('mounted_grip475','nihang_grip475'),('mounted_grip474','nihang_grip474'),('mounted_spear471','nihang_spear471'),('mounted_spear469','nihang_spear469'),('mounted_rein466','nihang_rein466'),('mounted_arms463','nihang_arms463'),('mounted_lift457','nihang_lift457'),('mounted_flag457_refresh','nihang_flag457')]:
        if kind in kinds:
            import importlib
            h=importlib.import_module('.adapters.blender.'+filename,package=__package__)
            guards={g['id']:g for g in policy['guards']}
            for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
                need(ident in guards and guards[ident]['definition']==definition,'GUARD_DEFINITION_CHANGED')
                need(guards[ident]['handler']['path']=='src/movie_factory/adapters/blender/'+filename+'.py' and guards[ident]['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_grip_fk482' in kinds:
        from .adapters.blender import nihang_grip_fk482 as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_grip_fk482.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_powergrip481' in kinds:
        from .adapters.blender import nihang_powergrip481 as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_powergrip481.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_grip479' in kinds:
        from .adapters.blender import nihang_grip479 as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_grip479.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_grip475_field' in kinds:
        from .adapters.blender import nihang_grip475_field as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_grip475_field.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_thumb477' in kinds:
        from .adapters.blender import nihang_thumb477 as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_thumb477.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_thumb475' in kinds:
        from .adapters.blender import nihang_thumb475 as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_thumb475.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_grip475' in kinds:
        from .adapters.blender import nihang_grip475 as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_grip475.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_grip474' in kinds:
        from .adapters.blender import nihang_grip474 as h
        guards={g['id']:g for g in policy['guards']}
        need(h.QUALITY in guards and guards[h.QUALITY]['definition']==h.QUALITY_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[h.QUALITY]['handler']['path']=='src/movie_factory/adapters/blender/nihang_grip474.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_wrist457' in kinds:
        from .adapters.blender import nihang_wrist457 as h
        guards={g['id']:g for g in policy['guards']}
        for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
            need(ident in guards and guards[ident]['definition']==definition,'GUARD_DEFINITION_CHANGED')
            need(guards[ident]['handler']['path']=='src/movie_factory/adapters/blender/nihang_wrist457.py' and guards[ident]['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_flag455_refresh' in kinds:
        from .adapters.blender import nihang_flag455 as h
        guards={g['id']:g for g in policy['guards']}
        for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
            need(ident in guards and guards[ident]['definition']==definition,'GUARD_DEFINITION_CHANGED')
            need(guards[ident]['handler']['path']=='src/movie_factory/adapters/blender/nihang_flag455.py' and guards[ident]['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_spear455_station' in kinds:
        from .adapters.blender import nihang_spear455 as h
        guards={g['id']:g for g in policy['guards']}
        for ident,definition in [(h.STATION_SOURCE,h.STATION_SOURCE_DEFINITION),(h.STATION_GUARD,h.STATION_DEFINITION)]:
            need(ident in guards and guards[ident]['definition']==definition,'GUARD_DEFINITION_CHANGED')
            need(guards[ident]['handler']['path']=='src/movie_factory/adapters/blender/nihang_spear455.py' and guards[ident]['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_rein_transition454_repair' in kinds:
        from .adapters.blender import nihang_repair454 as repair,nihang_support454 as support,nihang_rein441 as rein
        guards={g['id']:g for g in policy['guards']}
        for ident,definition,path in [(repair.SOURCE_GUARD,repair.SOURCE_DEFINITION,'nihang_repair454.py'),(support.GUARD_ID,support.GUARD_DEFINITION,'nihang_support454.py'),('REIN441_PRESERVATION',rein.GUARD_DEFINITION,'nihang_rein441.py')]:
            need(ident in guards and guards[ident]['definition']==definition,'GUARD_DEFINITION_CHANGED')
            need(guards[ident]['handler']['path']=='src/movie_factory/adapters/blender/'+path and guards[ident]['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_right_support454' in kinds:
        from .adapters.blender.nihang_support454 import GUARD_ID,GUARD_DEFINITION
        guards={g['id']:g for g in policy['guards']}
        need(GUARD_ID in guards and guards[GUARD_ID]['definition']==GUARD_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards[GUARD_ID]['handler']['path']=='src/movie_factory/adapters/blender/nihang_support454.py' and guards[GUARD_ID]['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_rein441_pose' in kinds:
        from .adapters.blender.nihang_rein441 import GUARD_DEFINITION
        guards={g['id']:g for g in policy['guards']}
        need('REIN441_PRESERVATION' in guards and guards['REIN441_PRESERVATION']['definition']==GUARD_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards['REIN441_PRESERVATION']['handler']['path']=='src/movie_factory/adapters/blender/nihang_rein441.py' and guards['REIN441_PRESERVATION']['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_spear436_skinfit' in kinds:
        from .adapters.blender.nihang_spear436 import GUARD_DEFINITION
        guards = {g['id']: g for g in policy['guards']}
        need('SPEAR436_PRESERVATION' in guards and
             guards['SPEAR436_PRESERVATION']['definition'] == GUARD_DEFINITION, 'GUARD_DEFINITION_CHANGED')
        need(guards['SPEAR436_PRESERVATION']['handler']['path']=='src/movie_factory/adapters/blender/nihang_spear436.py'
             and guards['SPEAR436_PRESERVATION']['writer']['path']=='src/movie_factory/failure_recovery438.py',
             'WRONG_GUARD_IMPLEMENTATION')
    if 'mounted_grasp440_transfer' in kinds:
        from .adapters.blender.nihang_grasp440 import GUARD_DEFINITION
        guards = {g['id']: g for g in policy['guards']}
        need('GRASP440_SOURCE_FORM' in guards and guards['GRASP440_SOURCE_FORM']['definition']==GUARD_DEFINITION,'GUARD_DEFINITION_CHANGED')
        need(guards['GRASP440_SOURCE_FORM']['handler']['path']=='src/movie_factory/adapters/blender/nihang_grasp440.py'
             and guards['GRASP440_SOURCE_FORM']['writer']['path']=='src/movie_factory/failure_recovery438.py','WRONG_GUARD_IMPLEMENTATION')
    if kinds & {'mounted_grasp439_pose','mounted_grasp440_transfer'}:
        from .adapters.blender.nihang_grasp439 import GUARD_DEFINITION
        guards = {g['id']: g for g in policy['guards']}
        need('GRASP439_PRESERVATION' in guards and guards['GRASP439_PRESERVATION']['definition'] == GUARD_DEFINITION, 'GUARD_DEFINITION_CHANGED')
        need(guards['GRASP439_PRESERVATION']['handler']['path']=='src/movie_factory/adapters/blender/nihang_grasp439.py'
             and guards['GRASP439_PRESERVATION']['writer']['path']=='src/movie_factory/failure_recovery438.py',
             'WRONG_GUARD_IMPLEMENTATION')
    if policy['purpose'] == 'production' or step != state['brief']['production_contract397']['operations'][0]['id']:
        return None
    action = policy['action']
    row = con.execute('SELECT record FROM native_runs WHERE id=?', (action['origin'],)).fetchone()
    need(row is not None, 'UNKNOWN_ORIGIN_RUN')
    prior = [json.loads(x[0]) for x in con.execute(
        'SELECT payload FROM recovery_actions438 WHERE task=?', (state['task'],))]
    # Idempotent read at capability check does not create a second permission.
    if record_id:
        previous = con.execute('SELECT payload FROM recovery_actions438 WHERE id=?', (record_id,)).fetchone()
        if previous:
            stored = json.loads(previous[0])
            need(stored['run_cycle'] == state['cycle'] and
                 all(stored[k] == v for k, v in action.items()), 'ACTION_REUSED')
            return stored
    approved = admit_action(root, state, json.loads(row[0]), action, prior,
                            diagnosis=policy.get('diagnosis'))
    if record_id:
        con.execute('INSERT INTO recovery_actions438 VALUES(?,?,?,?)',
                    (record_id, state['task'], state['cycle'], json.dumps(approved, sort_keys=True)))
    return approved


def handoff(reason, progress, *, evidence, internal_actions=(), complete=False, director_av=False):
    need(evidence, 'HANDOFF_EVIDENCE')
    need(reason in {'completed', 'director_review', 'authority_exhausted', 'method_stop', 'material_decision'},
         'HANDOFF_REASON')
    need(not internal_actions, 'AUTHORIZED_INTERNAL_WORK_REMAINS')
    if reason == 'completed':
        need(complete, 'NOT_COMPLETE')
    elif reason == 'director_review':
        need(director_av, 'NO_REVIEW_QUEUE')
    elif reason == 'authority_exhausted':
        need(progress['remaining'] == 0, 'ALLOWANCE_REMAINS')
    elif reason == 'method_stop':
        need(progress['blocked_features'] or progress['retirement'], 'NO_METHOD_STOP')
    return dict(version=1, reason=reason, evidence=evidence,
                manual_semantic_review_required=True, raw_chat_intercepted=False)
