"""Enclosure controls reject the actual exterior-tangent failure; no art oracle."""
import numpy as np
import pytest
from movie_factory.adapters.blender.nihang_joint481 import enclosure_margins
from movie_factory.adapters.blender import nihang_control as camera,nihang_grip_fk482 as grip

def test_contact_at_one_side_does_not_prove_enclosure():
    # Retained459index bones and fitted shaft centre, projected in world XY.
    p=np.array([[6.98718,-28.98734,5.00139],[6.99121,-28.95722,5.00291],[7.01507,-28.95611,4.98975],[7.03347,-28.97763,4.97711]])
    assert enclosure_margins(p,[7.04916,-28.988,5.456],[0,0,1]).min()<-.010

def test_enclosure_is_orientation_and_translation_invariant():
    p=np.array([[-.03,-.03,0],[.03,-.03,0],[.03,.03,0],[-.03,.03,0]])
    np.testing.assert_allclose(enclosure_margins(p,[0,0,0],[0,0,1]),.03)
    np.testing.assert_allclose(enclosure_margins(p[::-1]+5,[5,5,5],[0,0,-1]),.03)
    with pytest.raises(ValueError,match='DEGENERATE'):enclosure_margins(np.zeros((4,3)),[0,0,0],[0,0,1])

def test_new_enclosure_phase_does_not_accept_arbitrary_pose_payloads():
    e=dict(kind=grip.KIND,target='mounted leader',phase='enclosing495');grip.validate(e)
    with pytest.raises(ValueError):grip.validate(dict(e,angles=[0,0,0]))
    assert grip.QUALITY_DEFINITION['shaft_penetration']==.003
    assert grip.QUALITY_DEFINITION['enclosure_deficit']==0

def test_shot_sightline_views_are_static_and_closed():
    for v in camera.GRIP495_VIEWS:
        q=dict(operation='nihang_frames',frame=276,frames=[276],view=v,width=768,height=1000,samples=16)
        camera.validate(q);camera.source_form_use(276,q)
        with pytest.raises(ValueError):camera.validate(dict(q,frame=333,frames=[333]))
        with pytest.raises(ValueError):camera.source_form_use(276,dict(q,view='production'))

@pytest.mark.parametrize("radius",[.010,.012,.018])
def test_closed_shaft_fit_changes_radius_not_length_or_axis(radius):
    from movie_factory.adapters.blender.nihang_grip_fk482 import shaft_radial_fit
    a=np.array([1.,2.,3.]);a/=np.linalg.norm(a);x=np.cross(a,[1.,0,0]);x/=np.linalg.norm(x);y=np.cross(a,x);c=np.array([7.,-29.,5.])
    pts=np.array([c+a*z+.018*(np.cos(t)*x+np.sin(t)*y) for z in [-1.,1.] for t in np.linspace(0,2*np.pi,24,endpoint=False)])
    p=shaft_radial_fit(pts,c,a,radius);d=p-c;rad=d-np.outer(d@a,a)
    assert np.allclose(d@a,(pts-c)@a)
    assert np.allclose(np.linalg.norm(rad,axis=1),radius)
    assert np.allclose(p.mean(0),c)

def test_native_curve_shaft_uses_bevel_not_mesh_vertices():
    from types import SimpleNamespace
    from copy import deepcopy
    from movie_factory.adapters.blender.nihang_grip_fk482 import resize_curve_shaft
    class Curve:
        bevel_depth=.018
        splines=[[-1.,1.]]
        def copy(self):return deepcopy(self)
    source=Curve();shaft=SimpleNamespace(type='CURVE',data=source)
    resize_curve_shaft(shaft,.018,.012)
    assert shaft.data is not source
    assert shaft.data.bevel_depth==.012 and source.bevel_depth==.018
    assert shaft.data.splines==source.splines


def test_native_spread_is_not_zero_adduction():
    from movie_factory.adapters.blender.nihang_joint481 import native_adduction_degrees
    a=np.radians(17.);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    assert native_adduction_degrees(R,[0,1,0])==pytest.approx(-17.)
    assert native_adduction_degrees(np.eye(3),[0,1,0])==pytest.approx(0.)
    with pytest.raises(ValueError,match='AXIS'):native_adduction_degrees(np.eye(3),[0,0,1])


def test_thumb_nail_side_cannot_satisfy_palmar_contact():
    from movie_factory.adapters.blender.nihang_joint481 import terminal_thumb_pad
    from movie_factory.adapters.blender.nihang_grip479 import gap
    path=np.array([[0,0,0],[0,0,0],[0,0,0],[.04,0,0]])
    points=np.array([[x,y,0] for x in [.03,.035,.04] for y in [-.008,.008]])
    target=np.array([[.035,.008,0]])
    assert gap(terminal_thumb_pad(points,path),target)==0
    assert gap(terminal_thumb_pad(points,path,[0,-1,0]),target)>.006
