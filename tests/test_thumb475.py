import pytest,numpy as np
from movie_factory.adapters.blender import nihang_thumb475 as h,nihang_patch

def test_chunked_surface_gap_and_bone_overlap_control():
 assert h.point_segment([.02,.02,0],[0,0,0],[.04,0,0])==pytest.approx(.02)
 assert h.gap(np.array([[0.,0,0],[1,0,0]]),np.array([[0,.005,0]]))==pytest.approx(.005)
 assert h.QUALITY_DEFINITION['shaft_penetration']==.003
 assert h.QUALITY_DEFINITION['index_gap']==.006

@pytest.mark.parametrize('phase',['inspect','static'])
def test_thumb_only_closed_operation(phase):
 e=dict(kind=h.KIND,target='mounted leader',phase=phase);nihang_patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))
 for bad in [dict(e,phase='transfer'),dict(e,code='x'),dict(e,target='horse')]:
  with pytest.raises(ValueError):h.validate(bad)
