import math
import pytest
from movie_factory.adapters.blender import nihang_balance432 as m,nihang_patch
from movie_factory.production_contracts import native_operation

def edit():return dict(kind='mounted_leader432_balance',target='mounted leader',gain=2.4)

@pytest.mark.parametrize('key,value',[('target','horse.rig'),('gain',5),('gain',True),('gain',float('nan')),('code','x')])
def test_closed_scope(key,value):
 e=edit();e[key]=value
 with pytest.raises(ValueError):m.validate(e)

def test_registered_and_bounded():
 assert nihang_patch.validate(dict(operation='nihang_patch',frame=333,width=432,height=768,samples=8,edits=[edit()]))

def test_causal_response():
 assert m.response([0.]*30)==[0.]*30
 signal=[0.]*12+[.08]*48;lag=m.response(signal)
 assert lag[:12]==[0.]*12 and lag[12]<0 and abs(lag[-1])<.00001
 assert max(abs(v) for v in lag)<.08
 with pytest.raises(ValueError):m.response([math.nan])

@pytest.mark.parametrize('kind,valid',[('transport',True),('pose_form',False),('continuous',False)])
def test_target_not_art(tmp_path,kind,valid):
 op=dict(id='build',**{'class':'target'},requires=[],produces=[kind],prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 if valid:assert native_operation(tmp_path,s,'build',dict(edits=[edit()]),{}, {})==op
 else:
  with pytest.raises(ValueError):native_operation(tmp_path,s,'build',dict(edits=[edit()]),{}, {})
