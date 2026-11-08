"""Geometry controls, not visual anatomy acceptance."""
import numpy as np
import pytest
from movie_factory.adapters.blender.wrist528_math import bend,outside_interface,pose_roundoff_limit


def cloud():
    # Proximal cap at x=0, distal fist at negative x. Small enough radial
    # section that this particular bend is demonstrably orientation preserving.
    rng=np.random.default_rng(528)
    return np.column_stack([rng.uniform(-.10,0,200),rng.uniform(-.008,.008,200),rng.uniform(-.008,.008,200)])


def test_distal_fist_is_exact_and_zero_bend_is_identity():
    v=cloud();out,r=bend(v,[0,0,0],[1,0,0],[0,0,1],angle_degrees=40)
    protected=v[:,0]<=-.055
    assert np.array_equal(out[protected],v[protected])
    assert r['protected_max_displacement_m']==0 and r['minimum_jacobian']>0
    assert np.array_equal(bend(v,[0,0,0],[1,0,0],[0,0,1],angle_degrees=0)[0],v)


def test_c1_connection_to_protected_region():
    v=np.array([[-.055-1e-6,.004,.003],[-.055,.004,.003],[-.055+1e-6,.004,.003]])
    out,_=bend(v,[0,0,0],[1,0,0],[0,0,1],angle_degrees=40)
    assert np.max(abs((out[2]-out[1])/1e-6-(out[1]-out[0])/1e-6))<.001


def test_numeric_jacobian_stays_positive():
    v=cloud();epsilon=1e-7;J=np.empty((len(v),3,3))
    for j in range(3):
        d=np.zeros(3);d[j]=epsilon
        J[:,:,j]=(bend(v+d,[0,0,0],[1,0,0],[0,0,1],angle_degrees=40)[0]-bend(v-d,[0,0,0],[1,0,0],[0,0,1],angle_degrees=40)[0])/(2*epsilon)
    assert np.linalg.det(J).min()>.7


def test_large_section_that_would_fold_is_rejected():
    with pytest.raises(ValueError,match='BEND_FOLD'):
        bend(np.array([[0,0,.10],[-.1,0,0]]),[0,0,0],[1,0,0],[0,0,1],angle_degrees=40)


def test_blast_radius_includes_forearm_but_excludes_adjacent_body():
    points=np.array([[0,0,.25],[.06,0,.25],[.12,0,.25],[0,.3,.25],[0,0,.6]])
    outside=outside_interface(points,[0,0,0],[0,0,.3],[0,0,0])
    assert outside.tolist()==[False,False,True,True,True]


def test_world_scale_roundoff_accepts_ulp_but_rejects_observed_cross_hand_shift():
    limit=pose_roundoff_limit([[7.53,-28.28,4.84]])
    assert 1.9073486328125e-6<limit<1e-5
    assert .00016863594>limit*20
    assert pose_roundoff_limit([[1,1,1]])==1e-6
    with pytest.raises(ValueError,match='ROUNDOFF_SCALE'):pose_roundoff_limit([[1000,0,0]])
