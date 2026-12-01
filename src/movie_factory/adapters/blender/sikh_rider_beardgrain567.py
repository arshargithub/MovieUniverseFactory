"""Carry the directional texture of the two real beard studies on the native hair volume."""
import json
import numpy as np


def apply(bpy, root, h, geom, head, source, variant):
    field=root/'results/sikh567-wrap-and-twirl/beard-flow-fields.npz'
    h.checked(field,'3643bae336f9041b43a51b425462e9a7336b6bb501e1a9b7ed6a89eb5332da9c')
    fields=np.load(field,allow_pickle=False)
    scale=768/(3.82*1.15)
    objects=[ob for ob in bpy.context.scene.objects if not ob.hide_render and ob.type in ('MESH','CURVE') and ob.name.startswith('Beard |')]
    world=[]
    for ob in objects:
        pts,_=geom.surface(ob);m=np.array(ob.matrix_world)
        world.append(pts[:,:3]@m[:3,:3].T+m[:3,3])
    world=np.concatenate(world);inv=np.linalg.inv(np.array(head.matrix_world))
    strand=bpy.data.curves.new('Loose surface hairs following the portrait brushwork','CURVE')
    strand.dimensions='3D';strand.bevel_depth=.00205;strand.bevel_resolution=1
    ob=bpy.data.objects.new('Beard | lightly separated outer locks',strand)
    bpy.context.scene.collection.objects.link(ob);ob.parent=head.parent;ob.matrix_world=head.matrix_world.copy()
    for mat in source.data.materials:strand.materials.append(mat)
    rng=np.random.default_rng(567295)
    for k in ('front','left','right'):
        p=root/f'.runtime/factory-native/sikh552-rider-face-turban-c289-twirlreliefbase567-{k}/frames.json'
        m=np.array(json.loads(p.read_text())['frames'][0]['camera_matrix'])
        q=(world-m[:3,3])@m[:3,:3]*scale
        x=np.rint(384.+q[:,0]).astype(int);y=np.rint(384.-q[:,1]).astype(int)
        ok=(x>=0)&(y>=0)&(x<768)&(y<768)
        depth=np.full((768,768),-1e6)
        np.maximum.at(depth,(y[ok],x[ok]),q[ok,2])
        for _ in range(4):
            near=np.pad(depth,1,mode='edge')
            depth=np.where(depth>-2100.,depth,np.maximum.reduce([near[:-2,1:-1],near[2:,1:-1],near[1:-1,:-2],near[1:-1,2:]]))
        for _ in range(2):
            layer=np.pad(depth,1,mode='edge')
            depth=np.where(np.minimum.reduce([layer[:-2,1:-1],layer[2:,1:-1],layer[1:-1,:-2],layer[1:-1,2:]])>-2100.,
                           (4*depth+layer[:-2,1:-1]+layer[2:,1:-1]+layer[1:-1,:-2]+layer[1:-1,2:])/8.,depth)
        f=fields['front' if k=='front' else 'left']
        for _ in range(4650 if k=='front' else 3000):
            xx=rng.uniform(240.,547.);yy=rng.uniform(464.,673.)
            if k!='front' and xx>435.:continue  # frontal hairs already cover the projected chin
            col=int(xx)-224;row=int(yy)-420
            if f[row,col,3]<.5:continue
            value=f[row,col,2]
            if value<.046 or value>.54 or rng.random()>min(1.,value*4.2):continue
            steps=int(rng.integers(10,24));path=[];dx0=0.;dy0=1.
            for j in range(steps):
                col=int(np.clip(xx-224,0,f.shape[1]-1));row=int(np.clip(yy-420,0,f.shape[0]-1))
                if f[row,col,3]<.5 and j<steps-2:break
                u=767.-xx if k=='right' else xx
                z=depth[int(yy),int(u)]
                if z<-2100. or (path and abs(z-path[-1][2])>8.):break
                path.append((u,yy,z))
                dx,dy=f[row,col,:2]
                dx0=.55*dx0+.45*dx;dy0=.55*dy0+.45*max(.28,dy)
                xx+=1.75*dx0;yy+=1.75*dy0
            if len(path)<7:continue
            a=np.array(path);t=np.linspace(0,1,len(a))
            a[:,2]+=rng.uniform(.4,2.7)+rng.uniform(.8,2.5)*np.sin(np.pi*t)
            w=m[:3,3]+np.column_stack((a[:,0]-384.,384.-a[:,1],a[:,2]))@m[:3,:3].T/scale
            xyz=w@inv[:3,:3].T+inv[:3,3]
            sp=strand.splines.new('POLY');sp.points.add(len(t)-1)
            sp.points.foreach_set('co',np.column_stack((xyz,np.ones(len(t)))).astype('f').ravel())
            sp.points.foreach_set('radius',(rng.uniform(.43,.86)*np.sin(np.pi*(.09+.9*t))**.6*(1-.55*t**2)).astype('f'))
            sp.material_index=int(np.clip(round(value*18.+rng.normal(1.,.8)),0,6))
    assert len(strand.splines)>900
    return len(strand.splines)
