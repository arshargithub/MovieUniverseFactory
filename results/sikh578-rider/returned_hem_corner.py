"""Bend the low outside corner back onto the front leaf about a diagonal fabric crease."""
from fan_over_shoulder import np,D,actual_crossings,contact,obstacles,smooth
def corner(q,angular,station,span):
    q=q.copy()
    ii=np.linspace(0,1,q.shape[1]);jmax=len(q)-1
    # Fold line ends on the free hem; only the outer part of the cut turns back.
    cut=station+(jmax+1-station)*np.clip(ii/span,0,1)
    for i,c in enumerate(cut):
        if c>=jmax:continue
        j0=int(np.floor(c));delta=c-j0
        pivot=q[j0,i]*(1-delta)+q[j0+1,i]*delta
        # Cotton rides on the front face of this leaf. Rotate about a local
        # transverse crease, developing a soft roll onto the upper surface.
        tilt=.32;axis=np.array([1,0,-tilt]);axis/=np.linalg.norm(axis)
        for j in range(j0+1,jmax+1):
            t=j-c;phi=-np.radians(angular)*smooth(t/4.5)
            r=q[j,i]-pivot
            q[j,i]=pivot+np.cos(phi)*r+np.sin(phi)*np.cross(axis,r)+(1-np.cos(phi))*np.dot(r,axis)*axis
    return q.astype('f')
if __name__=='__main__':
    q=np.load(D/'gathered-shoulder.npz')['released']
    for deg,station,span in [(127,65,.45),(115,64,.48),(102,66,.44),(97,67,.40),(85,64,.5)]:
        p=corner(q,deg,station,span);h=len(actual_crossings(p)[0])
        w=np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72
        print(deg,station,span,'self',h,'terminal bias weft',np.round(w[-1],1),'gear',[len(contact(p,b)) for b in obstacles],flush=True)
        if not h:
            np.savez_compressed(D/'lifted-outer-leaf.npz',released=p);break
