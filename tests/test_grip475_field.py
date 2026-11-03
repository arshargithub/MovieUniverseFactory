import numpy as np,pytest
from movie_factory.adapters.blender import nihang_grip475_field as h,nihang_patch

def test_elbow_support_retains_lengths_and_degenerate_extension():
 s=np.array([0.,0,0]);e=np.array([.2,.2,0]);w=np.array([.4,0,0]);nw=w+[0,0,.02];p=h.elbow_support(s,e,w,nw,[0,0,-1]);assert np.linalg.norm(p-s)==pytest.approx(np.linalg.norm(e-s));assert np.linalg.norm(p-nw)==pytest.approx(np.linalg.norm(e-w));p=h.elbow_support([0,0,0],[.3,0,0],[.6,0,0],[.6,0,0],[0,0,-1]);np.testing.assert_allclose(p,[.3,0,0],atol=1e-8)
 with pytest.raises(ValueError):h.elbow_support(s,e,w,[2,0,0],[0,0,1])

def test_twist_minimizer_does_not_demand_fixed_elbow_angle():
 A=np.eye(3);B=np.array([[0.,-1,0],[1,0,0],[0,0,1]]);assert h.twist_angle(A,B,[0,0,1])==pytest.approx(np.pi/2)

@pytest.mark.parametrize('phase',['inspect','transfer'])
def test_closed_field_scope(phase):
 e=dict(kind=h.KIND,target='mounted leader',phase=phase);nihang_patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))
 for bad in [dict(e,code='anything'),dict(e,phase='static'),dict(e,target='horse')]:
  with pytest.raises(ValueError):h.validate(bad)
