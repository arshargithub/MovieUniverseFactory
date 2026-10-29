"""Protect observed new-contact witnesses while retaining the upper-ridge goal."""
from pathlib import Path
from collections import deque
import numpy as np,json
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');d=json.loads((r/'results/horse416/cases/c291.json').read_text());f=d['fields'][0];ids=np.array(f['vertex_ids']);v=np.array(f['vectors_m']);pairs=json.loads((r/'results/horse416/root-crossing-witness291.json').read_text());guard={i for pair in pairs for face in pair for i in face['vertices'] if i in set(ids)};adj=[[] for _ in range(len(z['basis']))]
for a,b in z['edges']:adj[a].append(b);adj[b].append(a)
dist=np.full(len(adj),1000,int);todo=deque()
for u in guard:dist[u]=0;todo.append(u)
while todo:
 u=todo.popleft()
 if dist[u]>=2:continue
 for k in adj[u]:
  if dist[k]>dist[u]+1:dist[k]=dist[u]+1;todo.append(k)
factor=np.where(dist[ids]==0,0,np.where(dist[ids]==1,.5,1));v=v*factor[:,None];active=np.linalg.norm(v,axis=1)>1e-7;ids=ids[active];v=v[active];d.update(id='upper-ridge-contact-aware',fields=[dict(id='protected-ridge',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=f['knots'])]);(r/'results/horse416/cases/c292.json').write_text(json.dumps(d,indent=2)+'\n');faces=z['triangles'];mask=np.zeros(len(adj),bool);mask[ids]=1;aff=mask[faces].any(1);rows=[]
for j,t in enumerate(z['times']):
 if 335<=t<=337:
  a=z['posed'][j];b=a.copy();b[ids]+=np.interp(t,[333,335,336,337,367],[0,0,1,0,0])*v;old=crossing_pairs(a,faces,aff);new=crossing_pairs(b,faces,aff);rows.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old),pairs=[list(p) for p in sorted(new-old)]))
out=dict(protected_vertices=sorted(guard),active_vertices=len(ids),max_delta_m=float(np.linalg.norm(v,axis=1).max()),seed_deltas_m={str(k):float(np.linalg.norm(v[list(ids).index(k)])) if k in ids else 0 for k in d['seeds']},crossings=rows,scope='Plannedcage-only preflight; no artisticpass, no assumptions from total intersection counts.');(r/'results/horse416/root-proposal292.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
