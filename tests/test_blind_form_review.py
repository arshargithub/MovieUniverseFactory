import pytest
from movie_factory.blind_form_review import comparison_prompt, disposition


def observed(preference, floor):
    return dict(preference=preference, A=dict(floor=floor, observation='Changed opening at temple', adjacent_effect='Lining visible at brow'),
                B=dict(floor='pass', observation='Consistent silhouette', adjacent_effect='Lining sits flat'),
                deciding_evidence='Whole front at shot scale', strongest_counterevidence='Less legible in the far view')


@pytest.mark.parametrize('preference,floor,expected', [
    ('A','pass','eligible_for_scoped_review'), ('A','fail','hold'),
    ('B','pass','hold'), ('tie','pass','no_visible_gain'),
    ('unobservable','pass','unverified'), ('A','unobservable','unverified'),
])
def test_relative_and_absolute_requirements(preference, floor, expected):
    v=observed(preference,floor)
    assert disposition(v,'A')==expected
    v['A'],v['B']=v['B'],v['A']
    v['preference']={'A':'B','B':'A'}.get(preference,preference)
    assert disposition(v,'B')==expected


def test_readable_without_adjacent_evidence_cannot_pass():
    r=observed('A','pass')
    r['A']['adjacent_effect']=' '
    assert disposition(r,'A')=='unverified'


def test_neutral_comparison_includes_tie_and_independent_floors():
    prompt=comparison_prompt('Garment', ['Design'], ['A and B'])
    assert prompt['image_order']==['Design','A and B']
    assert 'tie or unobservable' in prompt['instructions']
    assert 'Either, both or neither' in prompt['instructions']


def test_an_order_sensitive_comparison_cannot_advance():
    from movie_factory.blind_form_review import reversed_order_disposition
    first = observed('A', 'pass')
    assert reversed_order_disposition(first, 'B', observed('A','pass')) == 'unverified'
    assert reversed_order_disposition(first, 'B', observed('B','pass')) == 'hold'


def test_declared_control_cannot_be_overridden_by_a_pass_label(tmp_path):
    import hashlib
    import json
    from movie_factory.blind_form_review import require_declared_comparison

    def bind(path):
        return {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}

    def read(path):
        return json.loads(path.read_text())

    def store(name, value):
        path = tmp_path / name
        path.write_text(json.dumps(value))
        return bind(path)

    native = {'path': 'rider.blend', 'sha256': 'frozen'}
    store('order-control-plan.json', {'native': native})
    decision = {'controlled': 'eligible_for_scoped_review'}
    decision['mapping'] = store('pair-sources.json', {'sources': {'B': {'native': native}, 'A': {'native': {'path':'other'}}}})
    decision['first_call'] = store('independent-form.json', {'result': observed('tie', 'pass')})
    decision['second_call'] = store('reversed-form.json', {'result': observed('tie', 'pass')})
    store('comparison-verdict.json', decision)
    with pytest.raises(ValueError, match='visible improvement'):
        require_declared_comparison(tmp_path, native, read, bind)
    decision['first_call'] = store('independent-form.json', {'result': observed('B', 'pass')})
    decision['second_call'] = store('reversed-form.json', {'result': observed('A', 'pass')})
    store('comparison-verdict.json', decision)
    require_declared_comparison(tmp_path, native, read, bind)
    store('reversed-form.json', {'result': observed('tie', 'pass')})
    with pytest.raises(ValueError, match='evidence changed'):
        require_declared_comparison(tmp_path, native, read, bind)


def test_an_ear_can_be_missing_from_an_opposite_view_detail():
    from movie_factory.blind_form_review import require_region_coverage
    import pytest
    ear = (423, 279, 466, 318)
    with pytest.raises(ValueError):
        require_region_coverage('high-rear', (332, 191, 409, 273), 'high-rear', ear)
    require_region_coverage('high-rear', (390, 250, 487, 337), 'high-rear', ear)


def test_preferred_baseline_cannot_clear_a_shared_or_unobserved_ear_defect():
    from movie_factory.blind_form_review import regional_disposition
    data = {slot: dict(floor='pass', observation='coherent brow',
                       adjacent_effect='closed edges', regions={})
            for slot in ('A', 'B')}
    data.update(preference='A', deciding_evidence='full sequence', strongest_counterevidence='ear')
    assert regional_disposition(data, 'A', ('far_ear',)) == 'unverified'
    for slot in ('A','B'):
        data[slot]['regions']['far_ear'] = dict(floor='fail', observation='visible cloth prong')
    assert regional_disposition(data, 'A', ('far_ear',)) == 'hold'


def test_retaining_an_incumbent_requires_its_own_revealing_view():
    from movie_factory.blind_form_review import retained_form_floor
    good=dict(floor='pass', regions={'opposite_ear':dict(floor='pass',observation='Visible turn')})
    missing=dict(floor='pass', regions={})
    bad=dict(floor='pass', regions={'opposite_ear':dict(floor='fail',observation='Flap standing away')})
    assert retained_form_floor({'B':good},'B',{'A':missing},('opposite_ear',))=='unverified'
    assert retained_form_floor({'B':good},'B',{'A':bad},('opposite_ear',))=='hold'
    assert retained_form_floor({'B':good},'B',{'A':good},('opposite_ear',))=='pass'


def test_director_rejected_native_is_a_control_even_when_both_models_prefer_the_repair():
    from movie_factory.blind_form_review import require_rejected_region_control
    src = {'A': {'native':'new'}, 'B': {'native':'original'}}
    control = {'native':'original', 'region':'ear'}
    good = {'regions':{'ear':{'floor':'pass','observation':'Fits'}}}
    bad = {'regions':{'ear':{'floor':'fail','observation':'Unattached lower point'}}}
    first, second = {'A':good,'B':bad}, {'A':bad,'B':good}
    require_rejected_region_control(src, first, second, control)
    with pytest.raises(ValueError, match='known regional rejection'):
        require_rejected_region_control(src, first, {'A':good,'B':good}, control)
    with pytest.raises(ValueError, match='Unidentified'):
        require_rejected_region_control(src, first, second, {**control,'native':'other'})
