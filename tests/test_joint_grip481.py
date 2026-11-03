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
