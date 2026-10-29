"""One connected central-sternal patch, grounded in actual336 silhouette owners."""
from pathlib import Path
from collections import deque
import json,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');basis=z['basis'];adj=[[] for _ in basis]
for i,j in z['edges']:adj[i].append(j);adj[j].append(i)
rows=json.loads((r/'results/horse417/silhouette336-witnesses.json').read_text());seeds=sorted({x['id'] for row in rows for x in row['vertices'][:2]});dist=np.full(len(basis),1000,int);todo=deque(seeds)
for k in seeds:dist[k]=0
while todo:
 i=todo.popleft()
 if dist[i]>=6:continue
 for j in adj[i]:
  if dist[j]>dist[i]+1:dist[j]=dist[i]+1;todo.append(int(j))
breast=z['weights'][:,[i for i,n in enumerate(z['group_names']) if 'breast' in str(n)]].sum(1);x=np.clip((breast-.7)/.2,0,1);own=x*x*(3-2*x);w=.5*(1+np.cos(np.pi*np.minimum(dist,6)/6))*own;ids=np.flatnonzero(w>1e-6);v=w[ids,None]*np.array([[0,.030,.015]]);assert len(ids)<=800
c=dict(id='primary336-central-sternal-outline',target_frame=336,previous_frontier=335,fields=[dict(id='central-sternal-ledgetuck',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=[[276,0],[335,0],[336,1],[337,0],[367,0]])],primary_witnesses=seeds,target_side='central-sternal-bilateral',scope='Actualcentralanterioroutline336 only. Lateralcreases/remainingphase unresolved; currentframebilateraloutline andothergeometry must be checked.',hypothesis='308..310interiorwitnesses missed medialkeel; actual336outline has xnear0 restvertices6632/22383/6810. A singleconnected breast-owned patch across thecenter retracts the actualprojectingcontour; .7..9 ownership falloff excludes elbow/forearm mixedtissue. No rig/key/weight changes.',source_localization='results/horse417/silhouette336-witnesses.json');(r/'results/horse417/cases/c311.json').write_text(json.dumps(c,indent=2)+'\n');aff=np.isin(z['triangles'],ids).any(1);controls=[]
for j,t in enumerate(z['times']):
 if not 335<=t<=337:continue
 a=z['posed'][j];b=a.copy();b[ids]+=np.interp(t,[335,336,337],[0,1,0])*v;old=crossing_pairs(a,z['triangles'],aff);new=crossing_pairs(b,z['triangles'],aff);controls.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old),pairs=[list(p) for p in sorted(new-old)]))
out=dict(frame=336,vertices=len(ids),central_witness_delta_m={str(k):v[list(ids).index(k)].tolist() if k in ids else [0,0,0] for k in [6632,22383,6810,442,3248]},max_model_displacement=float(np.linalg.norm(v,axis=1).max()),controls=controls,scope='Actualsilhouetteownership preflight, not artpass. Must observe changedoutline and smoothsupportedshape, not merely interior shading.');(r/'results/horse417/proposal311.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({**out,'controls':[{k:v for k,v in row.items() if k!='pairs'} for row in controls]}))
