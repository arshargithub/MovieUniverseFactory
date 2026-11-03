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

def test_field_requires_actual_upward_thumb_and_anatomical_index_side():
 assert h.QUALITY_DEFINITION['thumb_down']==0
 assert h.QUALITY_DEFINITION['index_down']==0
 assert h.QUALITY_DEFINITION['shaft_penetration']==.003
 assert h.QUALITY_DEFINITION['hand_horse_inside']==0
 assert hasattr(h,'ground_owned')

def test_quaternion_double_cover_is_not_a_330_degree_wrist_bend():
 import math
 q=[math.cos(math.radians(15)),0,0,math.sin(math.radians(15))]
 assert h.quat_distance(q,[-v for v in q])==pytest.approx(0,abs=1e-7)
 assert h.quat_distance([1,0,0,0],[-v for v in q])==pytest.approx(math.radians(30))

def field_fixture():
 return dict(source_sha=h.SOURCE_SHA,frames=list(h.FRAMES),changed=['wrist.L'],field={str(f):dict(bones={'wrist.L':np.eye(4).tolist()},pole=np.eye(4).tolist()) for f in h.FRAMES},records=[],numeric_admissible=True,scope='Synthetic codec test only; never native/art proof.')

def test_exact_numeric_field_roundtrip_and_unchanged_text_bound():
 d=field_fixture();text=h.pack_field(d);actual=h.unpack_field(text);assert actual['field']==d['field'];assert len(text.encode())<256000
 d['field']['252']['bones']['wrist.L'][0][0]=1/3
 with pytest.raises(ValueError,match='PRECISION'):h.pack_field(d)

def test_numeric_data_codec_rejects_extra_code_corruption_and_expansion():
 import json,base64,zlib
 d=json.loads(h.pack_field(field_fixture()));d['code']='not allowed'
 with pytest.raises(ValueError,match='SCHEMA'):h.unpack_field(json.dumps(d))
 d.pop('code');d['matrix_sha256']='0'*64
 with pytest.raises(ValueError,match='BYTES'):h.unpack_field(json.dumps(d))
 d['matrices']=base64.b64encode(zlib.compress(b'x'*1_000_000)).decode()
 with pytest.raises(ValueError,match='BYTES'):h.unpack_field(json.dumps(d))


def test_side_drop_is_body_relative_with_exact_strike_and_late_interface():
 basis=h.body_basis([1,0,1],[-1,0,1],[0,0,0]);np.testing.assert_allclose(basis,np.eye(3),atol=1e-9)
 plant=np.array([.1,.2,-.5]);source=np.array([1.1,.2,.5]);shoulder=np.array([1,0,1]);early=h.carried_wrist(252,source,shoulder,basis,plant);np.testing.assert_allclose(early,[1.1,.2,.75]);np.testing.assert_allclose(h.carried_wrist(276,source,shoulder,basis,plant),early)
 near=h.carried_wrist(302,source,shoulder,basis,plant);assert np.linalg.norm(near-source)<.001
 for f in [303,304,330,391]:np.testing.assert_array_equal(h.carried_wrist(f,source,shoulder,basis,plant),source)
 rot=np.array([[0,-1.,0],[1,0,0],[0,0,1]]);np.testing.assert_allclose(h.carried_wrist(285,rot@source,rot@shoulder,rot@basis,plant),rot@h.carried_wrist(285,source,shoulder,basis,plant))

def test_faster_review_view_is_closed_to_the_actual_rear_clock():
 from movie_factory.adapters.blender import nihang_control as c
 r=dict(operation='nihang_frames',frame=303,frames=[252,303,391],width=432,height=432,samples=4,view='spear477_review_LB');c.validate(r)
 for f in [251,392]:
  with pytest.raises(ValueError,match='SPEAR477_REVIEW_RANGE'):c.validate(dict(r,frames=[f,303]))
 with pytest.raises(ValueError):c.validate(dict(r,view='spear477_review_LB_extra'))
