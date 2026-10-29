"""Single ownership-aware replacement for the rejected primary308 field."""
from pathlib import Path
import json,numpy as np
from movie_factory.adapters.blender.anatomy_bind386 import crossing_pairs
r=Path(__file__).resolve().parents[1];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');c=json.loads((r/'results/horse417/cases/c308.json').read_text());fld=c['fields'][0];ids=np.array(fld['vertex_ids']);v=np.array(fld['vectors_m']);cols=[i for i,n in enumerate(z['group_names']) if 'breast' in str(n)];bw=z['weights'][:,cols].sum(1)
# Primarytip is breast-driven; inherited308 included forearm-driven skin.
# Smooth ownership falloff, not a hand-picked collision-pair deletion.
x=np.clip((bw[ids]-.30)/.55,0,1);ownership=x*x*(3-2*x);v*=ownership[:,None];keep=np.linalg.norm(v,axis=1)>1e-8;ids=ids[keep];v=v[keep];fld.update(vertex_ids=ids.tolist(),vectors_m=v.tolist(),id='breast-owned-primary-ledgetuck');c.update(id='primary336-breast-owned',hypothesis='308 touched foldedforearm-root tissue. Smoothbreast ownership separates primarychest correction from the foldingarm: retain fulltip437motion, taper435 and exclude predominantlylimb464. Same direction/target isolates ownership.',ownership='C1breastweight smoothstep .30..85; originalrig/deformingweights unchanged.',rejected_parent='results/horse417/cases/c308.json');dest=r/'results/horse417/cases/c309.json';dest.write_text(json.dumps(c,indent=2)+'\n');aff=np.isin(z['triangles'],ids).any(1);rows=[]
for j,t in enumerate(z['times']):
 if not 335<=t<=337:continue
 a=z['posed'][j];b=a.copy();b[ids]+=np.interp(t,[335,336,337],[0,1,0])*v;old=crossing_pairs(a,z['triangles'],aff);new=crossing_pairs(b,z['triangles'],aff);rows.append(dict(frame=float(t),old=len(old),new=len(new),introduced=len(new-old),pairs=[list(p) for p in sorted(new-old)]))
out=dict(frame=336,vertices=len(ids),max_model_displacement=float(np.linalg.norm(v,axis=1).max()),primary_witness_displacement={str(i):v[list(ids).index(i)].tolist() if i in ids else [0,0,0] for i in c['primary_witnesses']},controls=rows,scope='One distinct ownershiphypothesis; no native/artpass. Must compare actual primarycontour, not lateralcrease.');(r/'results/horse417/proposal309.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:val for k,val in out.items() if k!='controls'}));print([{k:v for k,v in row.items() if k!='pairs'} for row in rows])
