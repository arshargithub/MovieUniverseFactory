"""Finite collision-witness projection for one planned frame-local field."""
from pathlib import Path
import json,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');d=json.loads((r/'results/horse416/cases/c292.json').read_text());field=d['fields'][0];ids=np.array(field['vertex_ids']);v=np.array(field['vectors_m']);faces=z['triangles'];log=[]
for iteration in range(9):
 mask=np.zeros(len(z['basis']),bool);mask[ids]=np.linalg.norm(v,axis=1)>1e-7;aff=mask[faces].any(1);bad=[]
 for j,t in enumerate(z['times']):
  if not 335<=t<=337:continue
  a=z['posed'][j];b=a.copy();b[ids]+=np.interp(t,[333,335,336,337,367],[0,0,1,0,0])*v;old=crossing_pairs(a,faces,aff);new=crossing_pairs(b,faces,aff);bad.extend((float(t),p) for p in sorted(new-old))
 moving={int(ids[k]):k for k in np.flatnonzero(np.linalg.norm(v,axis=1)>1e-7)};freeze=sorted({int(x) for _,pair in bad for face in pair for x in faces[face] if int(x) in moving});log.append(dict(iteration=iteration,new_pairs=len(bad),witnesses=[(t,list(pair)) for t,pair in bad],frozen=freeze))
 if not bad:break
 if iteration==8 or not freeze:break
 for k in freeze:v[moving[k]]=0
active=np.linalg.norm(v,axis=1)>1e-7;ids=ids[active];v=v[active];d.update(id='upper-ridge-constraint-projection',fields=[dict(id='constraint-projected-ridge',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=field['knots'])]);(r/'results/horse416/cases/c293.json').write_text(json.dumps(d,indent=2)+'\n');strength={str(k):float(np.linalg.norm(v[list(ids).index(k)])) if k in ids else 0 for k in d['seeds']};report=dict(iterations=log,remaining_new_pairs=len(bad),active_vertices=len(ids),seed_deltas_m=strength,max_delta_m=float(np.linalg.norm(v,axis=1).max()) if len(v) else 0,scope='Finite numerical candidate; no anatomical, subdivision or visualpass.');(r/'results/horse416/root-proposal293.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
