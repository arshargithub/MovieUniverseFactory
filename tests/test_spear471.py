import math
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_spear471 as h,nihang_patch,nihang_hand433


def test_drop_is_stretched_but_hoist_source_clock_is_not():
 assert h.sample_time(276)==289 and h.sample_time(303)==303
 assert h.sample_time(289)==pytest.approx(289+13*14/27)
 for f in [252,275,304,314,324,391]:assert h.sample_time(f)==f


def test_forward_goal_retracts_instead_of_reaching_to_old_plant():
 vals=[h.forward_goal(f,.239,.432) for f in range(277,304)]
 assert all(b<=a for a,b in zip(vals,vals[1:]))
 assert h.forward_goal(303,.239,.432)==0
 assert h.forward_goal(307,.239,.432)==0
 assert h.forward_goal(324,.239,.432)==.432


def test_actual_old_forward_shape_is_negative_not_protected():
 sh=[.19663,-.03586,1.51792];el=[.21534,-.21588,1.30023];wr=[.25046,-.46833,1.16772]
 assert h.forward_ratio(sh,el,wr)>.7
 assert h.forward_ratio([0,0,0],[.2,0,-.25],[.4,0,-.4])==0


def test_side_rotation_preserves_articulated_shape_and_removes_forward_component():
 v=np.array([.054,-.432,0.]);a=h.side_angle(v,[0,-1,0],[1,0,0],0)
 r=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
 new=r@v
 assert new[1]==pytest.approx(0,abs=1e-12) and new[0]>0
 assert np.linalg.norm(new)==pytest.approx(np.linalg.norm(v))
 p=np.array([.03,-.2,-.1]);q=np.array([.01,-.1,-.2])
 assert np.dot(r@p,r@q)==pytest.approx(np.dot(p,q))


@pytest.mark.parametrize('phase',['inspect','drop'])
def test_closed_payload_and_registered_handler(phase):
 e=dict(kind=h.KIND,target='mounted leader',phase=phase)
 nihang_patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))
 for key,value in [('phase','arbitrary'),('target','other'),('code','exec')]:
  with pytest.raises(ValueError):h.validate(dict(e,**{key:value}))


def test_left_clearance_addition_preserves_default_right_and_rejects_unknown():
 import inspect
 assert inspect.signature(nihang_hand433.horse_clearance454).parameters['side'].default=='R'
 with pytest.raises(ValueError,match='SIDE'):nihang_hand433.horse_clearance454(None,None,side='X')
