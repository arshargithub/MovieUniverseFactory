import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_spear469 as h,nihang_patch


def test_opening_returns_to_original_plant_and_later_action():
    for f in [252,303,310,391]:
        assert h.weight(f)==0
        assert h.carry_point([0,0,0],[.2,-.5,-.4],[.2,-.3,.03],f)==pytest.approx([.2,-.5,-.4])
    for f in [276,280,289]:assert h.weight(f)==1
    assert h.weight(296)>h.weight(300)>h.weight(302)>0


def test_carry_does_not_repeat_existing_forward_reach():
    sh=[0,0,1];wr=[.2,-.6,.7];compact=[.2,-.3,.03]
    a=h.carry_point(sh,wr,compact,296)
    assert a[1]>wr[1] and a[2]>wr[2]
    for f in [252,276,289,303]:
        left=(h.weight(f)-h.weight(f-.001))/.001
        right=(h.weight(f+.001)-h.weight(f))/.001
        assert abs(left-right)<1e-5


@pytest.mark.parametrize('phase',['inspect','carry'])
def test_handler_is_closed_and_registered(phase):
    e=dict(kind=h.KIND,target='mounted leader',phase=phase)
    nihang_patch.validate(dict(operation='nihang_patch',frame=296,width=432,height=768,samples=4,edits=[e]))
    for k,v in [('phase','arbitrary'),('variant','free'),('target','other'),('code','exec')]:
        with pytest.raises(ValueError):h.validate(dict(e,**{k:v}))


def test_no_generic_angle_target_in_carry():
    p=h.carry_point([0,0,0],[.2,-.6,-.3],[.1,-.2,.1],296)
    assert np.isfinite(p).all()
    assert 'angle' not in h.carry_point.__code__.co_varnames


def test_source_carry_seed_is_not_treated_as_accepted_target():
    v=h.compact_vector([.295,-.368,.037])
    assert v==pytest.approx([.1475,-.2392,-.163])
    assert v[0]<.295 and abs(v[1])<.368 and v[2]<0
