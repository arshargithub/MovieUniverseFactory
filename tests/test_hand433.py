import pytest
from movie_factory.adapters.blender import nihang_hand433 as h,nihang_patch,nihang_control
from movie_factory.production_contracts import native_operation

def edit():return dict(kind='mounted_hand433_control',target='mounted leader',state='inspect',side='BOTH')
@pytest.mark.parametrize('key,value',[('code','x'),('target','horse'),('side','X'),('state','fist')])
def test_closed_diagnostic(key,value):
 e=edit();e[key]=value
 with pytest.raises(ValueError):h.validate(e)
@pytest.mark.parametrize('side',['R','L'])
def test_rest_and_views_registered(side):
 e=edit();e.update(state='rest',side=side);assert nihang_patch.validate(dict(operation='nihang_patch',frame=333,width=432,height=432,samples=8,edits=[e]))
 for view in ['A','B','edge']:assert nihang_control.validate(dict(operation='nihang_frames',frame=333,frames=[333],view=f'hand433_{side}_{view}',width=432,height=432,samples=8))
@pytest.mark.parametrize('kind,valid',[('transport',True),('pose_form',False),('continuous',False)])
def test_diagnostic_cannot_admit_anatomy(tmp_path,kind,valid):
 op=dict(id='inspect',**{'class':'control'},requires=[],produces=[kind],prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 if valid:assert native_operation(tmp_path,s,'inspect',dict(edits=[edit()]),{}, {})==op
 else:
  with pytest.raises(ValueError):native_operation(tmp_path,s,'inspect',dict(edits=[edit()]),{}, {})
