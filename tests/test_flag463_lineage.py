"""Source contract only; neither cache art nor solver quality is certified."""
import pytest
from movie_factory.adapters.blender import nihang_flag457 as h,nihang_arms463 as arms

def test_original455_source_stays_valid():
    assert h.source_valid({'lift457_phase':'transfer'},{'pole_matrix_sha256':h.OLD},{'flag363':1},True)
    assert not h.source_valid({'lift457_phase':'transfer'},{'pole_matrix_sha256':h.OLD},{'flag363':1,'flag457_refreshed':1},True)


def current():
    return ({'lift457_phase':'transfer','arms463_phase':'transfer','arms463_source':arms.SOURCE_SHA}, {'pole_matrix_sha256':h.OLD463},{'flag363':1,'flag457_refreshed':1})


def test_exact392_cache_and_qualified463_lineage_only():
    r,p,s=current();assert h.SOURCE463_SHA==arms.SOURCE_SHA
    assert h.source_valid(r,p,s,True)


@pytest.mark.parametrize('change',['phase','lineage','cache','repeat','flag','present','old_marker'])
def test_partial_or_wrong_lineage_cannot_refresh(change):
    r,p,s=current();present=True
    if change=='phase':r['arms463_phase']='hoist'
    elif change=='lineage':r['arms463_source']='wrong'
    elif change=='cache':p['pole_matrix_sha256']='other'
    elif change=='repeat':s['flag463_refreshed']=1
    elif change=='flag':s['flag363']=0
    elif change=='present':present=False
    else:s['flag457_refreshed']=0
    assert not h.source_valid(r,p,s,present)
