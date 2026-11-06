import numpy as np,pytest
from movie_factory.adapters.blender import nihang_grip_donor502 as d,nihang_grip_fk482 as h

def test_inert_parser_rejects_bad_indices_and_nonfinite_geometry():
 for text in ['v nan 0 0\nv 0 0 0\nv 1 0 0\nf 1 2 3','v 0 0 0\nf 1 2 900']:
  with pytest.raises(ValueError):d.parse_obj(text)

def test_right_hand_frame_mirrors_and_keeps_wrist_on_exact_axis_relationship():
 a=np.array([0.,0.,1.]);ws=np.array([100.,0.,0.]);p=np.zeros(3);wt=np.array([0.,.1,5.]);ct=np.array([0.,0.,5.]);A,s,cs,c=d.frame(a,ws,p,wt,ct)
 assert np.linalg.det(A)==pytest.approx(-1)
 assert A@(ws-cs)*s+c==pytest.approx(wt)
 assert A@a==pytest.approx([0,0,1])

def test_donor_recipe_cannot_choose_asset_or_execute_embedded_code():
 q=dict(kind=h.KIND,target='mounted leader',phase='donor502');h.validate(q)
 for k in ['path','url','code','matrix']:
  with pytest.raises(ValueError):h.validate(dict(q,**{k:'untrusted'}))

def test_calibrated_channel_phase_is_closed_and_distinct_from_raw_source():
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='channel502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='channel502',radius=1))


def test_frame_preserves_source_landmark_and_reproduces_retained_axial_anchor():
 a=np.array([.804087230067,.536462616384,-.256225657703]);a/=np.linalg.norm(a);p=np.array([41.00498564,141.83038767,-723.46816377]);old=p.copy();w=np.array([-58.95982017,173.460834,-726.64534046]);A,scale,cs,ct=d.frame(a,w,p,[0,.1,5.],[0,0,5.])
 assert p==pytest.approx(old)
 assert cs==pytest.approx(p+a*((w-p)@a))
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='wristfit502'))

def test_wrist_registration_preserves_fist_exactly_and_rejects_missing_ring():
 from movie_factory.adapters.blender.nihang_grip_wrist502 import register
 angles=np.linspace(0,2*np.pi,64,endpoint=False);points=np.array([[.02*np.cos(t),.018*np.sin(t),z] for z in np.linspace(-.10,0,40) for t in angles]);ring=np.column_stack((.016*np.cos(angles),.014*np.sin(angles),np.full(64,.02)))
 out,r=register(points,[0,0,0],[0,0,1],[0,0,.02],[0,0,1],ring,[1,1,0])
 assert r['minimum_jacobian']>.02
 assert np.array_equal(points[points[:,2]<-.055],out[points[:,2]<-.055])
 assert r['protected_max_displacement']==0
 with pytest.raises(ValueError):register(points,[0,0,0],[0,0,1],[0,0,.02],[0,0,1],ring[:3],[1,1,0])


def test_wrist_mask_order_control_is_closed():
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='cleanmask502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='cleanmask502',index=0))


def test_posed_boundary_uses_closed_handler_not_runtime_cut_parameters():
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='posedcut502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='posedcut502',cut=1))


def test_featureless_pigment_uvs_and_closed_finish():
 from movie_factory.adapters.blender.nihang_grip_surface502 import uv_coordinates
 p=np.array([[10,20,30],[20,40,10],[15,30,99.]])
 uv=uv_coordinates(p);assert np.allclose(uv,[[0,0],[1,1],[.5,.5]])
 sample=uv*.23+[.01,.75];assert sample.min(0)==pytest.approx([.01,.75]);assert sample.max(0)==pytest.approx([.24,.98])
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='filmfinish502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='filmfinish502',material='other'))


def test_native_uv_has_no_runtime_texture_or_asset_override():
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='nativeuv502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='nativeuv502',texture='other'))


def test_polar_endpoint_retains_fist_and_uses_measured_ring_with_inset():
 from movie_factory.adapters.blender.nihang_grip_wrist502 import register
 angle=np.linspace(0,2*np.pi,128,endpoint=False);points=np.array([[.02*np.cos(t),.018*np.sin(t),z] for z in np.linspace(-.10,0,40) for t in angle]);ring=np.column_stack((.016*np.cos(angle),.014*np.sin(angle),np.full(128,.02)))
 out,r=register(points,[0,0,0],[0,0,1],[0,0,.02],[0,0,1],ring,[1,1,0],radial=True)
 assert np.array_equal(points[points[:,2]<-.055],out[points[:,2]<-.055])
 assert r['protected_max_displacement']==0 and r['minimum_jacobian']>.02
 assert r['radial502']['inset_m']==.0015
 assert np.max(np.linalg.norm(out[points[:,2]==0,:2],axis=1))<.016
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='polarwrist502'))


def test_ownership_diagnostic_is_closed_not_a_material_override_api():
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='interfaceid502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='interfaceid502',color=[1,0,0]))


def test_interface_probe_has_fixed_observed_pixels():
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='interfaceprobe502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='interfaceprobe502',pixels=[]))


def test_trim_volume_is_bounded_and_does_not_include_other_hand():
 from movie_factory.adapters.blender.nihang_grip_trim502 import inside
 p=np.array([[0,.019,-.016],[0,.02,.004],[0,.033,-.01],[0,.09,-.02],[0,0,-.053]])
 assert inside(p,np.zeros(3),[0,0,1]).tolist()==[True,False,False,False,False]
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='exacttrim502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='exacttrim502',radius=1))


def test_render_operand_correction_cannot_change_cut_geometry():
 h.validate(dict(kind=h.KIND,target='mounted leader',phase='visibletrim502'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='visibletrim502',length=.5))
