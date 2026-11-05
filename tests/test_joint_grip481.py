import numpy as np
from movie_factory.adapters.blender import nihang_joint481 as h

def test_joint_fit_finds_coupled_solution_without_leaving_bounds():
 A=np.eye(5);A[3,0]=.6;target=np.array([12.,-8.,3.,35.,60.]);x,r=h.bounded_lm(lambda p:(A@(p-target))*.001,np.zeros(5),np.full(5,-70.),np.full(5,70.),iterations=30)
 np.testing.assert_allclose(A@x,A@target,atol=.02)
 assert np.linalg.norm(x[:3])<=28 and r['calls']<1000

def test_wrist_norm_is_bounded_independently_of_axis_limits():
 x=h.project(np.full(5,100.),np.full(5,-25.),np.full(5,25.))
 assert np.linalg.norm(x[:3])<=28.000001 and x[3]==25

def test_pose_basis_handles_moving_parent_without_depsgraph_order():
 I=np.eye(4);child=I.copy();child[1,3]=2;parent=I.copy();parent[0,3]=4;posechild=parent@child;rest={'p':I,'c':child};d={'p':parent,'c':posechild};b=h.basis_for_pose(rest,d,{'p':None,'c':'p'})
 np.testing.assert_allclose(b['c'],I)
 np.testing.assert_allclose(d['p']@np.linalg.inv(rest['p'])@rest['c']@b['c'],posechild)


def test_closed_grasp_synergy_rejects_distal_hook():
 x=np.r_[np.zeros(3),np.tile([30.,45.,62.,0.],4)];lo=np.r_[[-25.]*3,np.tile([30.,45.,20.,-32.],4)];hi=np.r_[[25.]*3,np.tile([75.,100.,65.,32.],4)];z=h.project(x,lo,hi)
 assert np.all(z[5::4]<=.8*z[4::4])

def test_anatomical_frame_preserves_finger_direction_and_roll_plane():
 rest=np.eye(3);p=np.array([0.,0.,1.]);n=np.array([1.,0.,0.]);y=np.array([0.,.3,.95]);y/=np.linalg.norm(y);r=h.map_frame(rest,y,p,n)
 np.testing.assert_allclose(r[:,1],y,atol=1e-10)
 np.testing.assert_allclose(r[:,0],n,atol=1e-10)
 np.testing.assert_allclose(r.T@r,np.eye(3),atol=1e-10)


def test_native_hand_controls_are_fixed_read_only_frame_views():
 from movie_factory.adapters.blender import nihang_control as c
 import pytest
 for view in c.GRIP481_VIEWS:
  q=dict(operation='nihang_frames',frame=303,frames=[303],view=view,width=768,height=768,samples=8);c.validate(q)
  with pytest.raises(ValueError):c.validate(dict(q,frame=304,frames=[304]))
  with pytest.raises(ValueError):c.validate(dict(q,samples=16))


def test_canonical_grasp_marker_cannot_be_rendered_as_a_finished_shot():
 from movie_factory.adapters.blender import nihang_control as c
 import pytest
 q=dict(operation='nihang_frames',frame=276,frames=[276],view='grip481_dorsal',width=768,height=768,samples=8);c.validate(q);c.source_form_use(276,q)
 with pytest.raises(ValueError):c.source_form_use(276,dict(q,view='production'))
 with pytest.raises(ValueError):c.source_form_use(276,dict(q,frame=303,frames=[303]))
 c.source_form_use(None,dict(q,view='production'))


def test_shaft_seed_uses_bounded_actual_surface_cavity():
 from movie_factory.adapters.blender.nihang_joint481 import shaft_seed
 import numpy as np
 ang=np.linspace(0,2*np.pi,32,endpoint=False);ring=np.column_stack([.02*np.cos(ang),.02*np.sin(ang),np.zeros(len(ang))]);s=shaft_seed({'2':ring},[0,0,1],[0,0,0],[1,0,0],[0,1,0],.018)
 assert s['maximum_penetration']<.0021
 assert abs(s['long_mm'])<=2 and abs(s['palm_mm'])<=2


def test_grip482_revealing_cameras_cannot_change_source_form_pose():
 from movie_factory.adapters.blender import nihang_control as c
 import pytest
 for v in c.GRIP482_VIEWS:
  q=dict(operation='nihang_frames',frame=276,frames=[276],view=v,width=1000,height=1000,samples=16);c.validate(q);c.source_form_use(276,q)
  with pytest.raises(ValueError):c.validate(dict(q,frame=277,frames=[277]))
  with pytest.raises(ValueError):c.source_form_use(276,dict(q,frames=[277]))
  spec=c.grip482_camera_spec(v);assert spec['ortho_scale']==.18 and spec['fill_watts']==15
 with pytest.raises(ValueError):c.grip482_camera_spec('arbitrary')


def test_shaft_seed_rejects_external_low_collision_seat():
 # Deliberately asymmetric skin sampling favors the external side without
 # a loop constraint. The chosen seat must still be inside the bone loop.
 path=np.array([[-.03,-.03,0],[.03,-.03,0],[.03,.03,0],[-.03,.03,0]])
 points=np.array([[.04,y,0] for y in np.linspace(-.02,.02,16)])
 s=h.shaft_seed({'2':points},[0,0,1],[0,0,0],[1,0,0],[0,1,0],.01,paths={'2':path})
 c=[s['long_mm']*.001,s['palm_mm']*.001,0]
 assert min(h.enclosure_margins(path,c,[0,0,1]))>=.014-1e-9


def test_contact_closure_stops_at_first_crossing_not_later_safe_branch():
 angle,report=h.first_contact_angle(lambda a:.01-.001*a if a<20 else .02,60)
 assert 9.45<angle<9.51 and report['bracket']
 angle,report=h.first_contact_angle(lambda a:-.001,60)
 assert angle==0 and report['initial_contact']
 import pytest
 with pytest.raises(ValueError):h.first_contact_angle(lambda a:float('nan'),60)
