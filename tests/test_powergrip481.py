import numpy as np,pytest
from movie_factory.adapters.blender import nihang_powergrip481 as h

def test_proximal_length_closes_around_rod_instead_of_long_axial_drop():
 root=[-.045,0,.2];L=[.035,.030,.024];p=h.wrap_chain(root,[0,0,0],[0,0,1],.028,L,1,-1)
 np.testing.assert_allclose(np.linalg.norm(np.diff(p,axis=0),axis=1),L,atol=1e-9)
 np.testing.assert_allclose(np.linalg.norm(p[1:,:2],axis=1),.028,atol=1e-9)
 assert abs(p[1,2]-p[0,2])<.010
 assert h.curl_score(p,[0,0,1])>.5
 assert h.curl_score(p,[0,0,-1])<-.5
 for bad in [0,.001]:
  with pytest.raises(ValueError):h.wrap_chain(root,[0,0,0],[0,0,1],bad,L,1,-1)

def test_closed_scope_and_stricter_actual_distal_pad_contact():
 for phase in ['inspect','static']:
  e=dict(kind=h.KIND,target='mounted leader',phase=phase);h.validate(e)
  with pytest.raises(ValueError):h.validate(dict(e,phase='hoist'))
  with pytest.raises(ValueError):h.validate(dict(e,code='anything'))
 assert h.QUALITY_DEFINITION['distal_pad_gap']==.004
 assert h.DEFINITION['frozen']==1e-5
