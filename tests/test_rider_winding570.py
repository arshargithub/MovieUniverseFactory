import numpy as np
import pytest
from movie_factory.adapters.blender import sikh_rider_loft as loft
from movie_factory.adapters.blender import sikh_rider_winding570 as winding


def test_registered_winding_is_one_strip_with_a_bounded_uv_chart():
    theta = np.arange(winding.COLUMNS)*2*np.pi/winding.COLUMNS
    level = np.linspace(0,1,winding.ROWS)[:,None]
    radius = 1-.9*level
    grid = np.stack((radius*np.cos(theta),radius*np.sin(theta),np.broadcast_to(level,(winding.ROWS,winding.COLUMNS))),axis=-1)
    vertices,faces,uv = winding.winding(grid, np.zeros(winding.COLUMNS))
    assert np.isfinite(vertices).all() and faces.min()>=0 and faces.max()<len(vertices)
    assert np.all((uv>=0)&(uv<=1)) and uv[:,0].max()<.8
    # Neighbouring revolutions stay connected through the original strip
    # vertices; separate stacked rings would split the face graph here.
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    used,ix=np.unique(faces,return_inverse=True)
    ix=ix.reshape(faces.shape);edges=np.roll(ix,-1,axis=1)
    graph=coo_matrix((np.ones(ix.size),(ix.ravel(),edges.ravel())),shape=(len(used),len(used)))
    assert connected_components(graph,directed=False,return_labels=False)==1


def test_registered_operation_rejects_unreviewed_variants():
    recipe=dict(operation='nihang_patch',frame=310,width=768,height=768,samples=16,edits=[loft.WINDING_EDIT])
    loft.validate(recipe)
    with pytest.raises(ValueError,match='RIDER_LOFT_RECIPE'):
        loft.validate(dict(recipe,edits=[dict(loft.WINDING_EDIT,phase='freeform')]))
