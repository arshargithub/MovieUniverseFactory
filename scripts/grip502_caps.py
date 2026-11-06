"""Source cap regions selected from actual509orthographic images, not a guessed axis."""
exec(open('scripts/grip502_source_planes.py').read().split('bins=')[0])
rows=[]
for label,mask in [('front',(centres[:,0]>80)&(centres[:,1]>165)),('back',(centres[:,0]<10)&(centres[:,1]<122))]:
 b=np.round(N[mask]/.12).astype(int);uu,ii=np.unique(b,axis=0,return_inverse=True);score=np.bincount(ii,weights=area[mask]);ids=np.flatnonzero(mask)
 results=[]
 for k in score.argsort()[-5:][::-1]:
  sel=ids[ii==k];q=centres[sel];n=(N[sel]*area[sel,None]).sum(0);n/=np.linalg.norm(n);results.append(dict(normal=n.tolist(),centre=np.average(q,axis=0,weights=area[sel]).tolist(),area=float(score[k]/2),count=len(sel)))
 print(label,results[:3]);rows.append(dict(region=label,results=results))
Path('results/grip502-fist/research/cap-regions509.json').write_text(json.dumps(rows,indent=2)+'\n')
