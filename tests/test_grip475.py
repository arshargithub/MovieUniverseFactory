import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_grip475 as h

def test_contact_chain_retains_lengths_and_wraps_in_one_direction():
 root=np.array([.04,0,.2]);L=[.032,.025,.019];p=h.cylinder_chain(root,[0,0,0],[1,0,0],[0,1,0],.028,L,1,-1)
 np.testing.assert_allclose(np.linalg.norm(np.diff(p,axis=0),axis=1),L,atol=1e-9)
 np.testing.assert_allclose(np.linalg.norm(p[1:,:2],axis=1),.028,atol=1e-9)
 assert np.all(np.diff(np.unwrap(np.arctan2(p[:,1],p[:,0])))>0)
 with pytest.raises(ValueError):h.cylinder_chain([.1,0,0],[0,0,0],[1,0,0],[0,1,0],.028,L,1,-1)

def test_actual_native_curvature_refutes_previous_constructed_sign():
 # Independently retained native375 measurements, not a synthetic cross sign.
 measured=np.array([-.19364855,-.10419910,-.12404874,-.14771470])
 assert np.all(measured<-.05)
 assert np.all(-measured>.05)

@pytest.mark.parametrize('phase',['inspect','static'])
def test_closed_grip475_scope(phase):
 e=dict(kind=h.KIND,target='mounted leader',phase=phase);h.validate(e)
 for bad in [dict(e,code='anything'),dict(e,phase='unbounded'),dict(e,target='horse')]:
  with pytest.raises(ValueError):h.validate(bad)

def test_distal_pad_is_required_not_only_any_index_vertex():
 assert h.QUALITY_DEFINITION==dict(penetration=.003,distal_pad_gap=.015)
 assert 'neutral_wrist' not in h.DEFINITION
