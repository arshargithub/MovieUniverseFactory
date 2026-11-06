import numpy as np,pytest
from movie_factory.adapters.blender.nihang_grip_join503 import band_weights

def test_wrist_band_cannot_move_far_body_or_excluded_fist():
    p=np.array([[0,0,.01],[0,0,.03],[0,0,.045],[0,0,.1],[.2,0,.01],[0,0,-.03],[0,0,.005]])
    w=band_weights(p,np.zeros(3),[0,0,1],.02,[6])
    assert w[0]==1 and 0<w[1]<1 and np.array_equal(w[2:],[0,0,0,0,0])

def test_invalid_boundary_rejected():
    with pytest.raises(ValueError):band_weights([[0,0,0]],[0,0,0],[0,0,1],.12,[])


def test_closed_join_phase_rejects_runtime_controls():
    from movie_factory.adapters.blender.nihang_grip_fk482 import validate,KIND
    e=dict(kind=KIND,target='mounted leader',phase='join503')
    assert validate(e)==e
    with pytest.raises(ValueError):validate(dict(e,code='anything'))
