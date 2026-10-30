import numpy as np
import pytest
from movie_factory.adapters.blender.tail_response426 import response, frames


def core(n=60):
    a=np.zeros((n,6,3));a[:,:,2]=2-np.arange(6)[None]*.09
    return a


def test_static_tail_preserves_dock_and_hangs_below_it():
    a=core();p=response(a)
    assert np.array_equal(p[:,:6],a)
    assert np.max(abs(np.linalg.norm(np.diff(p[:,5:],axis=1),axis=2)-.058))<.001
    assert np.all(p[:,-1,2]<a[:,-1,2]-.55)


def test_root_driven_tail_lags_without_length_or_attachment_drift():
    a=core();a[15:30,:,0]=np.linspace(0,.2,15)[:,None];a[30:,:,0]=.2
    p=response(a)
    assert np.array_equal(p[:,:6],a)
    assert p[20,-1,0]<a[20,-1,0]-.01
    assert np.max(abs(np.linalg.norm(np.diff(p[:,5:],axis=1),axis=2)-.058))<.0012
    assert np.isfinite(p).all()
    side,norm=frames(p[20]);assert np.allclose((side*norm).sum(1),0)


@pytest.mark.parametrize('a',[np.zeros((1,6,3)),np.zeros((20,5,3)),np.full((10,6,3),np.nan)])
def test_invalid_inputs_fail(a):
    with pytest.raises(ValueError):response(a)
