"""Synthetic enforcement tests, not perceptual qualification or real authority."""
import copy
import json
import pytest
from movie_factory import standing_authority528 as a, production_workflow as w
from movie_factory import output_review485 as o, production_knowledge as p


def put(root, name, value):
    q = root / name
    q.write_text(json.dumps(value) if not isinstance(value, str) else value)
    return dict(path=name, sha256=p.file_hash(q))


@pytest.fixture
def case(tmp_path, monkeypatch):
    c = w.Controller(tmp_path, '.runtime/factory-entry.sqlite3')
    b = put(tmp_path, 'authority.md', 'SYNTHETIC Director standing authority')
    a.adopt(c, b, 'adopt')
    state = dict(task='t', cycle=11, max_corrections=35,
                 allowance_history=[dict(decision=b, prior_cycle=10,
                     prior_max_corrections=10, additional_corrections=25)])
    monkeypatch.setattr(c, '_state', lambda con, task: copy.deepcopy(state))
    g = a.grant(c, 't', 'grant')
    return tmp_path, c, b, state, g


def test_grant_is_idempotent_not_a_renewal(case):
    root, c, b, s, g = case
    assert a.grant(c, 't', 'another-name') == g
    with c.connect() as con:
        assert len([e for e in o.events(con) if e['kind'] == 'standing_grant528']) == 1
        assert a.active(root, con, dict(s, cycle=36)) is None


@pytest.mark.parametrize('kind,classification', [('startup', 'verified_startup'), ('admission', 'predispatch')])
def test_three_recoveries_across_entire_grant(case, kind, classification):
    root, c, b, s, g = case
    for i in range(4):
        f = put(root, f'failure{i}.json', dict(classification=classification,
                    diagnosis='Measured failure', remedy='Reviewed unchanged retry'))
        with c.transaction() as con:
            if i < 3:
                a.consume(root, con, dict(s, cycle=11+i), kind, f, f'use{i}')
            else:
                with pytest.raises(ValueError, match='RESERVE_EXHAUSTED'):
                    a.consume(root, con, dict(s, cycle=25), kind, f, 'fourth')


def test_same_failure_cannot_be_recovered_twice(case):
    root, c, b, s, g = case
    f = put(root, 'failure.json', dict(classification='predispatch', diagnosis='actual', remedy='tested'))
    with c.transaction() as con:
        a.consume(root, con, s, 'admission', f, 'one')
    with c.transaction() as con:
        with pytest.raises(ValueError, match='ALREADY_RECOVERED'):
            a.consume(root, con, s, 'admission', f, 'two')


def test_diagnosis_and_failure_class_required(case):
    root, c, b, s, g = case
    for value in [dict(classification='predispatch'),
                  dict(classification='artistic', diagnosis='bad form', remedy='another pose')]:
        f = put(root, 'bad.json', value)
        with c.transaction() as con:
            with pytest.raises(ValueError):
                a.consume(root, con, s, 'startup', f, 'bad')


def test_context_expansion_bounded_and_source_exact(case):
    root, c, b, s, g = case
    sources = [dict(id='required', binding=b)]
    value = dict(decision='standing_context_expansion528', task='t', packet_bytes=131072,
                 source_bytes=65536, selection_review='Reviewed deduplication; no omission',
                 required_sources_preserved=True, sources_digest=p.digest(sources))
    receipt = put(root, 'context.json', value)
    assert a.context_expansion(root, receipt, sources=sources)['packet_bytes'] == 131072
    with pytest.raises(ValueError, match='SOURCE_SCOPE'):
        a.context_expansion(root, receipt, sources=[])
    receipt = put(root, 'context.json', dict(value, packet_bytes=131073))
    with pytest.raises(ValueError, match='CONTEXT_LIMIT'):
        a.context_expansion(root, receipt)


def test_diagnostic_hypothesis_is_not_a_qualified_art_receipt(case):
    root, c, b, s, g = case
    asset = put(root, 'candidate.blend', 'SYNTHETIC native')
    notes = put(root, 'observations.md', 'Wrist mismatch retained, not accepted.')
    package = dict(id='wrist', task='t', end=35)
    q = dict(package='wrist', task='t', start=11, end=35, accepted=False,
             production_use=False, artifact=asset, kind='target_form', consumer_steps=['test'],
             hypothesis='Articulate the wrist without changing fingers', known_failures=['wrist'],
             frozen_domains=['fingers'], next_discriminator='Revealing low pose', observations=[notes])
    receipt = put(root, 'diagnostic.json', q)
    item = dict(artifact=asset, kind='target_form', consumer_steps=['test'], diagnostic528=receipt)
    brief = dict(diagnostic_package528=package)
    assert a.diagnostic_input(root, brief, item, 'test', s)
    assert not any(e['kind'] == 'receipt' for e in o.events(c.connect()))
    with pytest.raises(ValueError, match='DIAGNOSTIC_PACKAGE'):
        a.diagnostic_input(root, dict(diagnostic_package528=dict(package, id='other')), item, 'test', s)
    q['accepted'] = True
    item['diagnostic528'] = put(root, 'diagnostic.json', q)
    with pytest.raises(ValueError, match='DIAGNOSTIC_PACKAGE'):
        a.diagnostic_input(root, brief, item, 'test', s)


def queue_case(case):
    root, c, b, s, g = case
    from PIL import Image
    Image.new('RGB', (24,24)).save(root/'view.jpg')
    image = dict(path='view.jpg', sha256=p.file_hash(root/'view.jpg'))
    candidate = dict(artifacts=dict(native=image))
    guard=put(root,'guard.json',dict(guard_status='PASS',known_failures=[]))
    brief = dict(diagnostic_package528=dict(id='wrist', criteria=['wrist'],guard_reports528=['guard.json']),
                 production_contract397=dict(criteria=[dict(id='wrist', cells=['plant'])]),
                 output_review485=dict(blocking_defects=[dict(id='bend', criterion='wrist')]))
    s['brief'] = brief
    result = dict(task='t', cycle=11, contract=p.digest(brief), package='wrist',
         candidate=candidate, known_scoped_defects=[], deferred_parent_scope=['hoist'],
         artistic_approved=False, production_approved=False, director_judgment='PENDING',
         criteria=['wrist'], closed_defects=['bend'],technical_vetoes528={'guard.json':dict(native=image,binding=guard)}, checks=[dict(criterion='wrist', cell='plant',
             observation='SYNTHETIC observed fixture', mismatches=[], technical_status='PASS',
             internal_observation='NO_KNOWN_DEFECT', director_verdict='NOT_RUN',
             intended=image, revealing=image, reference=image, technical=image)])
    q = dict(status='AWAITING_DIRECTOR_WORK_PACKAGE', candidate=candidate, clips=[image])
    return root,c,s,result,q


def test_queue_remains_pending_not_acceptance(case, monkeypatch):
    # Media parser is independently tested with real video metadata. This is
    # only the surrounding pending-state contract, not real AV qualification.
    from movie_factory import review_metadata456
    monkeypatch.setattr(review_metadata456, 'validate_queue', lambda root, queue: queue['clips'])
    root,c,s,result,q = queue_case(case)
    q['internal_review528'] = put(root, 'review.json', result)
    with c.connect() as con:
        assert a.validate_queue(root, con, s, q)['director_judgment'] == 'PENDING'


def test_images_cannot_stand_in_for_motion(case):
    root,c,s,result,q = queue_case(case)
    q['internal_review528'] = put(root, 'review.json', result)
    with c.connect() as con:
        with pytest.raises(ValueError, match='VERIFIED_MOTION_MEDIA'):
            a.validate_queue(root, con, s, q)


def test_diagnostic_capture_cannot_waive_a_failed_native_guard(case):
    root,c,s,result,q=queue_case(case)
    failed=put(root,'guard.json',dict(guard_status='FAIL',known_failures=['outside body changed']))
    result['technical_vetoes528']['guard.json']['binding']=failed
    q['internal_review528']=put(root,'review.json',result)
    with c.connect() as con:
        with pytest.raises(ValueError,match='TECHNICAL_VETO'):a.validate_queue(root,con,s,q)


def test_native_inventory_profiles_use_the_actual_nested_schema(case, monkeypatch):
    from movie_factory import quality_readiness511 as quality, review_metadata456
    root,c,s,result,q = queue_case(case)
    profile=dict(frame=296, view='dorsal', subject='hand', engine='BLENDER_EEVEE')
    native=result['candidate']['artifacts']['native']
    samples={'s':dict(conditions=profile, native=native)}
    monkeypatch.setattr(quality, 'policy', lambda *args: True)
    monkeypatch.setattr(quality, 'inventory', lambda *args: (
        dict(evidence_conditions={'wrist':{'plant':[profile]}}), {}, set(), samples))
    seen=[]
    monkeypatch.setattr(quality, 'verify_sample', lambda root, sample, expected: seen.append((sample,expected)))
    monkeypatch.setattr(review_metadata456, 'validate_queue', lambda root, queue: queue['clips'])
    q['internal_review528']=put(root,'review.json',result)
    with c.connect() as con:a.validate_queue(root,con,s,q)
    assert seen==[(samples['s'],profile)]
    samples['s']['native']={'path':'wrong','sha256':'0'*64}
    with c.connect() as con:
        with pytest.raises(ValueError,match='QUEUE_NATIVE_OWNER'):a.validate_queue(root,con,s,q)


@pytest.mark.parametrize('mutation', ['known_defect','missing_view','missing_cell','fake_acceptance','stale_contract','missing_closure'])
def test_queue_rejects_predictable_escapes(case, mutation):
    root,c,s,result,q = queue_case(case)
    if mutation == 'known_defect': result['known_scoped_defects'] = ['bad wrist']
    if mutation == 'missing_view': del result['checks'][0]['revealing']
    if mutation == 'missing_cell': result['checks'] = []
    if mutation == 'fake_acceptance': result['artistic_approved'] = True
    if mutation == 'stale_contract': result['contract'] = '0'*64
    if mutation == 'missing_closure': result['closed_defects'] = []
    q['internal_review528'] = put(root, 'review.json', result)
    with c.connect() as con:
        with pytest.raises(ValueError): a.validate_queue(root, con, s, q)
