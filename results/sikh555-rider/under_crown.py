"""Tuck the upper selvage under the actual outer wrap, and relax visible yarn bends."""
from lower_hem_clearance import conservative, support, B, B3
from face_wrap_fit import p, D, grid, pins, tip, fit, cloth_metric, np, sparse, proof, form_hits, crossings
from scipy.ndimage import gaussian_filter
from pathlib import Path

crown = np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy').reshape(175,321,3)[:110,:320]
angles = np.arange(384)*2*np.pi/384
levels = np.linspace(-1.,.98,132)
az = np.unwrap(np.arctan2(crown[:,:,0],-crown[:,:,1]),axis=1)
rad = np.linalg.norm(crown[:,:,:2],axis=2)
def angular(a,x):
    return np.interp(angles,a,x,period=2*np.pi)
edge = angular(az[0],crown[0,:,2])
outer = []
for level in levels:
    a = [np.interp(level,col[:,2],colaz) for col,colaz in zip(crown.swapaxes(0,1),az.T)]
    r = [np.interp(level,col[:,2],colr) for col,colr in zip(crown.swapaxes(0,1),rad.T)]
    outer.append(angular(a,r))
outer=np.array(outer)
A=sparse.vstack((sparse.eye(len(p.reshape(-1,3))),B),format='csr')
A3=sparse.kron(A,sparse.eye(3),format='csr')
station = A@np.repeat(np.arange(78),11)

def space(xyz):
    x,y,z=xyz.T;r=np.maximum(np.hypot(x,y),.01)
    av=(np.arctan2(x,-y)*len(angles)/(2*np.pi))%len(angles)
    zv=np.clip((z-levels[0])/(levels[1]-levels[0]),0,len(levels)-1.000001)
    i=av.astype(int);j=zv.astype(int);u=av-i;v=zv-j
    i2=(i+1)%len(angles)
    h=edge[i]*(1-u)+edge[i2]*u
    drda=((outer[j,i2]-outer[j,i])*(1-v)+(outer[j+1,i2]-outer[j+1,i])*v)*len(angles)/(2*np.pi)
    drdz=((outer[j+1,i]-outer[j,i])*(1-u)+(outer[j+1,i2]-outer[j,i2])*u)/(levels[1]-levels[0])
    roof=((1-u)*outer[j,i]+u*outer[j,i2])*(1-v)+((1-u)*outer[j+1,i]+u*outer[j+1,i2])*v
    # Extend the overhang slightly below its hem. This lets the cloth
    # emerge at the open bottom instead of puncturing successive wrap folds.
    return r,av,h,roof,drda,drdz
def overhead(q):
    xyz=A@q;x,y,z=xyz.T
    r,av,h,roof,da,dz=space(xyz)
    i=av.astype(int)
    margin=.042*np.clip(station/8,0,1)
    below=h-z-.025
    limit=roof-margin+2.7*np.maximum(0,below)
    ids=np.flatnonzero((r>limit)&(station>.01))
    da+=np.where(below>0,2.7*(edge[(i+1)%len(angles)]-edge[i])*len(angles)/(2*np.pi),0)
    dz-=np.where(below>0,2.7,0.)
    deriv=np.stack((-x/r-da*y/r**2,-y/r+da*x/r**2,dz),axis=1)[ids]
    j=sparse.coo_matrix((deriv.ravel(),(np.repeat(np.arange(len(ids)),3),(ids[:,None]*3+np.arange(3)).ravel())),shape=(len(ids),xyz.size)).tocsr()
    return j@A3,(r-limit)[ids]

def bends():
    rows=[];cols=[];vals=[];row=0
    for line in [*grid.T,*grid]:
        for a,b,c in zip(line,line[1:],line[2:]):
            l1,l2=np.linalg.norm(p.reshape(-1,3)[[b,c]]-p.reshape(-1,3)[[a,b]],axis=1)
            # Curvature in material space. Preserve the silhouette at the two
            # long free selvages with the same stencil as the interior.
            rows.extend([row]*3);cols.extend([a,b,c]);vals.extend([1/l1,-1/l1-1/l2,1/l2]);row+=1
    return sparse.kron(sparse.coo_matrix((vals,(rows,cols)),shape=(row,858)),sparse.eye(3),format='csr')
bend=bends()
def solve():
    q=np.load(D/'underjaw-turn.npz')['q'].astype(float)
    # Remove narrow kinks; retain the broad change of curvature around jaw and nose.
    target=gaussian_filter(q,(3.1,1.05,0),mode='nearest')
    target[0]=p[0];target[-1,-1]=tip
    # Natural upper edge follows the bridge and clears the eyelids; an edge should
    # never notch straight down at the transition from the cheek to the temple.
    shape=bend@target.ravel()
    for stiff,stages in [(.4,[(65,.20,.11,.08),(70,.12,.05,.04)]),(.22,[(75,.055,.012,.04)]),(.095,[(90,.022,.002,.03)]),(.038,[(90,.01,.0002,.018)]),(.012,[(130,.002,.00002,.01)])]:
        def contact(v):
            j,r=support(v,.019); h,k=overhead(v)
            return sparse.vstack((j,h*13,bend*stiff)),np.r_[r,k*13,(shape-bend@v.ravel())*stiff]
        q=fit(p,target,pins,contact,stages,q)
    print('Warp/weft and area',cloth_metric(p,q),'outer',max(overhead(q.reshape(-1,3))[1],default=0),'crossings',len(crossings(q)[0]),'contacts',form_hits(q,proof['fitting_form']))
    np.savez_compressed(D/'inside-crown.npz',q=q.astype('f'),rest=p.astype('f'))
if __name__=='__main__':solve()
