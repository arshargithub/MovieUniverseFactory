"""Keep the outside leaf forward as its selvage reverses around the shoulder."""
from gather_to_leaf import *
from scipy.ndimage import gaussian_filter1d
from bearing_on_coat import ray_gaps
def turn(first,amount):
    q=first.copy()
    j,u=np.indices(q.shape[:2])
    step=smooth((j-23)/12)*smooth((53-j)/15)
    q[:,:,1]-=amount*step*(1-smooth(u/14.))
    for k in range(23,54):
        row=q[k];vec=np.diff(row,axis=0)
        vec*=2.055/np.linalg.norm(vec,axis=1).sum()
        seq=np.vstack([row[0],row[0]+np.cumsum(vec,axis=0)])
        q[k]=seq+row.mean(0)-seq.mean(0)
    return q
if __name__=='__main__':
    q=np.load(D/'turned-leaf-study.npz')['released']
    for amt in (.12,.24,.40,.55,-.12,-.24):
        v=turn(q,amt);num=len(actual_crossings(v)[0]);print(amt,num,flush=True)
        if num==0:
            np.savez_compressed(D/'layback-on-shoulder.npz',released=v)
            break
