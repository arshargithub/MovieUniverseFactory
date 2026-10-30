import pytest
from movie_factory.adapters.blender import nihang_spear436 as h,nihang_patch
from movie_factory.production_contracts import native_operation

def seed():return [-.008,.004]+[1.1,.8,.5]*4+[.6]
@pytest.mark.parametrize('bad',[dict(code='x'),dict(target='horse'),dict(seed=[0]*14),dict(seed=[0]*15),dict(seed=[float('nan')]*15),dict(seed=[1]*15)])
def test_closed_optimizer(bad):
 e=dict(kind='mounted_spear436_skinfit',target='mounted leader',seed=seed());e.update(bad)
 with pytest.raises(ValueError):h.validate(e)
def test_all_parameters_have_finite_bounds_and_thumb_limit():
 x=seed();assert h.parameters(x)['angles']==[[1.1,.8,.5]]*4;assert h.parameters(x)['thumb_ip']==.6;assert h.BOUNDS[-1]==(.35,.95)
def test_registration_cannot_qualify_optimization(tmp_path):
 r=dict(operation='nihang_patch',frame=333,width=432,height=432,samples=8,edits=[dict(kind='mounted_spear436_skinfit',target='mounted leader',seed=seed())]);assert nihang_patch.validate(r)
 for produces,valid in [(['transport'],True),(['pose_form'],False)]:
  op=dict(id='fit',**{'class':'target'},requires=[],produces=produces,prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
  if valid:assert native_operation(tmp_path,s,'fit',r,{}, {})==op
  else:
   with pytest.raises(ValueError):native_operation(tmp_path,s,'fit',r,{}, {})
