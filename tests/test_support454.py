"""Permission/phase boundaries, not native pose or aesthetic qualification."""
import copy
import pytest
from movie_factory.adapters.blender import nihang_support454 as h,nihang_patch
from movie_factory.production_contracts import native_operation


def edit():return dict(kind=h.KIND,target='mounted leader',delta=[-.11,0,.025])


def test_closed_scope_and_short_window():
 assert h.validate(edit())
 for fault in [dict(code='x'),dict(target='horse'),dict(delta=[True,0,0]),dict(delta=[float('nan'),0,0]),dict(delta=[.16,0,0]),dict(delta=[.15,.15,0]),dict(delta=[0,0])]:
  e=edit();e.update(fault)
  with pytest.raises(ValueError):h.validate(e)
 assert h.weight(314)==h.weight(350)==0 and h.weight(333)==1
 assert all(0<=h.weight(f)<=1 for f in range(252,392))
 assert all(h.weight(f)<=h.weight(f+1) for f in range(314,333))
 assert all(h.weight(f)>=h.weight(f+1) for f in range(333,350))
 assert h.weight(314+.001)<1e-10 and h.weight(350-.001)<1e-10


def test_native_support_cannot_declare_art_or_motion():
 r=dict(operation='nihang_patch',frame=333,width=576,height=576,samples=8,edits=[edit()]);assert nihang_patch.validate(r)
 op=dict(id='support',**{'class':'target'},requires=[],produces=['transport'],prerequisite_steps=[])
 s=dict(brief=dict(production_contract397=dict(operations=[op])))
 assert native_operation(None,s,'support',r,{},{})==op
 for fault in [dict(produces=['pose_form']),dict(**{'class':'integration'})]:
  q=copy.deepcopy(s);q['brief']['production_contract397']['operations'][0].update(fault)
  with pytest.raises(ValueError):native_operation(None,q,'support',r,{},{})


def test_preservation_contract_keeps_original_numeric_floor():
 assert h.GUARD_DEFINITION==dict(pose=1e-5,frozen=1e-5,pole=1e-5,horse=0,rein_prefix=1e-5,arm_lengths=1e-5,local_hand=1e-5,outside_window=1e-5,target_valid=0)
