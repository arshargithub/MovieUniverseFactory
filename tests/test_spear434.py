import numpy as np,pytest
from movie_factory.adapters.blender import nihang_spear434 as h,nihang_patch,nihang_control
from movie_factory.production_contracts import native_operation

def test_elbow_is_on_same_two_link_spheres_and_improves_direction():
 s=np.array([0.,0.,0.]);e=np.array([.25,0.,0.]);w=np.array([.25,.25,0.]);d=np.array([0.,0.,1.]);p=np.array(h.elbow_point(s,e,w,d));assert np.linalg.norm(p-s)==pytest.approx(np.linalg.norm(e-s));assert np.linalg.norm(w-p)==pytest.approx(np.linalg.norm(w-e));assert np.dot((w-p)/np.linalg.norm(w-p),d)>np.dot((w-e)/np.linalg.norm(w-e),d)
@pytest.mark.parametrize('args',[( [0,0,0],[0,0,0],[1,0,0],[0,1,0]),([0,0,0],[.1,0,0],[.1,.1,0],[float('nan'),1,0])])
def test_bad_chain_rejected(args):
 with pytest.raises(ValueError):h.elbow_point(*args)
@pytest.mark.parametrize('extra',[{'target':'horse'},{'code':'x'},{'angle':90}])
def test_closed_payload(extra):
 e=dict(kind='mounted_spear434_alignment',target='mounted leader',**{})
 e.update(extra)
 with pytest.raises(ValueError):h.validate(e)
def test_registration_and_no_artist_proof(tmp_path):
 r=dict(operation='nihang_patch',frame=333,width=432,height=432,samples=8,edits=[dict(kind='mounted_spear434_alignment',target='mounted leader')]);assert nihang_patch.validate(r)
 for v in h.VIEWS:assert nihang_control.validate(dict(operation='nihang_frames',frame=333,frames=[333],view=v,width=432,height=432,samples=8))
 for produces,valid in [(['transport'],True),(['pose_form'],False)]:
  op=dict(id='fix',**{'class':'target'},requires=[],produces=produces,prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
  if valid:assert native_operation(tmp_path,s,'fix',r,{}, {})==op
  else:
   with pytest.raises(ValueError):native_operation(tmp_path,s,'fix',r,{}, {})
