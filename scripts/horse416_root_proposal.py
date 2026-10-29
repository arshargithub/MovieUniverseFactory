"""One proposed first-frame field; numerical evidence is not a visual pass."""
from pathlib import Path
from collections import deque
import json,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');case_source=json.loads((r/'results/horse416/root-region-projected.json').read_text());seeds=sorted(set(v for q in case_source['rows'][:3] for v in q['ids']));n=len(z['basis']);edges=z['edges'];adj=[[] for _ in range(n)]
for a,b in edges:adj[a].append(b);adj[b].append(a)
d=np.full(n,1000,int);todo=deque()
for k in seeds:d[k]=0;todo.append(k)
while todo:
 u=todo.popleft()
 if d[u]>=6:continue
 for v in adj[u]:
  if d[v]>d[u]+1:d[v]=d[u]+1;todo.append(v)
w=np.maximum(0,1-d/6.)**2;w[z['basis'][:,2]<1.03]=0.;degree=np.bincount(edges.ravel(),minlength=n);i=list(z['times']).index(336);a=z['posed'][i].astype(float);q=a.copy()
def lap(x):
 out=np.zeros_like(x);np.add.at(out,edges[:,0],x[edges[:,1]]);np.add.at(out,edges[:,1],x[edges[:,0]]);return out/np.maximum(degree[:,None],1)-x
for _ in range(20):q+=.48*w[:,None]*lap(q);q-=.49*w[:,None]*lap(q)
v=q-a;ids=np.flatnonzero(np.linalg.norm(v,axis=1)>1e-7);v=v[ids];assert 1<=len(ids)<=800 and np.linalg.norm(v,axis=1).max()<.14
case=dict(id='upper-ridge-local-smooth',control='targeted_root_smooth',target_frame=336,previous_frontier=335,fields=[dict(id='root-upper-ridge',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=[[333,0],[335,0],[336,1],[337,0],[367,0]])],scope='One explicitpose-dependent corrective atfirstframe, exactprojected-upperridge neighborhood; originalrig/restmesh/weights unchanged. Followingframes remainunqualified.',seeds=seeds)
casepath=r/'results/horse416/cases/c291.json';casepath.write_text(json.dumps(case,indent=2)+'\n');faces=z['triangles'];mask=np.zeros(n,bool);mask[ids]=1;affected=mask[faces].any(1);rows=[]
for j,t in enumerate(z['times']):
 if 335<=t<=337:
  before=z['posed'][j];after=before.copy();after[ids]+=np.interp(t,[333,335,336,337,367],[0,0,1,0,0])*v;old=crossing_pairs(before,faces,affected);new=crossing_pairs(after,faces,affected);rows.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old)))
out=dict(seeds=seeds,vertices=len(ids),max_delta_m=float(np.linalg.norm(v,axis=1).max()),seed_deltas_m={str(k):float(np.linalg.norm(q[k]-a[k])) for k in seeds},crossings=rows,scope='Prospective source-cage warning only; actualnative subdivision and visual judgment mandatory.');(r/'results/horse416/root-proposal291.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
