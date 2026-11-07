import copy,json
from pathlib import Path
import pytest
from movie_factory.qualification_support517 import frame_clock,orthographic_witness,plan_pointer

def test_slow_reference_derivative_cannot_be_used_as_original_elapsed_time():
    mapping=[dict(index=n,frame=450+n//3) for n in range(12)]
    assert not frame_clock(mapping,30,30)['full_speed_clock_usable']
    assert frame_clock([dict(index=n,frame=450+n) for n in range(12)],30,30)['full_speed_clock_usable']
    with pytest.raises(ValueError,match='CLOCK_ORDER'):
        frame_clock([dict(index=n,frame=450+n%4) for n in range(12)],30,30)

def test_declared_slow_motion_still_does_not_qualify_full_speed():
    assert not frame_clock([dict(index=n,frame=n) for n in range(5)],30,30,playback_rate=.5)['full_speed_clock_usable']
    with pytest.raises(ValueError,match='CLOCK_INPUT'):frame_clock([dict(index=0,frame=450)],30,30)

@pytest.mark.parametrize('fault',[None,'horizontal_flip','depth','rays'])
def test_independent_projection_rejects_axis_depth_and_ray_errors(fault):
    cam=dict(type='ORTHO',width=512,height=512,pixel_aspect=[1.,1.],shift_x=0.,shift_y=0.,
        world=[[1.,0.,0.,0.],[0.,1.,0.,0.],[0.,0.,1.,0.],[0.,0.,0.,1.]],ortho_scale=2.)
    points=[[.5,.25,-2.],[-.5,.5,-3.]];projected=[[.75,.625,2.],[.25,.75,3.]];rays=[[0.,0.,-1.],[0.,0.,-1.]]
    if fault=='horizontal_flip':projected[0][0]=.25
    if fault=='depth':projected[0][2]=2.01
    if fault=='rays':rays[0]=[.001,0.,-.9999995]
    assert orthographic_witness(cam,points,projected,rays)['status']==('FAIL' if fault else 'PASS')

def test_fresh_but_obsolete_narrative_cannot_override_current_pointer():
    text='Current status (canonical pointer): RELEASE_01_STATUS.json\nHistorical focus511: no calls.'
    assert plan_pointer(text)
    with pytest.raises(ValueError,match='AMBIGUOUS_OLD_CURRENT'):plan_pointer(text.replace('Historical focus','Current focus'))
    with pytest.raises(ValueError,match='AMBIGUOUS_OLD_CURRENT'):plan_pointer(text+'\n**Current focus, exchange139:** obsolete advice')
