import numpy as np,json
from pathlib import Path
rows=Path('.runtime/assets/grip502-smithsonian/right-hand.obj').read_text().splitlines();P=np.array([[float(x) for x in l.split()[1:4]] for l in rows if l.startswith('v ')]);F=np.array([[int(x.split('/')[0])-1 for x in l.split()[1:4]] for l in rows if l.startswith('f ')])
A,B,C=P[F[:,0]],P[F[:,1]],P[F[:,2]];N=np.cross(B-A,C-A);area=np.linalg.norm(N,axis=1);N/=np.maximum(area,1e-9)[:,None];centres=(A+B+C)/3
bins=np.round(N/.07).astype(int);unique,inv=np.unique(bins,axis=0,return_inverse=True);scores=np.bincount(inv,weights=area);out=[]
for idx in scores.argsort()[-12:][::-1]:
 mask=inv==idx;normal=(N[mask]*area[mask,None]).sum(0);normal/=np.linalg.norm(normal);q=centres[mask];d=q@normal;out.append(dict(normal=normal.tolist(),area_mm2=float(scores[idx]/2),centroid=np.average(q,axis=0,weights=area[mask]).tolist(),spread_mm=float(np.std(d)),bounds=[q.min(0).tolist(),q.max(0).tolist()]))
Path('results/grip502-fist/research/planes.json').write_text(json.dumps(out,indent=2)+'\n')
print([(i,round(r['area_mm2']),np.round(r['normal'],2).tolist(),np.round(r['centroid'],1).tolist(),round(r['spread_mm'],2)) for i,r in enumerate(out)])
