"""Join the tensioned cheek panel to the existing sound root without a foldback."""
from tensioned_wrap import *
from face_wrap_fit import unfolding
def main():
    clean=np.load(D/'covered-selvage.npz')['q'].astype(float)
    before=np.load(D/'tensioned-wrap.npz')['q'].astype(float)
    a=smooth((t-.11)/.19)[:,None,None]
    q=before*a+clean*(1-a)
    target=q.copy()
    shape=bend@gaussian_filter(q,(2.,.60,0),mode='nearest').ravel()
    margin=(.14+.14*np.sin(w*np.pi)**.8+.32*(1-smooth(t/.25))[:,None]+.10*smooth((t-.84)/.16)[:,None]).ravel()
    margin[0:11]=1.
    for s,it in ((.11,95),(.055,105),(.014,120),(.003,130),(.00015,150)):
        def safe(v):
            a,b=obstacle(v,field,.034,free);c,d=cells(v,field);e,f=overhead(v);h,k=outside(v,margin)
            j,r=unfolding(v);ids=r>.19
            return sparse.vstack((a*6,c*6,e*12,h*5,bend*s,j[ids]*.4)),np.r_[b*6,d*6,f*12,k*5,(shape-bend@v.ravel())*s,(r[ids]-.19)*.4]
        q=fit(p,target,pins,safe,[(it,s/3,s*s,.014)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']),max(overhead(q.reshape(-1,3))[1],default=0))
    np.savez_compressed(D/'bridge-fold.npz',q=q.astype('f'),rest=p.astype('f'))
if __name__=='__main__':main()
