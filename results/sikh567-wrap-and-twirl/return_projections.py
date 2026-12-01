from pathlib import Path
import json,numpy as np
d=Path('results/sikh567-wrap-and-twirl')
def cam(key):
    return np.array(json.loads(next(Path('.runtime/factory-native').glob('*c289-twirlreliefbase567-'+key+'/frames.json')).read_text())['frames'][0]['camera_matrix'])
scale=768/(3.82*1.15)
f,l,r=(cam(k) for k in ('front','left','right'))
z0=np.load(d/'profile-curl-surface.npz')['depth']
def skin(x,y):
    return z0[np.clip(np.rint(y-396).astype(int),0,85),np.clip(np.rint(x-266).astype(int),0,234)]
def project(source,view):
    w=f[:3,3]+np.stack((source[:,0]-384,384.-source[:,1],source[:,2]),axis=-1)@f[:3,:3].T/scale
    p=(w-view[:3,3])@view[:3,:3]*scale
    return np.column_stack((384.+p[:,0],384.-p[:,1]))
if __name__=='__main__':
    p=np.load(d/'twirl-triangulated.npz')
    for which,sign in [('left',-1),('right',1)]:
        a=p[which].copy()
        a[:,0]+=sign*(8.2 if sign<0 else 2.8)*np.linspace(0,1,len(a))**5
        a[:,1]+=1.1*np.linspace(0,1,len(a))**5
        bare=skin(*a[:,:2].T);a[:,2]=np.clip(a[:,2],bare+4.,bare+(39 if sign<0 else 33))
        print(which)
        for key,v in zip(['front','left','right'],[f,l,r]):
            print(key,project(a,v)[4:].round(1).tolist())
