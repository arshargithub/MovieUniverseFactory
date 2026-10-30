import copy,pytest
from movie_factory.adapters.blender import nihang_spear435 as h,nihang_patch
from movie_factory.production_contracts import native_operation

def good():return dict(kind='mounted_spear435_fingers',target='mounted leader',shift=[-.008,.004],angles=[[1.,1.,.5] for _ in range(4)])
@pytest.mark.parametrize('change',[dict(code='x'),dict(target='horse'),dict(shift=[0,.01]),dict(angles=[[1.,1.,.5]]*3),dict(angles=[[1.,-1.,.5]]*4)])
def test_bounded_payload(change):
 e=good();e.update(change)
 with pytest.raises(ValueError):h.validate(e)
def test_registration_and_transport_only(tmp_path):
 r=dict(operation='nihang_patch',frame=333,width=432,height=432,samples=8,edits=[good()]);assert nihang_patch.validate(r)
 for produces,valid in [(['transport'],True),(['pose_form'],False)]:
  op=dict(id='fit',**{'class':'target'},requires=[],produces=produces,prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
  if valid:assert native_operation(tmp_path,s,'fit',r,{}, {})==op
  else:
   with pytest.raises(ValueError):native_operation(tmp_path,s,'fit',r,{}, {})
