"""Read-only evaluated-skin cavity audit; no native edits or artistic verdict."""
import json,sys
import numpy as np
from pathlib import Path
from movie_factory.adapters.blender.nihang_joint481 import enclosure_margins
n=int(sys.argv[1]);R=Path.cwd();x=json.loads((R/f'.runtime/factory-native/grip500-c{n}-gripTarget/fit-checkpoint482.json').read_text())['chosen'];f=x['hand_frame500'];base=np.asarray(f['base']);L=np.asarray(f['long']);P=np.asarray(f['palm']);axis=np.asarray(f['axis']);ss={k:np.asarray(v) for k,v in x['skin_samples500'].items() if k!='1'};paths=x['paths'];radius=.01
# Tilt about the hand, not the original whole-shaft centroid half a metre above it.
hand=np.concatenate([np.asarray(v) for v in paths.values()]).mean(0);base=base+axis*((hand-base)@axis)
rows=[]
for tilt in [-15,0,15]:
 for tilt2 in [-15,0,15]:
  az=axis+np.tan(np.radians(tilt))*L+np.tan(np.radians(tilt2))*P;az/=np.linalg.norm(az)
  best=None
  for a in np.arange(-20,30.1,2):
   for b in np.arange(-40,20.1,2):
    c=base+a*.001*L+b*.001*P
    margins=np.concatenate([enclosure_margins(p,c,az) for p in paths.values()]);deficit=max(0.,-float(margins.min()))
    if deficit>0:continue
    pens={}
    for key,points in ss.items():
     d=points-c;r=np.linalg.norm(d-np.outer(d@az,az),axis=1);pens[key]=max(0.,radius-float(r.min()))
    worst=max(pens.values());score=worst
    if best is None or score<best['penetration']:best=dict(penetration=worst,per_region=pens,centre=c.tolist(),long_mm=float(a),palm_mm=float(b),min_loop_margin=float(margins.min()))
  rows.append(dict(tilt_long=tilt,tilt_palm=tilt2,best=best))
out=dict(cycle=n,scope='Read-only point-cloud diagnostic. Same sampled actual skin, no Blender edits or volume/triangle qualification. Coarse2mmgrid and9axes cannot prove global impossibility. Excludes thumb to isolate fourfinger/palm cavity.',rows=rows)
p=R/f'results/grip500-whole-grip/CAVITY{n}.json';p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(rows,indent=2))
