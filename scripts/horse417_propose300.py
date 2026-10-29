"""Prepare one explicit frame316 groove-fill brush; cage preflight only."""
from pathlib import Path
from collections import deque
import json,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');a=z['posed'][list(z['times']).index(316)].astype(float);basis=z['basis'];edges=z['edges'];adj=[[] for _ in basis]
for i,j in edges:adj[i].append(j);adj[j].append(i)
# The nearest visible source-cage witnesses down the groove, not distalforeleg.
rows=json.loads((r/'results/horse417/ray-witness316.json').read_text())['rows'];seeds=sorted(set(i for q in rows[1:6] for i in q['hits'][0]['ids']));dist=np.full(len(basis),1000,int);todo=deque(seeds)
for k in seeds:dist[k]=0
while todo:
 i=todo.popleft()
 if dist[i]>=10:continue
 for j in adj[i]:
  if dist[j]>dist[i]+1:dist[j]=dist[i]+1;todo.append(j)
w=.5*(1+np.cos(np.pi*np.minimum(dist,10)/10));taper=np.clip((basis[:,2]-1.04)/.10,0,1);w*=taper*taper*(3-2*taper);xt=np.clip((basis[:,0]-.16)/.07,0,1);zt=np.clip((basis[:,2]-1.12)/.10,0,1);w*=xt*xt*(3-2*xt)*zt*zt*(3-2*zt)
# One hand-selected outward support vector in source model axes. It changes
# only this local posed skin, no source keys, weights, bones or global shape.
ids=np.flatnonzero(w>1e-6);v=np.zeros((len(ids),3));v[:,0]=.045*w[ids]
case=dict(id='frame316-upperroot-owned-support',hypothesis='Restrict the smooth support brush to visible lateral upperroot tissue; exclude the medial/lower witnesses that crossed in299 while retaining meaningful uppergroove support.',target_frame=316,previous_frontier=315,fields=[dict(id='visiblegroove-support',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=[[276,0],[315,0],[316,1],[317,0],[367,0]])],scope='First tentative rising-root corrective only. Earlierprefix unchanged; laterexistingfailures deferred. Actualnative shape and transition review required.',seeds=seeds)
assert len(ids)<=800 and np.linalg.norm(v,axis=1).max()<=.14
p=r/'results/horse417/cases';p.mkdir(exist_ok=True);(p/'c300.json').write_text(json.dumps(case,indent=2)+'\n');mask=np.zeros(len(basis),bool);mask[ids]=True;affected=mask[z['triangles']].any(1);controls=[]
for j,t in enumerate(z['times']):
 if 315<=t<=317:
  before=z['posed'][j];after=before.copy();after[ids]+=np.interp(t,[315,316,317],[0,1,0])*v;old=crossing_pairs(before,z['triangles'],affected);new=crossing_pairs(after,z['triangles'],affected);controls.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old),pairs=[list(x) for x in sorted(new-old)]))
out=dict(frame=316,seed=seeds,vertices=len(ids),max_model_displacement=float(np.linalg.norm(v,axis=1).max()),controls=controls,scope='Numericalcage preflight only, no nativeform proof. Newcrossings veto the proposedfield before rendering.');(r/'results/horse417/proposal300.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
