"""Bounded source primitive extraction only; not anatomical/artistic fitting."""
exec(open('scripts/grip502_source_planes.py').read().split('bins=')[0])
rng=np.random.default_rng(502);ids=rng.choice(len(N),6000,replace=False,p=area/area.sum());q=centres[ids];norm=N[ids];best=[]
for t in range(5000):
 i,j=rng.choice(len(q),2,replace=False);ax=np.cross(norm[i],norm[j]);l=np.linalg.norm(ax)
 if l<.3:continue
 ax/=l
 if abs(ax[0])>.5:continue
 v=q[j]-q[i];v-=ax*(v@ax);nn=norm[j]-norm[i];nn-=ax*(nn@ax);radius=v@nn/(nn@nn)
 if not 10<radius<28:continue
 c=q[i]-radius*norm[i];d=q-c;along=d@ax;rad=d-np.outer(along,ax);dist=np.linalg.norm(rad,axis=1);cos=np.sum(rad*norm,axis=1)/np.maximum(dist,1e-9);mask=(abs(dist-radius)<.65)&(cos>.96)
 if mask.sum()<25:continue
 length=np.ptp(along[mask]);
 if length<50:continue
 score=int(mask.sum());best.append((score,radius,ax.copy(),c.copy(),length))
best.sort(key=lambda r:-r[0]);out=[dict(count=k,radius=float(r),axis=a.tolist(),point=c.tolist(),axial_extent=float(l)) for k,r,a,c,l in best[:8]];Path('results/grip502-fist/research/cylinders.json').write_text(json.dumps(dict(candidates=out,samples=5000,seed=502,limits='Inert source primitive hypothesis; not geometry modification, anatomy/artistic qualification or hand pose search.'),indent=2)+'\n');print(out[:4])
