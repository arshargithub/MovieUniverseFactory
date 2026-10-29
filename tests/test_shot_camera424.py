import copy
import pytest
from movie_factory.adapters.blender import nihang_control as control
from movie_factory.adapters.blender import shot_camera424 as camera

def recipe(view,frames):
    return dict(operation='nihang_frames',frame=frames[0],frames=frames,view=view,width=432,height=768,samples=8)

@pytest.mark.parametrize('view,frames', [('shot424_approach',[84,96,108]),('shot424_bridge',[276,283,293]),('shot424_leader',[294,333,339,367])])
def test_coverage_windows_are_explicit(view,frames):
    assert control.validate(recipe(view,frames))['view']==view

@pytest.mark.parametrize('view,frames',[('shot424_approach',[83]),('shot424_approach',[109]),('shot424_bridge',[294]),('shot424_leader',[293]),('production',[96])])
def test_new_coverage_does_not_expand_other_views(view,frames):
    with pytest.raises(ValueError):control.validate(recipe(view,frames))

def test_source_save_outside_legacy_range_requires_named_coverage():
    good=dict(operation='nihang_save',frame=96,view='shot424_approach',width=64,height=64,samples=1)
    assert control.validate(good)==good
    bad=copy.deepcopy(good);bad.pop('view')
    with pytest.raises(ValueError):control.validate(bad)

def test_case_is_closed_numeric_schema():
    data=camera.case()
    assert set(data['profiles'])==camera.VIEWS
    assert data['profiles']['shot424_leader']['tracking']=='world'

def test_no_duplicate_or_unselected_frame():
    r=recipe('shot424_approach',[96,96])
    with pytest.raises(ValueError):control.validate(r)
    r=recipe('shot424_approach',[84,108]);r['frame']=96
    with pytest.raises(ValueError):control.validate(r)
