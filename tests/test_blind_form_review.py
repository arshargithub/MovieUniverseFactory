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
