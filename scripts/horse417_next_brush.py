from pathlib import Path
import json,sys,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
from movie_factory import production_knowledge as p
r=Path(__file__).resolve().parents[1];cycle=int(sys.argv[1]);frame=int(sys.argv[2]);previous_case=sys.argv[3];previous_native=sys.argv[4];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');case=json.loads((r/previous_case).read_text());maskcase=json.loads((r/'results/horse417/cases/c300.json').read_text());m=maskcase['fields'][0];ids=np.array(m['vertex_ids']);weight=np.zeros(22514);weight[ids]=np.array(m['vectors_m'])[:,0]/.045;edges=z['edges'];degree=np.bincount(edges.ravel(),minlength=22514);a=z['posed'][list(z['times']).index(frame)].astype(float);q=a.copy()
for _ in range(24):
 avg=np.zeros_like(q);np.add.at(avg,edges[:,0],q[edges[:,1]]);np.add.at(avg,edges[:,1],q[edges[:,0]]);avg/=np.maximum(degree[:,None],1);q+=.4*weight[:,None]*(avg-q)
v=(q-a)[ids];new=dict(id=f'root-smooth-{frame}',vertex_ids=ids.tolist(),vectors_m=v.tolist(),knots=[[276,0],[frame-1,0],[frame,1],[frame+1,0],[367,0]]);oldfields=case['fields'];newfields=oldfields+[new];assert len(newfields)<=8 and np.linalg.norm(v,axis=1).max()<.14
case.update(id=f'chronological-root-through{frame}',target_frame=frame,previous_frontier=frame-1,fields=newfields,previous_cages=dict(path=previous_native,sha256=p.file_hash(r/previous_native)),hypothesis=f'The locallysuccessful316 smoothing can supply an initial manualbrush for{frame}; actualnewpose and transitions must independently pass. Earlierfield vectors/keys are immutable.')
outdir=r/'results/horse417/cases';(outdir/f'c{cycle}.json').write_text(json.dumps(case,indent=2)+'\n');faces=z['triangles'];mask=np.zeros(22514,bool);mask[ids]=1;aff=mask[faces].any(1);rows=[]
def field_at(fields,t):
 d=np.zeros((22514,3),np.float32)
 for f in fields:
  k=np.array(f['knots']);d[np.array(f['vertex_ids'])]+=np.interp(t,k[:,0],k[:,1])*np.array(f['vectors_m'])
 return d
for j,t in enumerate(z['times']):
 if frame-1<=t<=frame+1:
  before=z['posed'][j]+field_at(oldfields,t);after=z['posed'][j]+field_at(newfields,t);old=crossing_pairs(before,faces,aff);next=crossing_pairs(after,faces,aff);rows.append(dict(frame=float(t),old=len(old),new=len(next),introduced=len(next-old),pairs=[list(k) for k in sorted(next-old)]))
out=dict(frame=frame,vertices=len(ids),max_model_displacement=float(np.linalg.norm(v,axis=1).max()),controls=rows,scope='Cagepreflight against retainedpreviousfields; actualnativeprefix equality and allviewform mandatory.');(r/f'results/horse417/proposal{cycle}.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
