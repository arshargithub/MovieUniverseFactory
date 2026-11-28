from cloth_clearance import *
import argparse
conservative=maximum_filter(skin,size=(7,5),mode=('nearest','wrap'))
def support(q,buffer):
    j,v=relaxed(q);jc,vc=cells(q,conservative)
    use=vc>buffer
    return sparse.vstack((j,jc[use]*6)),np.r_[v,(vc[use]-buffer)*6]
if __name__=='__main__':
    q=np.load(D/'jaw-selvage.npz')['q'].astype(float)
    for buf in (0,.012,.025):
        q=fit(p,q,pins,lambda v:support(v,buf),[(120,.01,.002,.055),(120,.001,.00002,.021),(150,.0002,.000001,.008)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']),max(cells(q.reshape(-1,3),conservative)[1],default=0))
    np.savez_compressed(D/'underjaw-turn.npz',q=q.astype('f'),rest=p.astype('f'))
