import numpy as np,pytest
from movie_factory.adapters.blender import nihang_thumb477 as h,nihang_patch

def test_target_is_toward_spearhead_with_contact_radius_in_its_own_frame():
 for axis in ([0.,0,1],[0,1.,0],[1.,2,3]):
  axis=np.array(axis);axis/=np.linalg.norm(axis);root=np.array([.13,.2,.3]);centre=np.array([0.,0.,0.]);p,rad=h.thumb_target(root,centre,axis,.018,.022,.032);assert (p-root)@axis==pytest.approx(.032);d=p-centre;assert np.linalg.norm(d-axis*(d@axis))==pytest.approx(.04);assert abs(rad@axis)<1e-8
 with pytest.raises(ValueError):h.thumb_target([0,0,.2],[0,0,0],[0,0,1],.018,.022,.03)

def test_payload_and_anatomical_direction_veto_stay_closed():
 for phase in ['inspect','static']:
  e=dict(kind=h.KIND,target='mounted leader',phase=phase);nihang_patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))
  for bad in [dict(e,code='anything'),dict(e,target='horse'),dict(e,phase='transfer')]:
   with pytest.raises(ValueError):h.validate(bad)
 assert h.QUALITY_DEFINITION==dict(shaft_penetration=.003,shaft_pad_gap=.008,thumb_down=0,bone_overlap=0)
