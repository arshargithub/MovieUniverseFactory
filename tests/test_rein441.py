import copy,json
from pathlib import Path
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_rein441 as h,nihang_patch
from movie_factory.production_contracts import native_operation

def edit():return dict(kind=h.KIND,target='mounted leader',phase='static',angles=[[1.1,1.2,.6]]*4,thumb=[[.87,.27,.41],[-.2,.15,.968],[-.78,.6,.16]],adduction=1.)

@pytest.mark.parametrize('change',[dict(code='x'),dict(target='horse'),dict(phase='all'),dict(shift=[0,0]),dict(angles=[[2,1,1]]*4),dict(thumb=[[0,0,0]]*3),dict(adduction=True)])
def test_closed_scope(change):
 e=edit();e.update(change)
 with pytest.raises(ValueError):h.validate(e)

def test_phase_operation_contract():
 for phase in ['static','transfer']:
  e=edit();e['phase']=phase;r=dict(operation='nihang_patch',frame=333,width=576,height=576,samples=8,edits=[e]);assert nihang_patch.validate(r)
  parent=dict(path='qualified.blend',sha256='a'*64);op=dict(id='right',**{'class':'integration' if phase=='transfer' else 'target'},requires=['target_form'] if phase=='transfer' else ['pose_form'],produces=['transport'],prerequisite_steps=[])
  s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[dict(kind=op['requires'][0],consumer_steps=['right'],artifact=parent)])))
  assert native_operation(None,s,'right',r,{}, {},parent=parent)==op
  bad=copy.deepcopy(s);bad['brief']['production_contract397']['operations'][0]['produces']=['pose_form']
  with pytest.raises(ValueError):native_operation(None,bad,'right',r,{}, {},parent=parent)

def test_right_native_precurve_contradicts_historical_wrong_normal():
 root=Path(__file__).parents[1];p=root/'.runtime/factory-native/leader429-c363-transfer440/hand433.json'
 if not p.exists():pytest.skip('Local native donor evidence absent')
 hand=json.loads(p.read_text())['hands']['R'];palm=np.array(hand['candidate_normal_A'])
 for digit in range(2,6):
  a=hand['rest'][f'finger{digit}-1.R'];b=hand['rest'][f'finger{digit}-2.R'];d1=np.array(a['tail'])-a['head'];d2=np.array(b['tail'])-b['head'];d1/=np.linalg.norm(d1);d2/=np.linalg.norm(d2)
  assert (d2-d1)@palm>.05
  assert (d2-d1)@(-palm)<-.05

def test_static_transfer_does_not_restore_entire_action_or_modify_wrist():
 # Source-level boundary test; not a Blender or anatomical proof.
 import inspect
 source=inspect.getsource(h)
 assert 'bpy.data.libraries.load' not in source
 assert "n != 'wrist.R'" in source
 assert "marker=='static'" in source and 'REIN441_SOURCE_FORM_MISMATCH' in source
