"""Turn one selvage back and lift alternate loose ply ends while preserving the cut width."""
import json
from pathlib import Path
import numpy as np
import sys
bend, curl, sign = map(float,sys.argv[1:])
d=Path('results/sikh574-cloth'); data=json.loads((d/'gravity-panel.json').read_text())
p=np.asarray(data['released']);original=p.copy()
s=np.linspace(0,1,len(p))
for r in range(29,len(p)):
    t=(r-29)/(len(p)-1-29);f=t*t*(3-2*t)
    # Outer doubled side returns behind the hanging front panel.
    for j in range(1,11):
        delta=original[r,j]-original[r,j-1]
        a=bend*f*np.array([-.40,.76,-.68,.86,-.64,-.25,.40,-.54,.38,-.41])[j-1]
        y,x=delta[1],delta[0]
        delta[:2]=[np.cos(a)*x-np.sin(a)*y,np.sin(a)*x+np.cos(a)*y]
        p[r,j]=p[r,j-1]+delta
    p[r,:,:2]+=original[r,:,:2].mean(0)-p[r,:,:2].mean(0)
# The hem lifts by curling towards the body: a smooth turn of the
# longitudinal tangent retains material. Adjacent plies turn by unequal amounts.
start=65;turn=np.radians([95,90,84,87,70,38,14,0,8,28,48])
for r in range(start+1,len(p)):
    before=original[r]-original[r-1]
    t=(r-start)/(len(p)-1-start);a=curl*t**1.35*turn
    p[r,:,2]=p[r-1,:,2]+before[:,2]*np.cos(a)
    p[r,:,1]+=sign*np.sum([(-original[k,:,2]+original[k-1,:,2])*np.sin(((k-start)/(len(p)-1-start))**1.35*curl*turn) for k in range(start+1,r+1)],axis=0)
    # Reproject each transverse edge on its original cut length.
    delta=np.diff(p[r],axis=0)
    delta*=.205/np.linalg.norm(delta,axis=1)[:,None]
    row=np.vstack((np.zeros(3),np.cumsum(delta,axis=0)))
    p[r]=row+p[r].mean(axis=0)-row.mean(axis=0)
data['released']=p.round(7).tolist()
out=Path('results/sikh575-body/shoulder-pattern.json');
from sys import path
path.insert(0,str(d))
from pattern_proof import measure
rest=np.load(d/'native-pattern.npz')['rest'];m=measure(rest,p,original)
if m['self_crossing_triangle_pairs']==0 and m['yarn_ratio'][0]>.89:
    out.write_text(json.dumps(data,separators=(',',':')))
print(bend,curl,sign,m['self_crossing_triangle_pairs'],m['width_range'],m['yarn_ratio'])
