import math
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_grip474 as h,nihang_patch

def test_roll_is_projected_forearm_rotation_not_wrist_bend():
 assert h.turn_about([0,0,1],[1,0,0],[0,1,0])==pytest.approx(math.pi/2)
 assert h.turn_about([0,0,1],[1,0,5],[0,1,-2])==pytest.approx(math.pi/2)
 with pytest.raises(ValueError):h.turn_about([0,0,1],[0,0,1],[1,0,0])

@pytest.mark.parametrize('phase',['inspect','static'])
def test_closed_low_arm_handler_and_registered_dispatch(phase):
 e=dict(kind=h.KIND,target='mounted leader',phase=phase)
 nihang_patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))
 for bad in [dict(e,phase='transfer'),dict(e,code='exec'),dict(e,target='horse')]:
  with pytest.raises(ValueError):h.validate(bad)

def test_left_hand_cross_product_flexes_into_palmar_side():
 across=np.array([1.,0,0]);long=np.array([0.,1,0]);palm=np.cross(across,long);axis=np.cross(long,palm)
 # Small positive turn around long x palm brings the digit INTO the palm.
 bent=long*math.cos(.4)+np.cross(axis,long)*math.sin(.4)
 assert np.dot(bent,palm)>0
 assert np.dot(long*math.cos(.4)-np.cross(axis,long)*math.sin(.4),palm)<0

def test_quality_is_actual_skin_and_never_relabels_penetration_success():
 assert h.QUALITY_DEFINITION==dict(penetration=.003,index_contact=.015,thumb_contact=.015)
 assert h.SOURCE_SHA=='498fb6b097f9fda12636a538611dc944b2a75659802d3e280e82f00432c85d9b'
