"""Synthetic structure tests; actual-media calibration is a separate record."""
import copy
import json
from pathlib import Path
import pytest
from movie_factory import outcome_review463 as o, production_knowledge as pk


def write(root, name, value):
    p = root / name
    p.write_text(json.dumps(value) if isinstance(value, (dict, list)) else value)
    return dict(path=name, sha256=pk.file_hash(p))


@pytest.fixture
def case(tmp_path):
    r = tmp_path
    authority = write(r, 'director.md', 'Extend the spear arm at the plant; open rein reach.')
    ref = write(r, 'reference.mov', 'synthetic reference binding only')
    native = write(r, 'source.blend', 'synthetic native binding only')
    image = write(r, 'candidate.png', 'synthetic candidate image binding only')
    pair = write(r, 'pair.png', 'synthetic pair binding only')
    refim = write(r, 'ref.png', 'synthetic reference image binding only')
    frames = write(r, 'frames.json', [dict(frame=303, view='film', file='candidate.png', sha256=image['sha256'])])
    sample = write(r, 'sample.json', dict(frame=303, view='film', native=native,
                                        image=image, frame_manifest=frames))
    manifest = dict(version=1, authority=authority,
        anchors=[dict(id='intent', source=authority,
                      source_excerpt='Extend the spear arm at the plant', assertion='Near-extended spear arm at plant')],
        claims=[dict(id='plant', anchor='intent', criterion='arm', cell='plant',
                     phase='plant', subject='spear arm', positive_feature='Low hand and near-extension',
                     reference='motion', reference_binding=ref, reference_role='faithful_motion',
                     reference_frames=[489], candidate_frames=[303], views=['film'])])
    mb = write(r, 'outcome.json', manifest)
    b = dict(references=[dict(id='motion', binding=ref, role='faithful_motion')],
             outcome_review463=dict(version=1, manifest=mb, claims=['plant'], level='target'),
             production_contract397=dict(criteria=[dict(id='arm', cells=['plant'], kind='judgment',
                human_av=False, anchor='Near-extended spear arm at plant')]))
    candidate = dict(version='fixture', artifacts=dict(native=native, frame=image))
    evidence = dict(im=dict(binding=image, candidate_digest=pk.digest(candidate), mode='image'))
    comp = dict(claim='plant', manifest=mb, reference_frame=489, candidate_frame=303,
                view='film', reference_source=ref, reference_image=refim, candidate_image='im',
                paired_image=pair, candidate_sample=sample, observed='Synthetic explicit observation',
                largest_mismatch='None in this structural fixture', projection_limits='Synthetic only',
                mismatch_status='none')
    result = dict(evidence=evidence, contract_checks397=[dict(id='arm', status='PASS',
        cells=[dict(id='plant', status='PASS', evidence=['im'], comparison463=comp)])])
    return r, b, candidate, result, manifest


def test_scoped_complete_fixture_and_trace(case):
    r, b, c, v, _ = case
    o.review(r, b, c, v)
    p = o.proof_conditions(b, ['arm'], v)
    o.compatible_proof(b, p, ['plant'])
    assert p['outcome463']['claims'] == ['plant']


@pytest.mark.parametrize('key', ['comparison463', 'evidence'])
def test_generic_shared_pass_cannot_replace_observation(case, key):
    r, b, c, v, _ = case
    v['contract_checks397'][0]['cells'][0].pop(key)
    with pytest.raises(ValueError): o.review(r, b, c, v)


@pytest.mark.parametrize('key,value', [('candidate_frame', 333), ('reference_frame', 510),
                                    ('view', 'occluded'), ('reference_source', {}),
                                    ('observed', ''), ('largest_mismatch', ''),
                                    ('projection_limits', ''), ('mismatch_status', 'blocking')])
def test_wrong_phase_source_or_known_failure_is_rejected(case, key, value):
    r, b, c, v, _ = case
    v['contract_checks397'][0]['cells'][0]['comparison463'][key] = value
    with pytest.raises(ValueError): o.review(r, b, c, v)


def test_anchor_cannot_be_weakened_to_angle_variation(case):
    r, b, _, _, _ = case
    b['production_contract397']['criteria'][0]['anchor'] = 'Elbow angle varies'
    with pytest.raises(ValueError, match='WEAKENED_ANCHOR'): o.contract(r, b)


def test_same_id_cannot_hide_contract_replacement_or_removal(case):
    r, b, _, _, m = case
    new = copy.deepcopy(b);new.pop('outcome_review463')
    with pytest.raises(ValueError, match='DROPPED'): o.reconcile(r, b, new, m['authority'])
    new = copy.deepcopy(b);new['outcome_review463']['manifest'] = write(r, 'changed.json', m)
    with pytest.raises(ValueError, match='CHANGED_OUTCOME'): o.reconcile(r, b, new, m['authority'])


def test_wrist_proof_cannot_close_elbow(case):
    _, b, _, v, _ = case
    p = o.proof_conditions(b, ['arm'], v)
    with pytest.raises(ValueError, match='OVERCLAIM'): o.compatible_proof(b, p, ['rein'])


def test_integration_cannot_drop_a_required_claim(case):
    r, b, _, _, m = case
    m['claims'].append(dict(m['claims'][0], id='rein', cell='rein'))
    b['outcome_review463']['manifest'] = write(r, 'both.json', m)
    # Narrow target proof remains permitted; only whole-outcome claim is blocked.
    o.contract(r, b)
    b['outcome_review463']['level'] = 'integration'
    with pytest.raises(ValueError, match='INTEGRATION_OMISSION'): o.contract(r, b)


def test_stale_native_image_and_manifest_fail(case):
    r, b, c, v, _ = case
    (r/'candidate.png').write_text('changed')
    with pytest.raises(ValueError): o.review(r, b, c, v)


def test_numeric_veto_not_overridden_by_visual_pass(case):
    r, b, c, v, m = case
    m['claims'][0]['measurement_vetoes'] = ['measured_reach']
    mb = write(r, 'bounded.json', m);b['outcome_review463']['manifest'] = mb
    v['contract_checks397'][0]['cells'][0]['comparison463']['manifest'] = mb
    v['contract_checks397'].append(dict(id='measured_reach', status='FAIL', cells=[]))
    with pytest.raises(ValueError, match='MEASUREMENT_VETO'): o.review(r, b, c, v)


def test_saved457_generic_assessment_is_not_a_paired_review(case):
    r, b, c, _, _ = case
    old = json.loads((Path(__file__).parents[1]/'results/nihang457-articulation/c389-pose-ASSESSMENT.json').read_text())
    v = dict(evidence={}, contract_checks397=[dict(id='arm', status='PASS',
        observation=old['observation'], cells=[dict(id='plant', status='PASS', evidence=[])])])
    with pytest.raises(ValueError, match='COMPARISON_REQUIRED'): o.review(r, b, c, v)


def test_legacy_contracts_are_unchanged():
    assert o.contract(None, {}) is None
    o.review(None, {}, {}, {})
