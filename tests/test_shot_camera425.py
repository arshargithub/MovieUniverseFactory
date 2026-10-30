import pytest
from movie_factory.adapters.blender.nihang_control import validate
from movie_factory.adapters.blender import shot_camera425 as cam

def recipe(frame=333):
 return dict(operation='nihang_frames',frame=frame,frames=[frame],width=720,height=1280,samples=16,view='shot425_leader')

@pytest.mark.parametrize('frame',[294,313,333,339,342,367])
def test_named_camera_frame(frame):
 assert validate(recipe(frame))['frame']==frame

@pytest.mark.parametrize('frame',[84,293,368,441])
def test_no_scope_expansion(frame):
 with pytest.raises(ValueError):validate(recipe(frame))

def test_single_closed_profile():
 x=cam.case();assert set(x['profiles'])=={'shot425_leader'};assert x['profiles']['shot425_leader']['tracking']=='world'

def test_lower_camera_requires_named_save():
 q=recipe();q.pop('frames');q['operation']='nihang_save';assert validate(q)['frame']==333
