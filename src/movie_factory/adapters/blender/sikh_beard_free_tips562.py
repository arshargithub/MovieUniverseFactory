"""Partition the distal lengths into uneven neighbouring locks with actual tapered spatial ends."""
import json
import numpy as np

def ease(v):
    t=np.clip(v,0,1);return t*t*(3-2*t)

def fit(bpy,head,root,geo):
    f,s=[np.asarray(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{v}/frames.json').read_text())['frames'][0]['camera_matrix']) for v in ('front','profile')]
    scale=768/(3.82*1.15);axes=np.array([f[:3,0],s[:3,0],-f[:3,1]])
    origin=np.array([384-f[:3,3]@axes[0]*scale,239-s[:3,3]@axes[1]*scale,384-f[:3,3]@axes[2]*scale])
    invbasis=np.linalg.inv(axes).T/scale
    def screen(ob):
        pts,cnt=geo.surface(ob);T=np.asarray(ob.matrix_world)
        return pts,cnt,T,(pts[:,:3]@T[:3,:3].T+T[:3,3])@axes.T*scale+origin
    def setpoints(ob,pts,cnt,T,v):
        pts[:,:3]=((v-origin)@invbasis-T[:3,3])@np.linalg.inv(T[:3,:3]).T;geo.assign(ob,pts,cnt)
    rng=np.random.default_rng(215562)
    ob=bpy.data.objects['Beard | hanging wavy lower growth']
    pts,cnt,T,v=screen(ob);n=int(cnt[0]);curve=v.reshape(-1,n,3)
    ends=curve[:,-1,:2].copy();seeds=[]
    for k in rng.permutation(len(ends)):
        xy=ends[k]
        if not seeds or np.min(np.sum((np.asarray(seeds)-xy)**2,axis=1))>rng.uniform(145,260):
            seeds.append(xy.copy())
    seeds=np.asarray(seeds);num=len(seeds)
    long=rng.uniform(-13.,8.,num);long[rng.random(num)<.22]+=rng.uniform(4,10)
    bend=rng.uniform(-np.pi,np.pi,num);radius=rng.uniform(2.2,5.5,num)
    def nearest(x):
        ids=[]
        for a in np.array_split(x,max(1,len(x)//1300)):
            ids.append(np.argmin(np.sum((a[:,None,:]-seeds)**2,axis=2),axis=1))
        return np.concatenate(ids)
    j=nearest(ends);t=np.linspace(0,1,n)[None,:];w=ease((t-.50)/.50)
    # Nearby shafts converge part way to their own lock, leaving air between
    # locks rather than producing a continuously trimmed beard fringe.
    delta=(seeds[j]-ends)*rng.uniform(.44,.69,(len(j),1))
    delta+=rng.normal(0,.62,(len(j),2))
    curve[:,:,:2]+=w[:,:,None]*delta[:,None,:]
    # Only some lock tips turn out of plane. Enough individual fibres end
    # early to expose true, narrowing lower branches within each lock.
    taper=rng.gamma(1.45,2.15,len(j))
    extension=long[j]-taper
    curve[:,:,2]+=extension[:,None]*w
    hook=ease((t-.72)/.28)
    curl=np.sin(hook*rng.uniform(1.15,2.65,(len(j),1)))
    length=radius[j]*np.where(extension>1,1.0,.62)
    u=np.stack([np.cos(bend[j]),np.sin(bend[j])],axis=1)
    curve[:,:,:2]+=curl[:,:,None]*length[:,None,None]*u[:,None,:]
    curve[:,:,2]-=(1-np.cos(hook*2))*length[:,None]*.46
    # The registered frontal lost width when the intermediate viewing plane
    # was tightened. Restore that width using only the free exterior lengths;
    # a partial shift in depth preserves the newly sloping three-quarter jaw.
    yy=curve[:,:,2];xx=curve[:,:,0]
    rows=[510,530,550,570,590,610,630,650,665,674,687]
    lo=np.interp(yy,rows,[241,244,250,256,267,280,296,315,329,352,373])
    hi=np.interp(yy,rows,[504,503,504,502,498,489,475,456,437,417,390])
    dx=-ease((lo+35-xx)/33)*np.interp(yy,rows,[8,9,10,10,14,15,16,17,17,10,3])
    dx+=ease((xx-hi+35)/33)*np.interp(yy,rows,[2,4,5,2,1,6,9,13,17,10,3])
    dx*=ease((t-.13)/.60)*ease((yy-514)/51)
    curve[:,:,0]+=dx;curve[:,:,1]-=.72*abs(dx)
    # A modest fraction of the longer groups finish beyond the undercoat.
    # The tips thin progressively rather than sharing one trimmed boundary.
    reach=3.8+np.maximum(0,long[j])*.53
    curve[:,:,2]+=reach[:,None]*w
    setpoints(ob,pts,cnt,T,curve.reshape(-1,3))
    # Record the original occupied length for each region, before tip edits.
    original_end=curve[:,-1,2]-extension-reach+(1-np.cos(2))*length*.46
    roof=np.array([np.quantile(original_end[j==k],.88) for k in range(num)])
    for layer in bpy.context.scene.objects:
        if layer==ob or layer.hide_render or not layer.name.startswith('Beard |') or layer.type not in ('MESH','CURVE'):continue
        p,counts,L,a=screen(layer);sel=np.flatnonzero(a[:,2]>552)
        if not len(sel):continue
        region=nearest(a[sel,:2]);d=roof[region]-a[sel,2]
        influence=ease((30-d)/27)*ease((a[sel,2]-552)/35)
        shift=influence*(3+np.maximum(0,-long[region])*.66)
        a[sel,2]-=shift
        setpoints(layer,p,counts,L,a)
    return {'spatial_terminal_locks':num,'fine_terminal_fibres':len(ends)}
