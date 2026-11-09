import ast,copy,inspect
import pytest
from movie_factory.adapters.blender import nihang_flag455 as h,nihang_patch,nihang_control
from movie_factory.production_contracts import native_operation

def test_closed_refresh_and_positive_pose_source_required():
 e=dict(kind=h.KIND,target='mounted leader');assert h.validate(e)
 for extra in [dict(source='another'),dict(wind=0),dict(reset=True),dict(target='horse')]:
  with pytest.raises(ValueError):h.validate(dict(e,**extra))
 r=dict(operation='nihang_patch',frame=333,width=64,height=64,samples=1,edits=[e]);assert nihang_patch.validate(r)
 parent=dict(path='qualified.blend',sha256='b'*64);op=dict(id='flag',**{'class':'integration'},requires=['pose_form'],produces=['transport'],prerequisite_steps=[]);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[dict(kind='pose_form',consumer_steps=['flag'],artifact=parent)])));assert native_operation(None,s,'flag',r,{},{},parent=parent)==op
 for patch in [dict(requires=[]),dict(produces=['pose_form']),dict(**{'class':'control'})]:
  bad=copy.deepcopy(s);bad['brief']['production_contract397']['operations'][0].update(patch)
  with pytest.raises(ValueError):native_operation(None,bad,'flag',r,{},{},parent=parent)
 assert h.DEFINITION==dict(actor=0,horse=0,pole=0,new_cache=0,pins=.006,stretch=1.7)
 source=inspect.getsource(h.run);assert "old.get('pole_matrix_sha256')==OLD" in source and source.index('before_invalidation')<source.index('bpy.data.objects.remove')

def test_full_rear_view_is_fixed425camera_only_and_has_bounded_handles():
 r=dict(operation='nihang_frames',frame=333,width=432,height=768,samples=4,view='leader_fullrear455',frames=[252,333,391]);assert nihang_control.validate(r)
 for f in [251,392,441]:
  with pytest.raises(ValueError):nihang_control.validate(dict(r,frames=[333,f]))
 assert "return coverage424_module('shot425_leader').camera(bpy,'shot425_leader')" in inspect.getsource(nihang_control.diagnostic_camera)


def test_fullrear_alias_reuses425engine_and_landmarks_not_cycles():
 source=inspect.getsource(nihang_control.run)
 # Exercise the actual pure routing expression, rather than an obsolete
 # source-string spelling that predates the accepted drop-view alias.
 assignment=next(n for n in ast.walk(ast.parse(source)) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='coverage_view' for t in n.targets))
 expression=compile(ast.Expression(assignment.value),'trusted camera route','eval')
 route=lambda view:eval(expression,{'__builtins__':{}},{'recipe':{'view':view}})
 assert route('leader_fullrear455')==route('connection519_drop_full')=='shot425_leader'
 assert route('connection519_hoist_flag530')=='connection519_hoist_flag530'
 assert "coverage424=coverage_view.startswith(('shot424_','shot425_'))" in source
 assert 'coverage424_module(coverage_view).landmarks' in source
