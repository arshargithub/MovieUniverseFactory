import numpy as np,pytest
from movie_factory.adapters.blender import nihang_grip_fk482 as h,nihang_patch

def test_short_pinky_can_reach_without_forcing_every_joint_on_a_circle():
 L=[.025,.018,.023];p,fit=h.finger_fk_fit([.05,0,.2],[0,0,0],[0,0,1],.018,L,[0,-1,0],[0,0,-1],[-1,0,0],[.007,.006,.006])
 np.testing.assert_allclose(np.linalg.norm(np.diff(p,axis=0),axis=1),L,atol=1e-9)
 assert h.curl_score(p,[0,0,-1])>.9
 a,b,c=fit['angles'];assert .4*b<=c<=.9*b and .4*b<=a<=1.6*b
 assert max(fit['capsule_penetration'])<.003
 assert fit['pad_prediction']<.004

def test_thumb_route_does_not_take_the_shortcut_through_the_pole():
 p=np.array([[.04,-.02,.16],[.025,-.025,.155],[.015,-.026,.155],[.0,-.025,.155]])
 routes=h.exterior_thumb_routes([.055,.01,.2],[0,0,0],[0,0,1],[.036,.042,.032],p,.018)
 assert routes
 _,q,fit=routes[0];np.testing.assert_allclose(np.linalg.norm(np.diff(q,axis=0),axis=1),[.036,.042,.032],atol=1e-9)
 assert max(fit['capsule_penetration'])<.003
 assert min(float(h.segment_radius(a,b,[0,0,0],[0,0,1])) for a,b in zip(q[:-1],q[1:]))>.023
 # Known rejected437thumb chord passes through the18mmshaft.
 assert h.segment_radius([.024,-.008,0],[-.013,.009,0],[0,0,0],[0,0,1])<.018

def test_payload_remains_grip_only():
 assert h.DEFINITION['wrist_position']==1e-5
 assert h.DEFINITION['wrist_rotation']==1.4  #448canonical pose; actual wrist deviation and source-form use are separately guarded.
 assert h.ANCHOR==276 and h.QUALITY_DEFINITION['wrist_bend']==.65
 assert h.QUALITY_DEFINITION['shaft_penetration']==.003
 assert h.QUALITY_DEFINITION['finger_surface_gap']==.004
 assert 'distal_pad_gap' not in h.QUALITY_DEFINITION  #447: tips can fold past shaft; all-skin collision stays hard.
 for phase in ['inspect','static']:
  e=dict(kind=h.KIND,target='mounted leader',phase=phase);h.validate(e)
  nihang_patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))
  with pytest.raises(ValueError):h.validate(dict(e,phase='hoist'))
  with pytest.raises(ValueError):h.validate(dict(e,code='anything'))


def test_fixed_ring_trial_preserves_lengths_and_native_curl():
 p=h.finger_path_fixed([.04,0,.2],[.04,.03,.02],[0,-1,0],[0,0,-1],[-1,0,0],[20,50,45],8)
 np.testing.assert_allclose(np.linalg.norm(np.diff(p,axis=0),axis=1),[.04,.03,.02],atol=1e-10)
 assert np.isfinite(p).all()


def test_splay_cannot_supply_the_flexion_plane():
 # Anatomical palmar flexion is perpendicular to finger-long and palm-normal.
 a=np.array([1.,0.,0.]);palm=np.array([0.,0.,1.]);n=np.cross(a,palm)
 bent=h.rotate(a,n,[np.radians(35)])[0]
 assert bent@palm>0 and abs(n@a)<1e-10 and abs(n@palm)<1e-10


def test_closed_posture_control_is_explicit_and_does_not_claim_contact():
 p,fit=h.finger_fk_fit([.05,0,.2],[0,0,0],[0,0,1],.018,[.04,.03,.02],[0,-1,0],[0,0,-1],[-1,0,0],[.007,.006,.006],closed_control=True)
 assert fit['angles']==[55,85,45]
 np.testing.assert_allclose(np.linalg.norm(np.diff(p,axis=0),axis=1),[.04,.03,.02],atol=1e-10)
