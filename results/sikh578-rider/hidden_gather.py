"""Pay out a full-width folded selvage from the original 13 mm attachment."""
import json
import numpy as np
from pathlib import Path
from intercourse_fit import D,eased

def laced(points,width):
    edge=np.diff(points,axis=0)/3.
    length=np.linalg.norm(edge,axis=1)
    axis=edge/length[:,None]
    # Carry the little folds inward under the lower turn. The measured
    # camera-side head clearance at the original stitch exceeds 14 mm.
    inward=np.array([1.,0.,0.])-axis*axis[:,0:1]
    inward/=np.linalg.norm(inward,axis=1)[:,None]
    tangent=np.cross(axis,inward)
    depth=np.sqrt((width/30.)**2-length**2)[:,None]
    p=[points[0]]
    for i,a in enumerate(points[:-1]):
        p.extend([a+edge[i]+depth[i]*(.8660254*inward[i]+.5*tangent[i]),
                  a+2*edge[i]+depth[i]*(.8660254*inward[i]-.5*tangent[i]),points[i+1]])
    return np.array(p)

def unfold(q,starting,last):
    w=q.copy().astype(float)
    old=np.diff(starting,axis=0);old/=np.linalg.norm(old,axis=1)[:,None]
    for j in range(last):
        f=eased(j/last)
        r=q[j].astype(float);new=np.diff(r,axis=0)
        lengths=np.linalg.norm(new,axis=1);new/=lengths[:,None]
        ang=np.arccos(np.clip(np.sum(old*new,axis=1),-.9999999,.9999999))
        direction=(old*np.sin((1-f)*ang)[:,None]+new*np.sin(f*ang)[:,None])/np.sin(ang)[:,None]
        lens=(2.05/30.)*(1.-f)+lengths*f
        section=np.vstack([np.zeros(3),np.cumsum(direction*lens[:,None],axis=0)])
        mid=r.mean(0)+(1.-f)*(starting.mean(0)-q[0].mean(0))
        section+=mid-section.mean(0)
        w[j]=section
    w[0]=starting
    return w.astype('f')

def folded(face,release,last=22):
    src=Path('.runtime/factory-native/sikh552-rider-face-turban-c329-shamla574-dress/patch-evidence.json')
    orig=np.array(json.loads(src.read_text())['original_seam'])
    seam=laced(orig,2.05)
    return unfold(release,seam,last),unfold(face,seam,last),orig

if __name__=='__main__':
    from fabric_proof import actual_crossings
    a=np.load(D/'seated-bearing-377.npz')['released'];b=np.load(D/'two-sided-fit-384.npz')['covered']
    import fabric_proof
    base=fabric_proof.layout
    def layout(p):
        from movie_factory.adapters.blender.rider_fabric578 import grid
        return p.reshape(-1,3),grid(*p.shape[:2])
    fabric_proof.layout=layout
    for l in [14,19,23,28]:
        r,c,edge=folded(b,a,l)
        print(l,[(len(actual_crossings(p)[0]),np.round(np.linalg.norm(np.diff(p[:l+1],axis=1),axis=2).sum(1).min()*87.72,1)) for p in (r,c)],flush=True)
