"""Finite earlier-support integration; no native/artistic pass from tests."""
import inspect
import pytest
from movie_factory.adapters.blender import nihang_repair454 as h,nihang_support454 as support,nihang_patch
from movie_factory.production_contracts import native_operation

def edit():return dict(kind=h.KIND,target='mounted leader')

def test_single_fixed_source_and_earlier_c2_difference():
 assert h.validate(edit()) and len(h.SOURCE_SHA)==64
 assert all(h.difference(f)==0 for f in list(range(252,304))+list(range(333,392)))
 assert h.difference(318)>.4 and h.difference(319)>.4
 assert all(0<=h.difference(f)<.5 for f in range(252,392))
 assert h.QUERY_FRAMES==tuple(range(301,353))
 assert list(inspect.signature(support.run).parameters)==['bpy','out','e']
 for patch in [dict(target='horse'),dict(delta=[0,0,0]),dict(source='another'),dict(weight='code')]:
  q=edit();q.update(patch)
  with pytest.raises(ValueError):h.validate(q)

def test_source_form_required_and_no_automatic_pose_qualification():
 r=dict(operation='nihang_patch',frame=333,width=64,height=64,samples=1,edits=[edit()]);assert nihang_patch.validate(r)
 for cls,requires,produces in [('target',[],['transport']),('integration',[],['transport']),('integration',['target_form'],['pose_form'])]:
  op=dict(id='repair',**{'class':cls},requires=requires,produces=produces,prerequisite_steps=[])
  with pytest.raises(ValueError):native_operation(None,dict(brief=dict(production_contract397=dict(operations=[op]))),'repair',r,{},{})
