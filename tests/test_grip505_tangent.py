import numpy as np
from movie_factory.adapters.blender.nihang_grip_tangent505 import reference_field
from movie_factory.adapters.blender.nihang_grip_weld504 import angular_parameters

def test_bridge_normal_field_matches_both_actual_endpoint_directions():
 def ring(count,height,tilt):
  t=np.arange(count)/count*2*np.pi;p=np.c_[.03*np.cos(t),.02*np.sin(t),np.full(count,height)];n=np.c_[np.cos(t),np.sin(t),np.full(count,tilt)];n/=np.linalg.norm(n,axis=1)[:,None];return p,n
 a,na=ring(48,.012,.2);b,nb=ring(501,0.,-.1);z=dict(body=a,body_normals=na,hand=b,hand_normals=nb,wrist=np.zeros(3),axis=np.array([0.,0.,1.]));p,n=reference_field(z,angular_parameters)
 assert p.shape==n.shape==(933,3)
 assert np.allclose(n[:48],na) and np.allclose(n[-501:],nb)
 assert np.allclose(np.linalg.norm(n,axis=1),1)
