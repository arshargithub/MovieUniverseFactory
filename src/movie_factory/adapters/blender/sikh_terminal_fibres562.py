"""Construct curling terminal filaments from the registered positive beard edge."""
import json
import numpy as np

def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)

def apply(bpy,head,root,h,geo):
    packet=root/'results/sikh562-groom/terminal-fibres.npz'
    h.checked(packet,'94325e8374b5ade9633028afe51bf69ded43152754da2a9992f3ff8aa4d42f7c')
    data=np.load(packet,allow_pickle=False);column=data['columns'];rim=data['edge']
    def edge(x):return np.interp(x,column,rim)
    cam=np.array(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json').read_text())['frames'][0]['camera_matrix'])
    axes,eye=cam[:3,:3],cam[:3,3];scale=768/(3.82*1.15);H=np.asarray(head.matrix_world);inv=np.linalg.inv(H)
    Z=np.full((129,132),-np.inf)
    owners=[]
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        pts,counts=geo.surface(ob);T=np.asarray(ob.matrix_world)
        proj=(pts[:,:3]@T[:3,:3].T+T[:3,3]-eye)@axes*scale
        x=384+proj[:,0];y=384-proj[:,1];z=proj[:,2];owners.append((ob,pts,counts,T,x,y))
        if ob.name=='Beard | irregular free curling boundary':continue
        i=np.rint((x-185)/3).astype(int);j=np.rint((y-383)/3).astype(int)
        ok=(i>=0)&(i<132)&(j>=0)&(j<129)
        np.maximum.at(Z,(j[ok],i[ok]),z[ok])
    for j,row in enumerate(Z):
        ok=np.isfinite(row)
        if ok.any():row[:]=np.interp(np.arange(len(row)),np.nonzero(ok)[0],row[ok])
        elif j:row[:]=Z[j-1]
    for j in reversed(range(len(Z)-1)):
        if not np.isfinite(Z[j]).all():Z[j]=Z[j+1]
    for _ in range(10):
        p=np.pad(Z,1,mode='edge');Z=(4*Z+p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/8
    def depth(x,y):
        u=np.clip((x-185)/3,0,130.99);v=np.clip((y-383)/3,0,127.99)
        i=u.astype(int);j=v.astype(int);f=u-i;g=v-j
        return (1-f)*((1-g)*Z[j,i]+g*Z[j+1,i])+f*((1-g)*Z[j,i+1]+g*Z[j+1,i+1])
    for ob,pts,counts,T,x,y in owners:
        e=edge(x);band=ease((y-558)/60)*ease((y-e+43)/29)
        if ob.name=='Beard | outer draped groups':
            # This translucent support already uses the source edge and must
            # stay registered to its textures.
            continue
        cutoff=e-10+3*np.sin(x*.097)+2*np.sin(x*.168)
        shift=band*np.maximum(0,y-cutoff)*(.85 if counts is None else .78)
        pts[:,:3]+=shift[:,None]*np.linalg.solve(T[:3,:3],axes[:,1])/scale
        geo.assign(ob,pts,counts)
    rng=np.random.default_rng(201562)
    c=bpy.data.curves.new('Jaw | terminal curled hairs','CURVE');c.dimensions='3D';c.bevel_depth=.0028;c.bevel_resolution=1
    obj=bpy.data.objects.new('Beard | hanging terminal curls',c);bpy.context.scene.collection.objects.link(obj);obj.parent=head
    levels=np.array([.007,.014,.023,.037,.053,.078,.104])
    for v in levels:
        mat=bpy.data.materials.new('Jaw | umber terminal hair');mat.use_nodes=True
        bs=mat.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(v,.81*v,.65*v,1);bs.inputs['Roughness'].default_value=.71;bs.inputs['Specular IOR Level'].default_value=.14;c.materials.append(mat)
    for guide,l in zip(data['paths'],data['pigment']):
        x,y=guide.T
        if rng.random()>ease((y[-1]-546)/57):continue
        t=np.linspace(0,1,len(x));axis=np.gradient(guide,axis=0);axis/=np.maximum(.1,np.linalg.norm(axis,axis=1))[:,None]
        normal=np.stack([-axis[:,1],axis[:,0]],axis=1)
        anchor=depth(x,np.minimum(y,edge(x)-13))
        start=rng.uniform(-7,-1);reach=rng.uniform(1,8);roll=rng.uniform(-3,3)
        zz=anchor+start+(reach-start)*ease(t/.52)-t**1.5*rng.uniform(2,12)+rng.uniform(1,4)*np.sin(roll+t*4.4)
        for _ in range(rng.integers(2,6)):
            amp=rng.uniform(.36,1.65);phase=rng.uniform(-3,3);twist=phase+t*rng.uniform(2.6,5.7)
            strand=guide+normal*(amp*np.sin(twist)+rng.normal(0,.26)+.9*t*t*np.cos(phase))[:,None]
            u,v=strand.T;z=zz+amp*np.cos(twist)
            end=rng.integers(len(t)-8,len(t)+1);s=np.linspace(0,1,end)
            w=eye+((u[:end]-384)[:,None]*axes[:,0]+(384-v[:end])[:,None]*axes[:,1]+z[:end,None]*axes[:,2])/scale
            vtx=w@inv[:3,:3].T+inv[:3,3]
            sp=c.splines.new('POLY');sp.points.add(end-1);sp.points.foreach_set('co',np.column_stack([vtx,np.ones(end)]).astype('f').ravel())
            sp.points.foreach_set('radius',(rng.uniform(.49,1.02)*(.46+.54*np.sin(s*np.pi))*(1-s**2.4)).astype('f'))
            sp.material_index=int(np.clip((l-12)/9+rng.integers(-1,2),0,len(levels)-1))
    return dict(registered_tip_fibres562=len(c.splines))
