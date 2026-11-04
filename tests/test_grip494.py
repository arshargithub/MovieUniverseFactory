"""Closed recipe scope for the thumb-origin experiment; no artistic verdict."""
import pytest
from movie_factory.adapters.blender import nihang_grip_fk482 as grip
from movie_factory.adapters.blender import nihang_patch

def test_native_thumb_origin_has_fixed_closed_recipe():
    edit=dict(kind=grip.KIND,target='mounted leader',phase='native_thumb494')
    grip.validate(edit)
    nihang_patch.validate(dict(operation='nihang_patch',frame=276,width=432,height=768,samples=4,edits=[edit]))
    for extra in ({'parameters':[1,2,3]}, {'source':'other.blend'}, {'code':'print(1)'}):
        with pytest.raises(ValueError):grip.validate(dict(edit,**extra))

def test_existing_sources_and_guard_thresholds_are_not_relaxed():
    assert grip.SOURCE_SHA=='35780644604b2203a304851f51aea226afe25788fd24b2a0fe532094d7be8b34'
    assert grip.QUALITY_DEFINITION['shaft_penetration']==.003
    assert grip.QUALITY_DEFINITION['index_gap']==.006
    assert grip.DEFINITION['wrist_position']==1e-5
    for phase in ('inspect','static'):
        grip.validate(dict(kind=grip.KIND,target='mounted leader',phase=phase))

def test_native_thumb_opposition_does_not_inherit_wrist_limit():
    import numpy as np
    from movie_factory.adapters.blender.nihang_joint481 import project,bounded_lm
    target=np.array([18.7,0.,-64.6,20.,5.,10.]);lo=np.full(6,-85.);hi=-lo
    assert np.linalg.norm(project(target,lo,hi)[:3])<=28.00001
    np.testing.assert_allclose(project(target,lo,hi,norm_limit=85),target)
    result,_=bounded_lm(lambda p:(p-target)*.001,target,lo,hi,norm_limit=85)
    np.testing.assert_allclose(result,target)

def test_bent_thumb_above_its_root_is_not_an_erect_gesture():
    from movie_factory.adapters.blender.nihang_joint481 import thumb_gesture_veto
    curled=[[0,0,0],[0,.01,.02],[.015,.02,.03],[.035,.02,.03]]
    assert curled[-1][2]-curled[0][2]>.01 # Old height-only veto rejected this.
    assert thumb_gesture_veto(curled,[0,0,1])==0
    pointed=[[0,0,0],[0,0,.02],[0,0,.04],[0,0,.06]]
    assert thumb_gesture_veto(pointed,[0,0,1])>0

def test_distal_contact_cannot_be_satisfied_only_at_ip_joint():
    import numpy as np
    from movie_factory.adapters.blender.nihang_joint481 import terminal_thumb_pad
    from movie_factory.adapters.blender.nihang_grip479 import gap
    path=np.array([[0,0,-.02],[0,0,-.01],[0,0,0],[.04,0,0]])
    points=np.array([[0,0,0],[.001,0,0],[.002,0,0],[.03,0,0],[.035,0,0],[.04,0,0]])
    index=np.array([[0,0,0]])
    assert gap(points,index)==0
    assert gap(terminal_thumb_pad(points,path),index)>.006
    with pytest.raises(ValueError,match='DISTAL_REGION'):terminal_thumb_pad(points[:3],path)
    assert grip.QUALITY_DEFINITION['thumb_distal_pad_gap']==.006
