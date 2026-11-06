"""Synthetic authority/transport tests; no live calls or perceptual qualification."""
import copy
import json

import pytest

from movie_factory import output_review485 as o, stage_routing, review_control as rc
from movie_factory import production_knowledge as pk
from test_output_review485 import case, write


def campaign(case):
    root = case['root']
    authority = write(root, 'campaign-authority.md', 'SYNTHETIC approved finite four-call diagnostic')
    oracle = write(root, 'oracle.json', {'hand': {'grasp:plant': 'PASS'}, 'hip': {'grasp:plant': 'PASS'}})
    images = [v['image'] for v in case['packet']['views']]
    calls = []
    for domain in ['hand', 'hip']:
        prompt = write(root, domain + '.json', {'domain': domain, 'instructions': 'synthetic cells only'})
        for index in [1, 2]:
            calls.append(dict(id=domain + str(index), domain=domain,
                              repeat_of=domain + '1' if index == 2 else None,
                              prompt=prompt, images=images))
    data = dict(version=1, authority=authority, maximum_calls=4, purpose='calibration',
                model='gpt-6.1-sol', effort='high', calls=calls, oracle=oracle)
    binding = write(root, 'campaign.json', data)
    return authority, binding, data


def grant(case):
    authority, binding, data = campaign(case)
    o.authorize_calls(case['c'], authority, 4, 'calibration', 'campaign-grant', campaign=binding)
    return data


def run(case, data, call_id, **changes):
    spec = next(c for c in data['calls'] if c['id'] == call_id)
    prompt = json.loads((case['root'] / spec['prompt']['path']).read_text())
    return o.run_frozen(case['c'], 'campaign-grant', changes.get('prompt', prompt),
                        changes.get('images', spec['images']), case['root'] / ('neutral-' + call_id),
                        case['root'] / (call_id + '-response.json'), call_id,
                        transport_recovery=changes.get('transport_recovery'))


@pytest.mark.parametrize('maximum,purpose', [(3, 'calibration'), (4, 'production'), (5, 'calibration'), (True, 'calibration')])
def test_normal_grant_limit_not_broadened(case, maximum, purpose):
    authority, binding, _ = campaign(case)
    with pytest.raises(ValueError, match='CALL_GRANT'):
        o.authorize_calls(case['c'], authority, maximum, purpose, 'bad')


def test_four_requires_bound_campaign_and_does_not_change_old_grant(case):
    authority, binding, _ = campaign(case)
    with pytest.raises(ValueError, match='CALL_GRANT'):
        o.authorize_calls(case['c'], authority, 4, 'calibration', 'bad')
    o.authorize_calls(case['c'], authority, 4, 'calibration', 'four', campaign=binding)
    with case['c'].connect() as con:
        assert next(e for e in o.events(con) if e['id'] == 'grant')['data']['maximum'] == 2
    with pytest.raises(ValueError, match='CALL_AUTHORITY_ALREADY_USED'):
        o.authorize_calls(case['c'], authority, 4, 'calibration', 'again', campaign=binding)


@pytest.mark.parametrize('change', ['repeat', 'domains', 'model', 'authority', 'oracle'])
def test_campaign_rejects_wrong_shape_or_authority(case, change):
    authority, _, data = campaign(case)
    if change == 'repeat': data['calls'][1]['prompt'] = data['calls'][2]['prompt']
    elif change == 'domains': data['calls'][2]['domain'] = 'other'
    elif change == 'model': data['model'] = 'gpt-6-astra'
    elif change == 'authority': data['authority'] = case['authority']
    else: data['oracle'] = write(case['root'], 'wrong-oracle.json', {'hand': {}})
    binding = write(case['root'], 'campaign.json', data)
    with pytest.raises(ValueError, match='CALIBRATION_CAMPAIGN'):
        o.authorize_calls(case['c'], authority, 4, 'calibration', 'bad', campaign=binding)


def test_bound_payload_only_and_repeat_requires_actual_first_call(case):
    data = grant(case)
    with pytest.raises(ValueError, match='CALIBRATION_FIRST_CALL_REQUIRED'): run(case, data, 'hand2')
    with pytest.raises(ValueError, match='CALIBRATION_CAMPAIGN_INPUT'): run(case, data, 'hand1', prompt={'changed': True})
    with pytest.raises(ValueError, match='RUNTIME_PACKET_BOUND'): run(case, data, 'hand1', images=[])
    run(case, data, 'hand1')
    run(case, data, 'hand2')
    run(case, data, 'hip1')
    run(case, data, 'hip2')
    with pytest.raises(ValueError, match='RESPONSE_ALREADY_EXISTS'): run(case, data, 'hand2')
    with case['c'].connect() as con:
        calls = [e for e in o.events(con) if e['kind'] == 'call_reserved']
    assert len(calls) == 4


def test_first_mismatch_stops_repeat_but_not_other_domain(case):
    data = grant(case)
    case['result']['cells'][0]['status'] = 'FAIL'
    response = run(case, data, 'hand1')
    assert not o.calibration_score(case['root'], data, 'hand', response['result'])['matches_all']
    with pytest.raises(ValueError, match='CALIBRATION_EARLY_STOP'): run(case, data, 'hand2')
    case['result']['cells'][0]['status'] = 'PASS'
    run(case, data, 'hip1')
    run(case, data, 'hip2')
    with case['c'].connect() as con:
        assert len([e for e in o.events(con) if e['kind'] == 'call_reserved']) == 3


def test_oracle_drift_and_model_change_block_before_reservation(case, monkeypatch):
    data = grant(case)
    monkeypatch.setattr(stage_routing, 'resolve', lambda *a, **kw: {'model': 'gpt-6-astra'})
    with pytest.raises(ValueError, match='CALIBRATION_CAMPAIGN_MODEL'): run(case, data, 'hand1')
    (case['root'] / 'oracle.json').write_text('{}')
    with pytest.raises(ValueError): run(case, data, 'hand1')
    with case['c'].connect() as con:
        assert not [e for e in o.events(con) if e['kind'] == 'call_reserved']


@pytest.mark.parametrize('result', [{}, {'cells': []}, {'cells': [{'id': 'extra', 'status': 'PASS'}]}])
def test_missing_or_extra_cells_never_score_as_success(case, result):
    data = grant(case)
    if not result.get('cells'):
        with pytest.raises(rc.Blocked, match='EMPTY_REQUIRED_ROWS'):
            o.calibration_score(case['root'], data, 'hand', result)
    else:
        assert not o.calibration_score(case['root'], data, 'hand', result)['matches_all']


def test_fabricated_matching_cells_still_do_not_qualify(case):
    data = grant(case)
    score = o.calibration_score(case['root'], data, 'hand', copy.deepcopy(case['result']))
    assert score['matches_all'] and not score['production_qualification']


def test_transport_recovery_uses_existing_identical_slot_without_reset(case, monkeypatch):
    data = grant(case)
    with monkeypatch.context() as patch:
        def fail(*a, **kw): raise rc.Blocked('SYNTHETIC_DIRECTIVE_TRANSPORT')
        patch.setattr(o.shutil, 'copyfile', fail)
        with pytest.raises(rc.Blocked): run(case, data, 'hand1')
    evidence = write(case['root'], 'failure.txt', 'SYNTHETIC transport-only observation')
    recovery = write(case['root'], 'recovery.json', dict(authority=data['authority'],
        campaign=dict(path='campaign.json', sha256=pk.file_hash(case['root'] / 'campaign.json')),
        failed_call='hand1', recovery_call='hand2',
        failure_stage='directive_transport_before_runtime_creation', inference_started=False,
        evidence=evidence))
    run(case, data, 'hand2', transport_recovery=recovery)
    with case['c'].connect() as con:
        es = o.events(con)
    assert len([e for e in es if e['kind'] == 'call_reserved']) == 2
    assert next(e for e in es if e['id'] == 'hand1:closed')['data']['inference_started'] is False
    assert next(e for e in es if e['id'] == 'hand2:transport-recovery')['data']['consumes_existing_slot']


def test_transport_recovery_cannot_override_a_semantic_failure(case):
    data = grant(case)
    case['result']['cells'][0]['status'] = 'FAIL'
    run(case, data, 'hand1')
    recovery = write(case['root'], 'recovery.json', dict(authority=data['authority'],
        campaign=dict(path='campaign.json', sha256=pk.file_hash(case['root'] / 'campaign.json')),
        failed_call='hand1', recovery_call='hand2',
        failure_stage='directive_transport_before_runtime_creation', inference_started=False,
        evidence=write(case['root'], 'failure.txt', 'SYNTHETIC not genuine transport evidence')))
    with pytest.raises(ValueError, match='CALIBRATION_TRANSPORT_RECOVERY_SCOPE'):
        run(case, data, 'hand2', transport_recovery=recovery)


def test_absolute_directive_path_fails_before_a_reservation(case):
    from test_review494 import directive
    data = grant(case)
    d = directive(case['root'], stage_routing.SOL)
    d['human_source']['path'] = str(case['root'] / d['human_source']['path'])
    (case['root'] / stage_routing.DIRECTIVE_PATH).write_text(json.dumps(d))
    with pytest.raises(rc.Blocked, match='RELATIVE_PATH_REQUIRED'):
        run(case, data, 'hand1')
    with case['c'].connect() as con:
        assert not [e for e in o.events(con) if e['kind'] == 'call_reserved']
