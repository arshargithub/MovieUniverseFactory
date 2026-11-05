"""Two read-only rigid-group controls, not deformed skin qualification."""
import json,numpy as np
from pathlib import Path
from movie_factory.adapters.blender.nihang_joint481 import enclosure_margins
x=json.load(open('.runtime/factory-native/grip500-c490-gripTarget/fit-checkpoint482.json'))['chosen'];f=x['hand_frame500'];o=np.array(f['base']);L=np.array(f['long']);P=np.array(f['palm']);z=np.array(f['axis']);rows=[]
for delta in [0,-15]:
 paths={};ss={'palm481':np.array(x['skin_samples500']['palm481'])}
 for k,src in x['paths'].items():
  p=np.array(src);v=np.diff(p,axis=0);a=np.cross(v[0],v[1]);a/=np.linalg.norm(a);t=np.radians(delta)
  def rot(points):
   v=np.array(points)-p[0];return p[0]+v*np.cos(t)+np.cross(a,v)*np.sin(t)+np.outer(v@a,a)*(1-np.cos(t))
  paths[k]=rot(p);ss[k]=rot(x['skin_samples500'][k])
 best=None
 for u in np.arange(-20,40,1):
  for v in np.arange(-40,30,1):
   c=o+L*u*.001+P*v*.001;margins=[enclosure_margins(p,c,z) for p in paths.values()]
   if min(map(min,margins))<.001:continue
   pens={}
   for k,points in ss.items():
    d=points-c;rad=np.linalg.norm(d-np.outer(d@z,z),axis=1);pens[k]=max(0.,.01-float(rad.min()))
   score=max(pens.values())
   if best is None or score<best['maximum_penetration']:best=dict(maximum_penetration=score,per_region=pens,long_mm=int(u),palm_mm=int(v))
 rows.append(dict(shared_mcp=50+delta,pip=85,dip=45,best=best))
result=dict(scope='Read-only rigid finger-group proxy from actual490skin, palm held. Native weights and thumb not recomputed; not contact/art proof.',rows=rows)
Path('results/grip500-whole-grip/COHERENT_OPENING491.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
