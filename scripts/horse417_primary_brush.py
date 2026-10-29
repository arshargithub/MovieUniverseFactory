"""One source-bound manual brush on the PRIMARY anteriorunderside at336."""
from pathlib import Path
from collections import deque
import json,numpy as np
from scipy.spatial import cKDTree
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');basis=z['basis'];edges=z['edges'];adj=[[] for _ in basis]
for i,j in edges:adj[i].append(j);adj[j].append(i)
rows=json.loads((r/'results/horse417/ray-witness339-frontledge.json').read_text())['rows'][:3];near=sorted(set(v for q in rows for v in q['hits'][0]['ids']));component=set(near);todo=deque(near)
while todo:
 i=todo.popleft()
 for j in adj[i]:
  if int(j) not in component:component.add(int(j));todo.append(int(j))
body=np.array(sorted(component));tree=cKDTree(basis[body]);mirrors=basis[near].copy();mirrors[:,0]*=-1;error,ix=tree.query(mirrors);far=body[ix];assert error.max()<.015
seeds=sorted(set(near+far.tolist()));dist=np.full(22514,1000,int);todo=deque(seeds)
for k in seeds:dist[k]=0
while todo:
 i=todo.popleft()
 if dist[i]>=7:continue
 for j in adj[i]:
  if dist[j]>dist[i]+1:dist[j]=dist[i]+1;todo.append(int(j))
w=.5*(1+np.cos(np.pi*np.minimum(dist,7)/7));taper=np.clip((basis[:,2]-1.03)/.10,0,1);w*=taper*taper*(3-2*taper);ids=np.flatnonzero(w>1e-6);v=w[ids,None]*np.array([[0,.030,.015]]);assert len(ids)<=800
case=dict(id='primary-anterior-underside336',target_frame=336,previous_frontier=335,fields=[dict(id='primary-ledgetuck',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=[[276,0],[335,0],[336,1],[337,0],[367,0]])],primary_witnesses=near,mirror_witnesses=far.tolist(),scope='Original80primaryanteriorledge, not lateralcrease cleanup. Single336frame, originalprefix unchanged;337..339 remainnextdefects.',hypothesis='Earlier280moved primarywitnesses only0.2–2mm; currentlateral201mask didnotcover them. A bounded explicit30mm posterior/15mm superior bilateral brush can retract firstsmall336ledge while preserving chestmass above and originalrig.',secondary_cleanup_retained='316..319derivatives preserved in history but not imposed on this primarysourcecontrol.')
(r/'results/horse417/cases/c308.json').write_text(json.dumps(case,indent=2)+'\n');mask=np.zeros(22514,bool);mask[ids]=True;aff=mask[z['triangles']].any(1);controls=[]
for j,t in enumerate(z['times']):
 if 335<=t<=337:
  a=z['posed'][j];b=a.copy();b[ids]+=np.interp(t,[335,336,337],[0,1,0])*v;old=crossing_pairs(a,z['triangles'],aff);new=crossing_pairs(b,z['triangles'],aff);controls.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old),pairs=[list(k) for k in sorted(new-old)]))
out=dict(frame=336,vertices=len(ids),max_model_displacement=float(np.linalg.norm(v,axis=1).max()),primary_witness_displacement={str(i):v[list(ids).index(i)].tolist() for i in near},mirror_match_max_error_m=float(error.max()),controls=controls,scope='Primarytissue coverage andcagepreflight only. Positive frontcontour/nativeallview form mandatory; no progress from secondarycrease change.');(r/'results/horse417/proposal308.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
