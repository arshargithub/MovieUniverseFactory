"""Test outer hair along each cloth face, including between the yarn intersections."""
from face_wrap_fit import *
from scipy.sparse import coo_matrix,kron,eye
from relax_warp import relaxed
nodes=np.stack((aa,bb,cc,dd),axis=2).reshape(-1,4)
fractions=((.25,.25),(.5,.5),(.75,.75),(.25,.75),(.75,.25))
ids=np.tile(nodes,(len(fractions),1));controls=[]
for t,u in fractions:
    controls.extend([[(1-t)*(1-u),t*(1-u),t*u,(1-t)*u]]*len(nodes))
B=coo_matrix((np.ravel(controls),(np.repeat(np.arange(len(ids)),4),ids.ravel())),shape=(len(ids),858)).tocsr()
B3=kron(B,eye(3),format='csr')
def cells(q,field=skin):
    x,y,z=(B@q).T;r=np.maximum(.00001,np.hypot(x,y));a=np.arctan2(x,-y)
    ai=(a*176/(2*np.pi))%176;zi=np.clip((z+3.34)/.026,0,len(skin)-1.00001)
    j=ai.astype(int);i=zi.astype(int);u=ai-j;v=zi-i
    F=field;L=F[i,j];R=F[i,(j+1)%176];T=F[i+1,j];S=F[i+1,(j+1)%176]
    hit=(1-v)*((1-u)*L+u*R)+v*((1-u)*T+u*S)
    gap=hit+.051-r
    # The fixed, sewn root is behind the ear. The actual garment hanging
    # below it and the nose/jaw span both participate in collision checking.
    take=np.flatnonzero((gap>0)&(ids[:,0]//11>2))
    da=(((1-v)*(R-L)+v*(S-T))*176/(2*np.pi))[take]
    dz=(((1-u)*(T-L)+u*(S-R))/.026)[take]
    xx,yy,rad=x[take],y[take],r[take]
    deriv=np.column_stack((xx/rad+da*yy/rad**2,yy/rad-da*xx/rad**2,-dz))
    jac=coo_matrix((deriv.ravel(),(np.repeat(np.arange(len(take)),3),(take[:,None]*3+np.arange(3)).ravel())),shape=(len(take),len(x)*3)).tocsr()
    return jac@B3,gap[take]
def all_contact(q):
    j,v=relaxed(q);jc,vc=cells(q)
    return sparse.vstack((j,jc*5)),np.r_[v,vc*5]
if __name__=='__main__':
    q=np.load(D/'jaw-wrapped.npz')['q'].astype(float)
    q=fit(p,q,pins,all_contact,[(140,.013,.006,.08),(200,.004,.0004,.021),(200,.001,.00001,.009),(160,.0002,.000001,.005)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']),max(cells(q.reshape(-1,3))[1],default=0))
    np.savez_compressed(D/'jaw-fitted-check.npz',q=q.astype('f'),rest=p.astype('f'))
