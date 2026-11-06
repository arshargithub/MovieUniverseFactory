import pytest
from movie_factory.adapters.blender import nihang_grip501 as d,nihang_grip_fk482 as h

def test_diagnostic_requires_exact_retained_scene_and_static_marker():
 d.validate_source({'source':{'sha256':d.SOURCE}},1)
 for source,marker in [('bad',1),(d.SOURCE,0)]:
  with pytest.raises(ValueError):d.validate_source({'source':{'sha256':source}},marker)

def test_diagnostic_remains_closed_typed_operation():
 q=dict(kind=h.KIND,target='mounted leader',phase='diagnose501');h.validate(q)
 with pytest.raises(ValueError):h.validate(dict(q,code='arbitrary'))
 with pytest.raises(ValueError):h.validate(dict(q,phase='diagnose_any_file'))


@pytest.mark.parametrize('bad',[None,'target','art','requires'])
@pytest.mark.parametrize('phase',['diagnose501','verify501'])
def test_diagnostic_admission_cannot_be_promoted_to_target_or_art(bad,phase):
 from movie_factory.production_contracts import native_operation
 op=dict(id='control',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[])
 if bad=='target':op['class']='target'
 if bad=='art':op['produces']=['target_form']
 if bad=='requires':op['requires']=['target_form']
 state=dict(brief=dict(outcome_review463={'version':1},production_contract397=dict(operations=[op],input_proofs=[])))
 recipe=dict(operation='nihang_patch',frame=276,width=64,height=64,samples=1,edits=[dict(kind=h.KIND,target='mounted leader',phase=phase)])
 if bad:
  with pytest.raises(ValueError):native_operation(None,state,'control',recipe,{},{},parent=None)
 else:assert native_operation(None,state,'control',recipe,{},{},parent=None)==op


def test_subdivision_influence_mask_stays_local_and_bounded():
 import numpy as np
 mask=d.influence_support([True,False,False,False,False],[[0,1],[1,2],[3,4]])
 assert mask.tolist()==[True,True,True,False,False]
 with pytest.raises(ValueError):d.influence_support([True,False],[[0,1]],rings=100)
 with pytest.raises(ValueError):d.influence_support([True,False],[[0,2]])
