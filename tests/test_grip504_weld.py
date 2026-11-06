import numpy as np,pytest
from movie_factory.adapters.blender.nihang_grip_weld504 import zipper,ordered_loop

def test_zipper_has_exactly_the_two_expected_boundary_loops():
    for m,n in [(4,4),(7,11),(32,128),(128,211)]:
        faces=zipper(range(m),range(m,m+n));edges={}
        for f in faces:
            for a,b in zip(f,(*f[1:],f[0])):edges[tuple(sorted((a,b)))]=edges.get(tuple(sorted((a,b))),0)+1
        boundary={e for e,k in edges.items() if k==1}
        expected={tuple(sorted((i,(i+1)%m))) for i in range(m)}|{tuple(sorted((m+i,m+(i+1)%n))) for i in range(n)}
        assert boundary==expected and max(edges.values())==2

def test_loop_order_handles_shuffled_edges_and_rejects_multiple_components():
    p=np.array([[1,0,0],[0,1,0],[-1,0,0],[0,-1,0]],float);loop=ordered_loop([[2,3],[0,1],[3,0],[1,2]],p,np.zeros(3),np.array([0,1,1.])/2**.5)
    assert set(loop)==set(range(4))
    with pytest.raises(ValueError):ordered_loop([[0,1],[1,2]],p,np.zeros(3),np.array([0,0,1.]))

def test_arclength_zipper_with_unequal_sampling_does_not_turn_inside_out():
    from movie_factory.adapters.blender.nihang_grip_weld504 import loop_parameters
    a=np.arange(12)/12*2*np.pi;b=(np.arange(65)/65)**3*2*np.pi
    p=np.c_[np.cos(a),np.sin(a),np.full(len(a),.2)];q=np.c_[np.cos(b),np.sin(b),np.zeros(len(b))];pts=np.r_[p,q]
    faces=zipper(range(len(p)),range(len(p),len(pts)),loop_parameters(p),loop_parameters(q))
    for f in faces:
        poly=pts[list(f)];mid=poly.mean(0);normal=np.cross(poly[1]-poly[0],poly[2]-poly[0]);radial=np.r_[mid[:2],0]
        assert normal@radial>0

def test_angular_parameter_is_invariant_to_axial_rim_jaggedness():
    from movie_factory.adapters.blender.nihang_grip_weld504 import angular_parameters
    theta=np.linspace(0,2*np.pi,49)[:-1];p=np.c_[.03*np.cos(theta),.02*np.sin(theta),.01+.005*np.sin(11*theta)]
    a=angular_parameters(p,np.zeros(3),np.array([0.,0.,1.]));p[:,2]=0
    assert np.allclose(a,angular_parameters(p,np.zeros(3),np.array([0.,0.,1.])))

def test_nonstar_rim_rejected_instead_of_hiding_correspondence_fold():
    from movie_factory.adapters.blender.nihang_grip_weld504 import angular_parameters
    p=np.array([[1,0,0],[0,1,0],[.5,.5,0],[-1,0,0],[0,-1,0]],float)
    with pytest.raises(ValueError,match='NONSTAR'):angular_parameters(p,np.zeros(3),np.array([0.,0.,1.]))
