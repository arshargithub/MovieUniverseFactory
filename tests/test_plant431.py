import pytest
from movie_factory.adapters.blender import nihang_plant431 as p,nihang_patch
from movie_factory.production_contracts import native_operation

def edit():return dict(kind='mounted_leader431_plant',target='mounted leader',lift=.24,plant_frame=303,body_pitch=.055)
@pytest.mark.parametrize('field,value',[('code','x'),('lift',4),('body_pitch',float('nan')),('plant_frame',298),('target','horse.rig')])
def test_closed_numeric_plant(field,value):
 e=edit();e[field]=value
 with pytest.raises(ValueError):p.validate(e)

def test_valid_recipe_registration():
 e=edit();assert p.validate(e)==e
 nihang_patch.validate(dict(operation='nihang_patch',frame=333,width=720,height=1280,samples=8,edits=[e]))

def test_plant_strike_accelerates_and_supports_before_rejoin():
 heights=[p.desired_height(f,.4,.1,.24,303) for f in range(297,304)];speeds=[b-a for a,b in zip(heights,heights[1:])]
 assert all(b<a<0 for a,b in zip(speeds,speeds[1:]));assert heights[-1]==pytest.approx(.1)
 assert p.desired_height(304,.4,.1,.24,303)==.1
 assert p.desired_height(276,.4,.1,.24,303)==.4
 assert p.desired_height(314,.4,.1,.24,303)==.4

@pytest.mark.parametrize('classification,proof,valid',[('target','transport',True),('target','pose_form',False),('control','transport',False)])
def test_handler_does_not_self_pass_motion(tmp_path,classification,proof,valid):
 op=dict(id='m1_build',**{'class':classification},requires=[],produces=[proof],prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 if valid:assert native_operation(tmp_path,s,'m1_build',dict(edits=[edit()]),{}, {})==op
 else:
  with pytest.raises(ValueError):native_operation(tmp_path,s,'m1_build',dict(edits=[edit()]),{}, {})


def test_transport_prerequisite_cannot_be_invented(tmp_path):
 op=dict(id='m1_build',**{'class':'target'},requires=['transport'],produces=['transport'],prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 with pytest.raises(ValueError,match='ACTUAL_PROOF_PREREQUISITE_MISSING'):native_operation(tmp_path,s,'m1_build',dict(edits=[edit()]),{}, {})
