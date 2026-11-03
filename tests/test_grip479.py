import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_grip479 as h,nihang_patch,nihang_control

def test_orientation_is_not_a_thumbs_up_gesture():
 a=[0,0,1];r=np.zeros(3);i=[0,0,.02];p=[0,0,-.03]
 assert h.orientation_veto([.03,0,-.04],r,a,i,p)==dict(erect_thumb=0,index_below_pinky=0)
 assert h.orientation_veto([.01,0,.042],r,a,i,p)['erect_thumb']==pytest.approx(.032)
 assert h.orientation_veto([.03,0,-.04],r,a,p,i)['index_below_pinky']>0

def test_closed_scope_and_context_cameras():
 for phase in ['inspect','static']:
  e=dict(kind=h.KIND,target='mounted leader',phase=phase)
  nihang_patch.validate(dict(operation='nihang_patch',frame=303,width=768,height=768,samples=4,edits=[e]))
  for bad in [dict(e,code='anything'),dict(e,target='horse'),dict(e,phase='hoist')]:
   with pytest.raises(ValueError):h.validate(bad)
 for view in ['grip479_front','grip479_reverse','grip479_top']:
  r=dict(operation='nihang_frames',frame=303,frames=[276,303,333],width=768,height=768,samples=8,view=view)
  nihang_control.validate(r)
  with pytest.raises(ValueError):nihang_control.validate(dict(r,frame=310))
 assert 'thumb_down' not in h.QUALITY_DEFINITION
 assert h.DEFINITION['frozen']==1e-5
 assert h.SOURCE_SHA=='b62dde8feba70515ba44021e994a594138447a410f5b26a5d693eec54d12fd64'
