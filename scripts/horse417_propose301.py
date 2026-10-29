from pathlib import Path
import json,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');d=json.loads((r/'results/horse417/cases/c300.json').read_text());f=d['fields'][0];ids=np.array(f['vertex_ids']);weights=np.zeros(22514);weights[ids]=np.array(f['vectors_m'])[:,0]/.045;edges=z['edges'];degree=np.bincount(edges.ravel(),minlength=22514);j=list(z['times']).index(316);a=z['posed'][j].astype(float);q=a.copy()
for _ in range(24):
 avg=np.zeros_like(q);np.add.at(avg,edges[:,0],q[edges[:,1]]);np.add.at(avg,edges[:,1],q[edges[:,0]]);avg/=np.maximum(degree[:,None],1);q+=.4*weights[:,None]*(avg-q)
v=(q-a)[ids];keep=np.linalg.norm(v,axis=1)>1e-7;ids=ids[keep];v=v[keep];assert np.linalg.norm(v,axis=1).max()<.14
case=dict(d,id='frame316-local-curvature-smooth',hypothesis='Local smoothbrush reduces the root ridge/valley together instead of amplifying the cap via constantoutward extrusion.',fields=[dict(id='proximalroot-smooth',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=f['knots'])]);(r/'results/horse417/cases/c301.json').write_text(json.dumps(case,indent=2)+'\n');mask=np.zeros(22514,bool);mask[ids]=True;aff=mask[z['triangles']].any(1);rows=[]
for j,t in enumerate(z['times']):
 if 315<=t<=317:
  a=z['posed'][j];b=a.copy();b[ids]+=np.interp(t,[315,316,317],[0,1,0])*v;old=crossing_pairs(a,z['triangles'],aff);new=crossing_pairs(b,z['triangles'],aff);rows.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old),pairs=[list(k) for k in sorted(new-old)]))
out=dict(frame=316,vertices=len(ids),max_model_displacement=float(np.linalg.norm(v,axis=1).max()),controls=rows,scope='Cagepreflight only; visiblepositive anatomy and nativepreservation remain required.');(r/'results/horse417/proposal301.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
