"""Carry folded plies across the actual buckle at the same physical height."""
from buckle_clearance import np, D, obstacles, contact, actual_crossings
from movie_factory.adapters.blender.rider_fabric578 import layout
def bridge(q):
    vertices,faces=layout(q);tri=np.asarray([(f[0],f[i],f[i+1]) for f in faces for i in range(1,len(f)-1)])
    triangles=vertices[tri]
    p=np.concatenate([triangles[:,0]*(1-u-v)+triangles[:,1]*u+triangles[:,2]*v for u,v in ((0,0),(.33,.33),(.5,0),(0,.5),(.5,.5))])
    knots=np.linspace(-4.52,-1.60,130)
    needs=np.zeros(len(knots))
    for hardware in (obstacles[1],obstacles[3]):
        for t in hardware:
            delta=t[1:]-t[0]
            select=(p[:,0]>=t[:,0].min())&(p[:,0]<=t[:,0].max())&(p[:,2]>=t[:,2].min())&(p[:,2]<=t[:,2].max())
            if not select.any():continue
            pt=p[select]-t[0]
            det=delta[0,0]*delta[1,2]-delta[1,0]*delta[0,2]
            if abs(det)<1e-10:continue
            u=(pt[:,0]*delta[1,2]-pt[:,2]*delta[1,0])/det
            v=(pt[:,2]*delta[0,0]-pt[:,0]*delta[0,2])/det
            inside=(u>=0)&(v>=0)&(u+v<=1)
            rows=np.round((p[select,2]-knots[0])/(knots[1]-knots[0])).astype(int)
            inside&=(rows>=0)&(rows<len(knots))
            depth=pt[:,1]-u*delta[0,1]-v*delta[1,1]+.028
            np.maximum.at(needs,rows[inside],depth[inside])
    slope=.54
    shape=np.max(needs[:,None]-slope*abs(knots[:,None]-knots),axis=0).clip(0)
    q=q.copy();q[:,:,1]-=np.interp(q[:,:,2],knots,shape,left=shape[0],right=0)
    return q
if __name__=='__main__':
    q=bridge(np.load(D/'returned-leaf.npz')['released'])
    print('self',len(actual_crossings(q)[0]),'wardrobe',[len(contact(q,b)) for b in obstacles],flush=True)
    np.savez_compressed(D/'shoulder-turned-cotton.npz',released=q)
