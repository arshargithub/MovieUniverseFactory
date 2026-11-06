import numpy as np
from movie_factory.adapters.blender.nihang_wrist_relief506 import support,relax,constrained_relax

def test_support_freezes_fingers_thumb_rim_and_actual_shaft_contact():
 w=np.zeros(3);n=np.array([1.,0,0]);p=np.array([[-.04,.08,.03],[-.09,.08,.03],[-.04,.08,.08],[0,.08,.03],[-.02,.005,.03]])
 a=support(p,w,n,[0,0]);assert a[0]>0 and np.array_equal(a[1:],np.zeros(4))

def test_relax_has_actual_effect_but_cannot_move_zero_weight_neighbors():
 p=np.array([[x,y,.001*np.sin(x*4)] for x in range(8) for y in range(8)],float);edges=np.array([(i,j) for i in range(64) for j in range(i+1,64) if np.linalg.norm(p[i,:2]-p[j,:2])==1]);weight=np.zeros(64);weight[[i for i in range(64) if 1<p[i,0]<6 and 1<p[i,1]<6]]=1
 q=relax(p,edges,weight,20);assert np.array_equal(q[weight==0],p[weight==0]);assert np.max(abs(q-p))>1e-6 and np.isfinite(q).all()
 assert np.max(np.linalg.norm(q-p,axis=1))<=.002000001

def test_safety_refinement_never_accepts_triangle_inversion():
 p=np.array([[0.,0,0],[.001,0,0],[0,.00001,0],[0,.03,.001],[.001,.03,0]])
 tri=np.array([[0,1,2],[1,3,2],[1,4,3]]);edges=np.unique(np.sort(np.r_[tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]],axis=1),axis=0);weight=np.array([0.,0.,1.,0.,0.]);q,w,h=constrained_relax(p,edges,tri,weight);a=np.cross(p[tri[:,1]]-p[tri[:,0]],p[tri[:,2]]-p[tri[:,0]]);b=np.cross(q[tri[:,1]]-q[tri[:,0]],q[tri[:,2]]-q[tri[:,0]]);assert np.all(np.einsum('ij,ij->i',a,b)>0);assert h[-1]['flipped_triangles']==0;assert np.array_equal(q[weight==0],p[weight==0])
