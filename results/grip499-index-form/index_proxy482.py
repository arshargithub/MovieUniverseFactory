import json,numpy as np,math
from pathlib import Path
D=Path('.runtime/factory-native/grip499-c482-gripTarget');z=json.loads((D/'fit-checkpoint482.json').read_text());a=z['chosen'];raw=z['raw_pose'];rawpts=[];world=[]
for i in [2,3,4,5]:
 for j in range(3):rawpts.append(np.array(raw[f'finger{i}-{j+1}.L'])[:3,3]);world.append(a['paths'][str(i)][j])
X=np.array(rawpts);Y=np.array(world);xc=X.mean(0);yc=Y.mean(0);U,S,V=np.linalg.svd((X-xc).T@(Y-yc));R=V.T@U.T;s=S.sum()/np.square(X-xc).sum();print('rig residual',np.max(np.abs((X-xc)@R.T*s+yc-Y)))
p=np.array(a['paths']['2']);c=np.array(a['joint_fit']['grip_centre']);axes=[R@np.array(raw[f'finger2-{j}.L'])[:3,0] for j in (1,2,3)]
for j in range(1,3):
 if np.dot(axes[j],np.cross(p[j]-p[j-1],p[j+1]-p[j]))<0:axes[j]*=-1
# MCP inward sign inferred from native curl normal of adjacent segment (diagnostic only).
if np.dot(axes[0],axes[1])<0:axes[0]*=-1
def rot(n,degrees):
 n=n/np.linalg.norm(n);x,y,z=n;K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]);t=math.radians(degrees);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K

def test(dm,dp,dd):
 q=p.copy();A=axes.copy()
 for j,d in enumerate([dm,dp,dd]):
  M=rot(A[j],d);q[j+1:]=(q[j+1:]-q[j])@M.T+q[j]
  A[j+1:]=[M@n for n in A[j+1:]]
 def mind(a,b):
  a=a[:2];b=b[:2];v=b-a;t=np.clip(-a@v/(v@v),0,1);return np.linalg.norm(a+t*v)
 v=(q-c)*1000
 return dict(angles=[36+dm,55+dp,65+dd],minimum_bone_radius_mm=[round(mind(v[i],v[i+1]),2) for i in range(3)],points=np.round(v[:,:2],2).tolist())
rows=[test(*v) for v in [(0,0,0),(-6,10,0),(-6,10,10),(-6,15,0),(-10,15,0),(0,-5,15),(0,5,-5)]]
print(json.dumps(rows,indent=2));Path('results/grip499-index-form/INDEX_PROXY482.json').write_text(json.dumps(dict(scope='Rigid bone proxy from actual482; no skin/acceptance prediction.',rows=rows),indent=2)+'\n')
sgn=1 if (R@np.array(raw['finger2-1.L'])[:3,0])@axes[0]>0 else -1
Z=R@np.array(raw['finger2-1.L'])[:3,:3]@rot(np.array([1.,0,0]),-sgn*36)@np.array([0.,0,1.])
for deg in [-4,-2,2,4]:
 M=rot(Z,deg);q=p.copy();q[1:]=(q[1:]-q[0])@M.T+q[0];print('spread',deg,'zdelta_mm',np.round((q-p)[:,2]*1000,2),'tip_xy',np.round((q-c)[-1,:2]*1000,2))
