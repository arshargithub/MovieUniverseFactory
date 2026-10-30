import pytest
from movie_factory.adapters.blender import nihang_leader429 as leader,nihang_patch as patch
from movie_factory.production_contracts import native_operation

@pytest.mark.parametrize('change',[{'target':'horse'},{'kind':'exec'},{'code':'x'},{'path':'/tmp/a'}])
def test_closed_inspection_cannot_accept_caller_code_or_targets(change):
    e=dict(kind='mounted_leader429_inspect',target='mounted leader');e.update(change)
    with pytest.raises(ValueError):leader.validate(e)

def test_actual_inspection_is_registered_in_patch():
    r=dict(operation='nihang_patch',frame=333,width=720,height=1280,samples=8,edits=[dict(kind='mounted_leader429_inspect',target='mounted leader')]);assert patch.validate(r)==r

@pytest.mark.parametrize('classification,proof,valid',[('control','transport',True),('target','transport',False),('control','pose_form',False),('finish','transport',False)])
def test_inventory_cannot_self_qualify_art(tmp_path,classification,proof,valid):
    op=dict(id='inspect',**{'class':classification},requires=[],produces=[proof],prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])));r=dict(edits=[dict(kind='mounted_leader429_inspect',target='mounted leader')])
    if valid:assert native_operation(tmp_path,s,'inspect',r,{}, {})==op
    else:
        with pytest.raises(ValueError):native_operation(tmp_path,s,'inspect',r,{}, {})
