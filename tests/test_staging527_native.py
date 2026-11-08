"""Finite native vocabulary and unqualified-media scope regressions."""
import pytest
from movie_factory.adapters.blender import nihang_connection519 as a,nihang_control as c

def test_closed_inspection_and_body_profile():
 for phase in ['inspect_quality528','exit_boundary528','entry_boundary528','inspect_boundary528','ownership_boundary528','inspect_staging527','stage_body527','stage_support527']:
  assert a.validate(dict(kind='mounted_connection519',target='mounted leader',phase=phase))
 with pytest.raises(ValueError):a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='stage_body527',yaw=999))
 with pytest.raises(ValueError):a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='arbitrary'))


def test_quality_readback_cannot_be_an_artistic_or_binding_operation(tmp_path):
 from movie_factory.production_contracts import native_operation
 recipe=dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,
             edits=[dict(kind='mounted_connection519',target='mounted leader',phase='inspect_quality528')])
 for kind,produces,ok in [('control',['transport'],True),('binding',['transport'],False),('control',['target_form'],False)]:
  op=dict(id='read',**{'class':kind},requires=[],produces=produces,prerequisite_steps=[])
  state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
  if ok:assert native_operation(tmp_path,state,'read',recipe,{}, {})==op
  else:
   with pytest.raises(ValueError):native_operation(tmp_path,state,'read',recipe,{}, {})

def test_staging_proof_is_not_unbounded_production_or_hoist():
 q=dict(operation='nihang_frames',view='connection519_stage_reference',frame=276,frames=[276,300],width=640,height=640,samples=4)
 assert c.validate(q)
 c.source_form_use(276,q,'staging527-diagnostic-276:300')
 for bad in [dict(q,view='production'),dict(q,frames=[276,301])]:
  with pytest.raises(ValueError):c.source_form_use(276,bad,'staging527-diagnostic-276:300')


def test_pose_range_is_length_preserving_and_foreshortening_is_explicit():
 import numpy as np
 from movie_factory.adapters.blender.nihang_pose527 import targets
 S=np.array((7.,-29.,5.2));samples=[]
 for u in np.linspace(0,1,25):
  E,W=targets(S,.283,.287,u)
  assert abs(np.linalg.norm(E-S)-.283)<1e-12
  assert abs(np.linalg.norm(W-E)-.287)<1e-12
  samples.append(W[2])
 assert samples[0]>5.19 and samples[-1]<4.84
 assert all(a>=b for a,b in zip(samples,samples[1:]))
 assert a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='pose_drop527'))


def test_actual_shaft_tilt_is_removed_before_grasp_yaw():
 import numpy as np
 from movie_factory.adapters.blender.nihang_pose527 import upright_rotation
 for axis in [(0,0,1),(-.04361771,.11949138,.99187726),(.06231595,.01428494,.99795449)]:
  axis=np.array(axis,dtype=float);axis/=np.linalg.norm(axis);R=upright_rotation(axis,(.886,-.193,-.421),(1.,-.5,.3))
  assert np.max(abs(R@axis-np.array((0.,0.,1.))))<1e-8
  assert abs(np.linalg.det(R)-1)<1e-10


def test_boundary_audit_is_read_only_and_does_not_expand_pose_authority():
 q=dict(operation='nihang_frames',view='connection519_audit_handles527',frames=[252,275,276,300,301,324],frame=276,width=640,height=640,samples=4)
 assert c.validate(q)
 c.source_form_use(276,q,'staging527-diagnostic-276:300')
 for bad in [dict(q,view='production'),dict(q,frames=[326])]:
  with pytest.raises(ValueError):c.source_form_use(276,bad,'staging527-diagnostic-276:300')


def test_real_camera_audit_uses_disposable_copy(monkeypatch):
 import sys,types
 monkeypatch.setitem(sys.modules,'mathutils',types.SimpleNamespace(Vector=object))
 data=types.SimpleNamespace(copy=lambda:types.SimpleNamespace())
 original=types.SimpleNamespace(data=data,copy=lambda:types.SimpleNamespace(data=data))
 linked=[];scene=types.SimpleNamespace(frame_current=275,camera=original,collection=types.SimpleNamespace(objects=types.SimpleNamespace(link=linked.append)))
 camera=c.diagnostic_camera(types.SimpleNamespace(context=types.SimpleNamespace(scene=scene)),'connection519_audit_handles527')
 assert camera is not original and camera.data is not original.data
 assert scene.camera is original and linked==[camera]


def test_contact_extension_is_one_verified_boundary_frame_only():
 q=dict(operation='nihang_frames',view='connection519_stage_reference',frames=[276,296,300,301],frame=276,width=640,height=640,samples=4)
 c.source_form_use(276,q,'staging527-diagnostic-276:301')
 for bad in [dict(q,frames=[302]),dict(q,view='production')]:
  with pytest.raises(ValueError):c.source_form_use(276,bad,'staging527-diagnostic-276:301')
 assert a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='contact_drop527'))


def test_contact_elbow_solution_keeps_its_initial_pose_and_lengths():
 import numpy as np
 from movie_factory.adapters.blender.nihang_pose527 import targets
 from movie_factory.adapters.blender.nihang_alignment508 import elbow_solution
 S=np.array((7.,-29.,5.2));E,W=targets(S,.283,.287,1.)
 E2=elbow_solution(S,E,W,W,E-W)
 assert np.max(abs(E-E2))<1e-10
 for dz in [0,-.02,-.05]:
  S2=S+np.array((0.,0.,dz));E2=elbow_solution(S2,E,W,W,E-W)
  assert abs(np.linalg.norm(E2-S2)-np.linalg.norm(E-S2))<1e-10


def test_camera_route_follows_actual_424_425_assembly():
 assert [c.staging527_camera_route(f) for f in [275,276,293,294,367,368]]==['source_scene','shot424_bridge','shot424_bridge','leader_fullrear455','leader_fullrear455','source_scene']


def test_low_plant_hypothesis_opens_arm_without_length_or_carry_changes():
 import numpy as np
 from movie_factory.adapters.blender.nihang_pose527 import targets
 S=np.array((7.,-29.,5.2));E,W=targets(S,.283,.287,1.);E2,W2=targets(S,.283,.287,1.,low_plant=True)
 assert np.max(abs(E-E2))<1e-12 and W2[2]<W[2]-.15
 assert abs(np.linalg.norm(W2-E2)-.287)<1e-12
 for u in [0.]:
  old=targets(S,.283,.287,u);new=targets(S,.283,.287,u,low_plant=True)
  assert all(np.max(abs(x-y))<1e-12 for x,y in zip(old,new))
 assert a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='lowplant_drop527'))
