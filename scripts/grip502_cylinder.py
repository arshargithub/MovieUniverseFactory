"""Inert source geometry: fit the visible cast handle end plane, not hand poses."""
exec(open('scripts/grip502_source_planes.py').read().split('bins=')[0])
a=np.array([-.14,.70,.70]);a/=np.linalg.norm(a);d=centres@a;mask=N@a>.94;lo,hi=d[mask].min(),d[mask].max();bins=np.arange(lo,hi+.5,.5);hist,_=np.histogram(d[mask],bins=bins,weights=area[mask]);peak=(bins[hist.argmax()]+bins[hist.argmax()+1])/2;cap=mask&(abs(d-peak)<1.5);q=centres[cap];c=np.average(q,axis=0,weights=area[cap]);_,_,v=np.linalg.svd((q-c)*np.sqrt(area[cap,None]));a=v[-1];a*=1 if a@np.array([-.14,.7,.7])>0 else -1
u=np.cross(a,[1,0,0]);u/=np.linalg.norm(u);v=np.cross(a,u);xy=np.column_stack([(q-c)@u,(q-c)@v]);# cap filled disk centroid, not a rim-only fit
rad=np.linalg.norm(xy,axis=1);r=float(np.quantile(rad,.99));out=dict(axis=a.tolist(),upper_cap_centre=c.tolist(),cap_radius_quantiles=np.percentile(rad,[50,90,95,99,100]).tolist(),area=float(area[cap].sum()/2),cap_faces=int(cap.sum()),scope='Source-handle geometry hypothesis only; inspect native source views before any target qualification.')
Path('results/grip502-fist/research/cylinder.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
