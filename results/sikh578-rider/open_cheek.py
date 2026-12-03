"""Open the fine folds across the cheek in material coordinates, holding both ear fittings."""
import numpy as np
from source_route import D,smooth,hits
from fabric_proof import actual_crossings
import sys
sys.path.insert(0,'results/sikh574-cloth')
from obstacles import head_field,evaluate

def unfold(q,strength):
    out=q.copy();field,zs=head_field()
    for j in range(15,59):
        line=q[j].astype(float);d=np.diff(line,axis=0);base=line.mean(0)
        radial=base[:2]/np.linalg.norm(base[:2]);tangent=np.array([-radial[1],radial[0]])
        along=d[:,:2]@tangent
        dx=d[:,:2]@radial;dz=d[:,2]
        angle=np.arctan2(dz,dx)
        angle=np.where((dx<0)&(angle<0),angle+2*np.pi,angle)
        u=(np.arange(len(d))+.5)/len(d)
        t=strength*smooth((j-15)/15)*smooth((59-j)/13)
        # Let the lower half unfold. Keep one overlapping return below
        # the higher cheek instead of five equal horizontal pleats.
        wave=.71+.19*np.sin(2*np.pi*(u+.06+j*.001))+.07*np.cos(4*np.pi*u)
        end=angle+(np.pi/2-angle)*t*wave
        arc=np.hypot(dx,dz)
        delta=np.c_[(np.cos(end)*arc)[:,None]*radial+along[:,None]*tangent,np.sin(end)*arc]
        folded=np.vstack([np.zeros(3),np.cumsum(delta,0)])
        folded[:,:2]+=base[:2]-folded[:,:2].mean(0)
        folded[:,2]+=line[-1,2]-folded[-1,2]
        # Carry a complete section over the face in one piece.
        clearance=evaluate(folded,field,zs)[0].max()+.055
        folded[:,:2]+=max(0,clearance)*radial
        out[j]=folded
    return out
if __name__=='__main__':
    source=np.load(D/'turned-weft-388.npz')['covered']
    for strength in (.99,.87,.74):
        trial=unfold(source,strength)
        width=np.linalg.norm(np.diff(trial,axis=1),axis=2).sum(1)*87.72
        length=np.linalg.norm(np.diff(trial,axis=0),axis=2).sum(0)*87.72
        cross=len(actual_crossings(trial)[0])
        print(strength,cross,'lengths (mm)',np.percentile(length,[0,50,100]).round(1),'width (mm)',width.min(),width.max(),'central depth/height',np.ptp(trial[39],axis=0)*87.72,flush=True)
        if not cross:
            np.savez_compressed(D/'open-face-folds.npz',covered=trial);break
