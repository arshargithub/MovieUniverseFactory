"""One current337 boundary-fairing control; exact retained336 field untouched."""
from pathlib import Path
import json,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');c=json.loads((r/'results/horse417/cases/c313.json').read_text());fld=c['fields'][-1];ids=np.array(fld['vertex_ids']);v=np.array(fld['vectors_m']);direction=np.array(c['camera_model_vector']);w=np.linalg.norm(v,axis=1)/np.linalg.norm(direction);full=np.zeros(22514);full[ids]=w;adj=[[] for _ in full]
for a,b in z['edges']:adj[a].append(b);adj[b].append(a)
# Fixed zero outside the currentowned134mask. Three scalar-fairing sweeps,
# no spatial growth into mixed arm tissue and no direction/amplitude search.
for _ in range(3):
 updated=full.copy()
 for k in ids:updated[k]=.5*full[k]+.5*np.mean(full[adj[k]])
 full=updated
newv=full[ids,None]*direction;fld.update(id='central337-soft-boundary',vectors_m=newv.tolist());c.update(id='primary337-faired-boundary',hypothesis='313oppositeangle shows patch-boundary ridge. Keep336exact, current337134selection/knots/directionfixed; threehalf-Laplacian scalarweight sweeps with exterior0 reduce boundarygradient without touching mixedarm tissue. Actualtipresponse and allviews decide.',boundary_control='3scalarweightfairing iterations, alpha.5, outside134zero; no vertexposition smoothing orwholeanatomyrebuild.',rejected_parent='results/horse417/cases/c313.json');(r/'results/horse417/cases/c314.json').write_text(json.dumps(c,indent=2)+'\n');aff=np.isin(z['triangles'],ids).any(1);rows=[]
for j,t in enumerate(z['times']):
 if not 335.5<=t<=338:continue
 a=z['posed'][j];b=a.copy()
 for field in c['fields']:
  k=np.array(field['knots']);b[field['vertex_ids']]+=np.interp(t,k[:,0],k[:,1])*np.array(field['vectors_m'])
 old=crossing_pairs(a,z['triangles'],aff);new=crossing_pairs(b,z['triangles'],aff);rows.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old),pairs=[list(p) for p in sorted(new-old)]))
out=dict(frame=337,vertices=len(ids),max_new_vector_m=float(np.linalg.norm(newv,axis=1).max()),core_ratio={str(k):float(full[k]/w[list(ids).index(k)]) for k in [6632,22383,6810]},controls=rows,scope='Single boundaryprofile control;336field byte-for-byte retained. Nativeactualprefix andallview positiveform mandatory.');(r/'results/horse417/proposal314.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({**out,'controls':[{k:v for k,v in row.items() if k!='pairs'} for row in rows]}))
