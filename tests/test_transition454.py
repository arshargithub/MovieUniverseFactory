"""Closed read-only diagnostics, not native contact/artistic qualification."""
import copy,inspect
import pytest
from movie_factory.adapters.blender import nihang_transition454 as h,nihang_hand433,nihang_patch
from movie_factory.production_contracts import native_operation

def edit():return dict(kind=h.KIND,target='mounted leader')

def test_fixed_query_scope_and_unchanged_original_default():
 assert h.validate(edit()) and h.FRAMES==(318,319,320,321)
 assert 'frames' not in inspect.getclosurevars(nihang_hand433.run).unbound
 assert inspect.signature(nihang_hand433.horse_clearance454).parameters['frames'].default==(294,303,314,333,350,367)
 for patch in [dict(target='horse'),dict(frames=[339]),dict(code='x'),dict(kind='other')]:
  e=edit();e.update(patch)
  with pytest.raises(ValueError):h.validate(e)

def test_inspection_cannot_claim_artist_form_or_change_scope():
 r=dict(operation='nihang_patch',frame=333,width=64,height=64,samples=1,edits=[edit()]);assert nihang_patch.validate(r)
 op=dict(id='query',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op])))
 assert native_operation(None,s,'query',r,{},{})==op
 for fault in [dict(**{'class':'target'}),dict(produces=['pose_form']),dict(requires=['target_form'])]:
  q=copy.deepcopy(s);q['brief']['production_contract397']['operations'][0].update(fault)
  with pytest.raises(ValueError):native_operation(None,q,'query',r,{},{})
