"""Closed hoist530inspection/view boundaries, not performance qualification."""
import pytest
from movie_factory.adapters.blender import nihang_hoist530 as h,nihang_connection519 as a,nihang_control as c

def test_source_bounded_inspection_and_no_arbitrary_pose_input():
 e=dict(kind='mounted_connection519',target='mounted leader',phase='inspect_hoist530');assert a.validate(e)
 with pytest.raises(ValueError):a.validate(dict(e,angle=90))

def test_prop_inspection_is_read_only_and_closed_to_exact_source(tmp_path):
 from movie_factory import production_contracts as pc
 from movie_factory.adapters.blender import nihang_props530 as prop
 e=dict(kind='mounted_connection519',target='mounted leader',phase='inspect_props530')
 assert a.validate(e)
 with pytest.raises(ValueError):a.validate(dict(e,hide=False))
 assert prop.SOURCE=='1b32cdb0ac68d94da9b81a8c6566b0a9d5a72debfa75159e8f0d0b84d9a90007'
 prop.source_contract(prop.SOURCE,dict(hoist530_motion_window=[276,376]),[276,376])
 for sha,rig,window in [('wrong',dict(hoist530_motion_window=[276,376]),[276,376]),(prop.SOURCE,{},[276,376]),(prop.SOURCE,dict(hoist530_motion_window=[276,376]),[1,673])]:
  with pytest.raises(ValueError):prop.source_contract(sha,rig,window)
 recipe=dict(operation='nihang_patch',frame=330,width=640,height=640,samples=4,edits=[e])
 op=dict(id='props',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[])
 state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 pc.native_operation(tmp_path,state,'props',recipe,{}, {})

def test_current_flag_is_closed_authoring_and_exact_bounded_motion_only(tmp_path):
 from movie_factory import production_contracts as pc
 from movie_factory.adapters.blender import nihang_flag530 as f,nihang_flag363 as old
 f.validate_source(f.SOURCE,dict(hoist530_motion_window=[276,376]),[276,376])
 with pytest.raises(ValueError):f.validate_source('old',dict(hoist530_motion_window=[276,376]),[276,376])
 assert old.clock_frames(376)==list(range(230,377))
 for end in [375,377,True]:
  with pytest.raises(ValueError):old.clock_frames(end)
 e=dict(kind='mounted_connection519',target='mounted leader',phase='flag_hoist530');assert a.validate(e)
 with pytest.raises(ValueError):a.validate(dict(e,wind=20))
 recipe=dict(operation='nihang_patch',frame=330,width=640,height=640,samples=4,edits=[e])
 op=dict(id='flag',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[])
 with pytest.raises(ValueError):pc.native_operation(tmp_path,dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[]))),'flag',recipe,{}, {})

def test_flag_diagnostic_views_preserve_legacy_static_guard_and_require_new_cache():
 r=dict(operation='nihang_frames',frame=330,frames=[301,330,376],view='connection519_hoist_flag530',width=640,height=640,samples=4)
 assert c.validate(r)
 with pytest.raises(ValueError):c.source_form_use(276,r,hoist=h.SOURCE530)
 c.source_form_use(276,r,hoist=h.SOURCE530,flag_current='a'*64)
 with pytest.raises(ValueError):c.source_form_use(276,r,hoist=h.SOURCE530,pose_only='301,314,330,348',flag_current='a'*64)
 with pytest.raises(ValueError):c.source_form_use(276,dict(r,view='flag363'),hoist=h.SOURCE530,flag_current='a'*64)
 c.motion_clip_use530([276,376],r)
 with pytest.raises(ValueError):c.motion_clip_use530([276,376],dict(r,frames=[330,377]))

def test_flag_camera_vetoes_stale_current_marker_before_geometry():
 import json
 from types import SimpleNamespace as NS
 rig={'flag530_current_pole':'a'*64}
 text=NS(as_string=lambda:json.dumps(dict(pole_matrix_sha256='b'*64,frames=[230,376])))
 bpy=NS(data=NS(objects={'MF coherent Nihang rig':rig},texts={'MF363 cloth provenance DATA.json':text}))
 with pytest.raises(ValueError,match='HOIST530_FLAG_CACHE_PROVENANCE'):c.diagnostic_camera(bpy,'connection519_hoist_flag530')

def test_owner_inventory_probe_is_exact_source_frame_and_read_only(tmp_path):
 from movie_factory.adapters.blender import nihang_owners530 as o
 from movie_factory import production_contracts as pc
 for sha in o.SOURCES:o.source_allowed(sha,330)
 with pytest.raises(ValueError):o.source_allowed('unknown',330)
 with pytest.raises(ValueError):o.source_allowed(next(iter(o.SOURCES)),331)
 e=dict(kind='mounted_connection519',target='mounted leader',phase='inspect_owners530');assert a.validate(e)
 with pytest.raises(ValueError):a.validate(dict(e,object='anything'))
 recipe=dict(operation='nihang_patch',frame=330,width=640,height=640,samples=4,edits=[e]);op=dict(id='owners',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[])
 pc.native_operation(tmp_path,dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[]))),'owners',recipe,{}, {})

def test_future_diagnostic_view_needs_actual_source_specific_marker():
 r=dict(operation='nihang_frames',frame=330,frames=[301,330,367],view='connection519_hoist_reference530',width=640,height=640,samples=4);assert c.validate(r)
 c.source_form_use(276,r,hoist=h.SOURCE530)
 with pytest.raises(ValueError):c.source_form_use(276,r)
 with pytest.raises(ValueError):c.source_form_use(276,dict(r,frames=[392]),hoist=h.SOURCE530)
 with pytest.raises(ValueError):c.source_form_use(276,dict(r,operation='nihang_render'),hoist=h.SOURCE530)

def test_new_marker_does_not_expand_legacy_drop_camera_window():
 r=dict(operation='nihang_frames',frame=330,frames=[330],view='connection519_stage_reference')
 with pytest.raises(ValueError):c.source_form_use(276,r,'staging527-diagnostic-276:301',hoist=h.SOURCE530)


def test_inspection_is_registered_read_control_but_authoring_is_not(tmp_path):
 from movie_factory import production_contracts as pc
 # Native classification, not scene acceptance.
 recipe=dict(operation='nihang_patch',frame=301,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='inspect_hoist530')])
 op=dict(id='inspect',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[])
 state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 pc.native_operation(tmp_path,state,'inspect',recipe,{}, {})


def test_pose_only_scene_cannot_supply_a_motion_render():
 r=dict(operation='nihang_frames',frame=330,frames=[330],view='connection519_hoist_side530')
 c.source_form_use(276,r,hoist=h.SOURCE530,pose_only='301,314,330,348')
 with pytest.raises(ValueError):c.source_form_use(276,dict(r,frames=[329,330]),hoist=h.SOURCE530,pose_only='301,314,330,348')

def test_hoist_clock_has_a_reference_driven_rise_hold_and_recovery():
 assert h.family_clock530(301)==(301.,0.)
 assert h.family_clock530(310)==(301.,0.)
 assert h.family_clock530(323)==h.family_clock530(337)==(276.,55.)
 assert h.family_clock530(352)==(286.,0.)
 assert h.family_clock530(314)[0]>h.family_clock530(318)[0]>h.family_clock530(323)[0]

def test_endpoint_hinge_preserves_segment_lengths_and_avoids_reverse_drop_dip():
 import numpy as np
 # Actual301/retained330readback in one shoulder-parent frame; meters.
 s=np.zeros(3);e0=np.array([.1829784432,.2060718899,-.0647900084]);w0=np.array([.3555995638,.2530055923,.1599783765]);e1=np.array([-.0690855034,.2217208862,.1618946005]);w1=np.array([-.2783761545,.0993365275,.3159809380])
 a=np.linalg.norm(e0);b=np.linalg.norm(w0-e0);angles=[]
 for t in np.linspace(0,1,101):
  e,w=h.hinge530(s,e0,w0,e1,w1,t)
  assert abs(np.linalg.norm(e)-a)<1e-9
  assert abs(np.linalg.norm(w-e)-b)<1e-9
  assert np.allclose(w,w0*(1-t)+w1*t)
  angles.append(np.degrees(np.arccos(np.clip(np.dot(-e,w-e)/a/b,-1,1))))
 assert max(angles)-min(angles)>40 # The path does not preserve a fixed elbow corner.
 assert np.linalg.norm(h.hinge530(s,e0,w0,e1,w1,0)[0]-e0)<1e-8
 assert np.linalg.norm(h.hinge530(s,e0,w0,e1,w1,1)[0]-e1)<1e-4


def test_arc_pose_is_closed_authoring_not_an_arbitrary_ik_payload():
 e=dict(kind='mounted_connection519',target='mounted leader',phase='arc_pose_hoist530');assert a.validate(e)
 with pytest.raises(ValueError):a.validate(dict(e,points=[0,0,0]))
 import numpy as np
 with pytest.raises(ValueError):h.hinge530(np.zeros(3),[1,0,0],[2,0,0],[1,0,0],[4,0,0],1)

def test_bounded_motion_clip_cannot_be_rendered_as_an_unqualified_scene_tail():
 r=dict(operation='nihang_frames',frame=330,frames=[276,330,376],view='production')
 c.motion_clip_use530([276,376],r)
 for frames in [[275,330],[330,377]]:
  with pytest.raises(ValueError):c.motion_clip_use530([276,376],dict(r,frames=frames))
 with pytest.raises(ValueError):c.motion_clip_use530([276,391],r)
 # Read-only source inspection is not artistic use of an out-of-scope frame.
 c.motion_clip_use530([276,376],dict(operation='nihang_save',frame=391))
 assert a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='motion_hoist530'))

def test_geometry_clock_rejects_gross_slowness_without_claiming_naturalness():
 import importlib.util
 from pathlib import Path
 spec=importlib.util.spec_from_file_location('hoist530clock',Path(__file__).parents[1]/'scripts/hoist530_clock.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 def report(start,crest,release,settle):
  rows=[]
  for f in range(252,392):
   if f<=start:t=0.
   elif f<crest:t=(f-start)/(crest-start)
   elif f<=release:t=1.
   elif f<settle:t=1+.5*(f-release)/(settle-release)
   else:t=1.5
   rows.append(dict(frame=f,body_relative_grip_anchor=[t,0,0]))
  return dict(rows=rows)
 q=m.clock(report(310,323,337,352));assert q['events']==dict(onset=310,crest=323,release=337,settle=352) and q['clock_pass'] and q['artistic_acceptance'] is False
 assert m.clock(report(302,330,344,359))['clock_pass'] is False
 with pytest.raises(ValueError):m.clock(dict(rows=[dict(frame=f,body_relative_grip_anchor=[0,0,0]) for f in range(252,392)]))
