"""Embed each reference curl in the measured four-view native hair volume."""
import json
import numpy as np

def fit(bpy,root,h,geo):
    archive=root/'results/sikh562-groom/native-beard-occupancy.npz'
    h.checked(archive,'0448ab8c8ce9f4cc706a04d9cbfe31f4ce6fa87a764e1212ec21e924bc82f98f')
    maps=np.load(archive,allow_pickle=False)
    ob=bpy.data.objects['Beard | individually traced free curls']
    pts,cnt=geo.surface(ob);T=np.asarray(ob.matrix_world);scale=768/(3.82*1.15)
    n=int(cnt[0]);world=(pts[:,:3]@T[:3,:3].T+T[:3,3]).reshape(-1,n,3)
    for _ in range(2):
        world[:,1:-1]=.20*world[:,:-2]+.6*world[:,1:-1]+.20*world[:,2:]
    data=[]
    for view in ('front','profile','left','right'):
        C=np.array(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{view}/frames.json').read_text())['frames'][0]['camera_matrix'])
        mask=maps[view].astype('f');dy,dx=np.gradient(mask)
        data.append((C,mask,dx,dy))
    def projection(w,C):
        q=(w-C[:3,3])@C[:3,:3]*scale
        return 384+q[:,:,0],384-q[:,:,1]
    def at(a,x,y):
        ix=np.clip(x.astype(int),0,766);iy=np.clip(y.astype(int),0,766)
        u=np.clip(x-ix,0,1);v=np.clip(y-iy,0,1)
        return (1-u)*((1-v)*a[iy,ix]+v*a[iy+1,ix])+u*((1-v)*a[iy,ix+1]+v*a[iy+1,ix+1])
    allowed=np.interp(np.linspace(0,1,n),[0,.12,.33,.58,1],[-4.2,-2.5,2.4,5.7,6.7])
    original=world.copy();ids=np.arange(len(world))
    for _ in range(10):
        change=0.
        for C,mask,dx,dy in data:
            x,y=projection(world,C);err=at(mask,x,y)-allowed
            k=err.argmax(1);ex=np.maximum(0,err[ids,k]);change=max(change,float(ex.max()))
            gx=at(dx,x[ids,k],y[ids,k]);gy=at(dy,x[ids,k],y[ids,k])
            grad=gx[:,None]*C[:3,0]-gy[:,None]*C[:3,1]
            correction=-.92*np.minimum(ex,19)[:,None]*grad/np.maximum(.32,(grad*grad).sum(1))[:,None]/scale
            world+=correction[:,None,:]
        if change<.25:break
    # If a fragment cannot be attached credibly in every revealing view, it
    # does not contribute to this groom. Its original proof remains intact.
    bad=np.linalg.norm(world[:,0]-original[:,0],axis=1)*scale>24
    for C,mask,dx,dy in data:
        x,y=projection(world,C);sd=at(mask,x,y)
        bad|=(sd[:,0]>-2.1)|(np.max(sd,axis=1)>8.2)
    pts[:,:3]=(world.reshape(-1,3)-T[:3,3])@np.linalg.inv(T[:3,:3]).T;geo.assign(ob,pts,cnt)
    for sp,drop in zip(ob.data.splines,bad):
        if drop:sp.points.foreach_set('radius',np.zeros(len(sp.points),'f'))
    ob.data.bevel_depth*=.73
    for mat in ob.data.materials:
        m=mat.node_tree.nodes.get('Principled BSDF')
        if not m:continue
        b=m.inputs['Base Color'];b.default_value=(*[v*.68 for v in b.default_value[:3]],1)
        m.inputs['Specular IOR Level'].default_value=.075
    return {'attached_in_four_views':int((~bad).sum()),'unsupported_fibres_withheld':int(bad.sum())}
