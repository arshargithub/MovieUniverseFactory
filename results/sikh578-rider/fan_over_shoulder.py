"""Turn the gathered breadth across the shoulder so it widens only as it falls."""
from common_width_dressing import *
from bearing_on_coat import ray_gaps
def fan(q,degrees):
    j=np.arange(len(q));at=smooth((j-14)/14)*smooth((52-j)/20)
    angle=np.radians(degrees)*at
    p=q.copy();c=p.mean(1,keepdims=True)
    rel=q-c;cs=np.cos(angle)[:,None];sn=np.sin(angle)[:,None]
    p[:,:,0]=c[:,:,0]+cs*rel[:,:,0]-sn*rel[:,:,1]+.14*at[:,None]
    p[:,:,1]=c[:,:,1]+sn*rel[:,:,0]+cs*rel[:,:,1]-.065*at[:,None]
    return p
if __name__=='__main__':
    src=np.load(D/'common-breadth-release.npz')['released']
    for angle in (-32.,30.,-21.,20.,-14.):
        q=fan(src,angle);s=len(actual_crossings(q)[0]);print('angle',angle,s,flush=True)
        if s:continue
        p,shift=bank(q);cross=len(actual_crossings(p)[0])
        contacts=[len(contact(p,b)) for b in obstacles]
        print('bank',cross,contacts,'peak lift mm',round(shift.max()*87.72,1),flush=True)
        if not cross and not any(contacts):
            np.savez_compressed(D/'gathered-shoulder.npz',released=p.astype('f'));break
