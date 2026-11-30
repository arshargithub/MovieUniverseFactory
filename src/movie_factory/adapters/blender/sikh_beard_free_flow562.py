"""Seat genuine hair lengths inside the jaw and carry their curls through both reference projections."""
import json
import numpy as np

def ease(v):
    t=np.clip(v,0,1);return t*t*(3-2*t)

def fit(bpy,head,root,h,geo):
    packet=root/'results/sikh562-groom/lower-flow.npz'
    h.checked(packet,'ca3c70ed974d8044a51c3299603deb49f276b001db78663894bdaed3ea40c4e9')
    maps=np.load(packet,allow_pickle=False)
    obj=bpy.data.objects['Beard | hanging wavy lower growth']
    pts,cnt=geo.surface(obj);n=int(cnt[0])
    if np.any(np.asarray(cnt)!=n):raise ValueError('Unrecognized fibre point counts')
    front,side=[np.asarray(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{p}/frames.json').read_text())['frames'][0]['camera_matrix']) for p in ('front','profile')]
    scale=768/(3.82*1.15);axes=np.array([front[:3,0],side[:3,0],-front[:3,1]])
    org=np.array([384-front[:3,3]@axes[0]*scale,239-side[:3,3]@axes[1]*scale,384-front[:3,3]@axes[2]*scale])
    T=np.asarray(obj.matrix_world)
    p=((pts[:,:3]@T[:3,:3].T+T[:3,3])@axes.T*scale+org).reshape(-1,n,3)
    t=np.linspace(0,1,n)[None,:];y=p[:,:,2]
    def sample(field,x,y):
        i=np.clip(x.astype(int),0,field.shape[1]-2);j=np.clip(y.astype(int),0,field.shape[0]-2)
        u=np.clip(x-i,0,1);v=np.clip(y-j,0,1)
        return (1-v)*((1-u)*field[j,i]+u*field[j,i+1])+v*((1-u)*field[j+1,i]+u*field[j+1,i+1])
    for dim,name,offset in [(0,'front',0),(1,'side',59)]:
        raw=p[:,:,dim].copy();field=maps[name];flow=raw.copy()
        for k in reversed(range(n-1)):
            dy=y[:,k]-y[:,k+1];xx=flow[:,k+1]
            s1=sample(field,xx,y[:,k+1]-offset)
            s=sample(field,xx+.5*dy*s1,.5*(y[:,k]+y[:,k+1])-offset)
            draft=xx+s*dy
            # Keep existing clump differences and slight out-of-plane curl.
            flow[:,k]=draft*.88+(xx+raw[:,k]-raw[:,k+1])*.12
        correction=np.clip(flow-raw,-20,20)
        # The buried roots need no style displacement.
        p[:,:,dim]+=correction*ease(t/.28)*(.89 if dim==0 else .71)
    # Each bundle emerges from beneath the actual cortex at a different
    # distance. A varying zero-radius at the root also prevents a part line.
    a=np.arctan2(p[:,0,0]-380,128-p[:,0,1])
    phase=np.sin(8*a+1.5*np.cos(3*a))
    bury=(1-ease((t-.13)/(.65+.10*phase[:,None])))*(.34+.06*phase[:,None])
    p[:,:,0]-=(p[:,:,0]-380)*bury;p[:,:,1]-=(p[:,:,1]-126)*bury
    # Break the hem in 3D, in irregular groups, including the portions seen
    # through the front lengths. Each group keeps its original tip taper.
    depth=np.hypot((p[:,-1,0]-380)/130,(p[:,-1,1]-128)/90)
    phi=np.arctan2((p[:,-1,0]-380)/130,(128-p[:,-1,1])/90)
    up=2.8*np.sin(11*phi+4*depth+.8*np.cos(5*phi))+2.3*np.sin(17*phi-3*depth)+2
    p[:,:,2]-=up[:,None]*ease((t-.48)/.52)
    world=(p.reshape(-1,3)-org)@np.linalg.inv(axes).T/scale
    pts[:,:3]=(world-T[:3,3])@np.linalg.inv(T[:3,:3]).T;geo.assign(obj,pts,cnt)
    for i,sp in enumerate(obj.data.splines):
        val=np.empty(n,'f');sp.points.foreach_get('radius',val)
        val*=.09+.91*ease((t[0]+.01)/.33);sp.points.foreach_set('radius',val)
    return {'seated_source_flow_fibres':len(cnt)}
