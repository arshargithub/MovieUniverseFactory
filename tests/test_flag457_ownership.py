import pytest
from movie_factory.adapters.blender.nihang_flag457 import tie_names


def ties(suffix=''):
    return [dict(name=f'363 pole tie {i}{suffix}', type='CURVE',
                 parent='LEADER spear world contact owner') for i in range(3)]


@pytest.mark.parametrize('suffix', ['', '.001', '.002'])
def test_resolves_original_and_rebuilt_owned_ties(suffix):
    # The actual 455 solver receipt records the .001 names, not the originals.
    rows=ties(suffix)
    assert tie_names(rows[::-1])==[r['name'] for r in rows]


@pytest.mark.parametrize('change', ['missing', 'duplicate', 'parent', 'type', 'name'])
def test_rejects_ambiguous_or_unowned_ties(change):
    rows=ties('.001')
    if change=='missing':rows.pop()
    elif change=='duplicate':rows.append(ties()[0])
    elif change=='parent':rows[0]['parent']='unrelated pole'
    elif change=='type':rows[0]['type']='MESH'
    else:rows[0]['name']='363 pole tie arbitrary'
    with pytest.raises(ValueError):tie_names(rows)
