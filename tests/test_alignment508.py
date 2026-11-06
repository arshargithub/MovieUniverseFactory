import numpy as np
import pytest
from movie_factory.adapters.blender.nihang_alignment508 import rotation,elbow_solution
from movie_factory.adapters.blender import nihang_grip_fk482 as h

def test_elbow_preserves_both_lengths_and_selects_physical_support_branch():
    s=np.array([7.3126,-29.06,5.1988]);e=np.array([7.2858,-29.2467,4.9877]);w=np.array([7.0703,-29.0617,4.9446]);w2=np.array([7.06516,-29.02819,4.97637]);n=np.array([.88617,-.19291,-.42129]);e2=elbow_solution(s,e,w,w2,n)
    assert abs(np.linalg.norm(e2-s)-np.linalg.norm(e-s))<1e-9
    assert abs(np.linalg.norm(e2-w2)-np.linalg.norm(e-w))<1e-9
    assert e2[2]<w2[2] and np.linalg.norm(e2-e)>.1
    with pytest.raises(ValueError):elbow_solution(s,e,w,s+[0,0,2],n)

def test_rotation_is_proper_length_preserving_not_an_anisotropic_wrist_stretch():
    a=np.array([.7,-.6,.17]);b=np.array([.9,-.2,-.4]);r=rotation(a,b)
    assert np.allclose(r@r.T,np.eye(3)) and np.linalg.det(r)==pytest.approx(1)
    assert np.allclose(r@(a/np.linalg.norm(a)),b/np.linalg.norm(b))
    with pytest.raises(ValueError):rotation([1,0,0],[-1,0,0])

def test_alignment_recipe_does_not_accept_model_code_or_parameters():
    assert h.validate(dict(kind=h.KIND,target='mounted leader',phase='wrist_align508'))
    with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='wrist_align508',angle=0))
