"""Physical controls for material carried around the face versus a straight interpolation.

These are unbound numerical diagnostics. No hand, time or figure performance is authored.
"""
import json
from pathlib import Path
import numpy as np
from fabric_proof import actual_crossings
from source_route import D,smooth

def arc(a,b,f,pull):
    polar=lambda p:(np.arctan2(p[:,:,0],-p[:,:,1]),np.linalg.norm(p[:,:,:2],axis=2))
    t0,r0=polar(a);t1,r1=polar(b)
    delta=(t1-t0+np.pi)%(2*np.pi)-np.pi
    angle=t0+delta*f;radius=r0*(1-f)+r1*f
    # Move the free end toward the observer as it comes out of the tuck.
    j=np.linspace(0,1,len(a))[:,None]
    radius+=pull*np.sin(np.pi*f)*smooth((j-.13)/.75)
    return np.stack([radius*np.sin(angle),-radius*np.cos(angle),a[:,:,2]*(1-f)+b[:,:,2]*f],axis=2)
if __name__=='__main__':
    ev=json.loads(next(Path('.runtime/factory-native').glob('*c400-mounted578-dress/patch-evidence.json')).read_text())
    a,b=[np.array(ev['native_render_paths'][k]) for k in ('released','covered')];rows=[]
    for name,pull in [('around_jaw',0),('hand_guided_4cm',4./8.772),('hand_guided_8cm',8./8.772)]:
        for f in (.75,.50,.25):
            q=arc(a,b,f,pull);w=np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*8.772
            rows.append(dict(path=name,tuck=f,self_pairs=len(actual_crossings(q)[0]),median_breadth_cm=round(float(np.median(w)),2)))
    (D/'c400-shamla/path-controls.json').write_text(json.dumps(rows,indent=2)+'\n');print(rows)
