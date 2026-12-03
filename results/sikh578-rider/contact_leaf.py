"""Lower the new turned leaf onto the actual pitched shoulder before bridging its fittings."""
from bearing_on_coat import ray_gaps, smooth
from bridged_hardware import bridge,np,D,actual_crossings,obstacles,contact
def contact_leaf(q):
    gap,directions=ray_gaps(q);j=np.arange(len(q))
    relax=smooth((j-21)/6)*smooth((54-j)/8)
    travel=np.clip(gap-.021,0,.16)*relax
    travel=np.min(travel[:,None]+.022*abs(j[:,None]-j),axis=0)
    q=q.copy();q[:,:,1:]+=travel[:,None,None]*directions[:,None]
    return bridge(q).astype('f')
if __name__=='__main__':
    original=np.load(D/'wardrobe-dressed-selvage.npz')['released']
    p=contact_leaf(original)
    for a in (1.,.8,.65,.50):
        q=original+a*(p-original)
        h=[contact(q,b).tolist() for b in obstacles];s=len(actual_crossings(q)[0])
        print(a,s,h,flush=True)
        if not s and not any(h):
            np.savez_compressed(D/'supported-turn.npz',released=q);break
