"""Read-only camera-ray witness mapping; projected cage is not native art proof."""
from pathlib import Path
import json,numpy as np
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');row=next(x for x in json.loads((r/'.runtime/factory-native/horse416-c297-side/frames.json').read_text()) if x['frame']==316);cam=np.array(row['camera_matrix']);j=list(z['times']).index(316);world=z['horse_world'][j];inv=np.linalg.inv(world);a=z['posed'][j].astype(float);faces=z['triangles'];a0=a[faces[:,0]];e1=a[faces[:,1]]-a0;e2=a[faces[:,2]]-a0
case=json.loads((r/'results/horse416/cases/c293.json').read_text());moved={v for f in case['fields'] for v in f['vertex_ids']};out=[]
for x,y in [(395,388),(400,400),(403,411),(403,421),(404,431),(406,440),(394,413),(414,414)]:
 origin=cam[:3,3]+cam[:3,0]*((x/960-.5)*4.8)+cam[:3,1]*((.5-y/960)*4.8);origin=(inv@np.r_[origin,1])[:3];direction=(inv@np.r_[-cam[:3,2],0])[:3];direction/=np.linalg.norm(direction)
 h=np.cross(np.broadcast_to(direction,e2.shape),e2);det=np.einsum('ij,ij->i',e1,h);valid=np.abs(det)>1e-9;coef=np.zeros(len(det));coef[valid]=1/det[valid];s=origin-a0;u=coef*np.einsum('ij,ij->i',s,h);q=np.cross(s,e1);v=coef*np.einsum('j,ij->i',direction,q);dist=coef*np.einsum('ij,ij->i',e2,q);hits=np.flatnonzero(valid&(u>=0)&(v>=0)&(u+v<=1)&(dist>0));hits=hits[np.argsort(dist[hits])];nearest=hits[:3];rows=[]
 for k in nearest:
  ids=faces[k];mean=z['basis'][ids].mean(0);rows.append(dict(face=int(k),ids=ids.tolist(),depth=float(dist[k]),restmean=mean.tolist(),prior_moved=sum(int(v) in moved for v in ids)))
 out.append(dict(pixel=[x,y],hits=rows))
(r/'results/horse417/ray-witness316.json').write_text(json.dumps(dict(scope='Exact camera ray against unsubdivided source cage. Nearest surfaces identified; native subdivision may move the rendered contour. No artistic proof.',rows=out),indent=2)+'\n');print(json.dumps(out))
