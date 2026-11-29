"""Fit the short growth under the lower lip to the recurring rider's actual chin."""
import json
import numpy as np


def build(bpy, head, root, helpers, geometry):
    from mathutils import Matrix, Vector
    from mathutils.bvhtree import BVHTree
    camera_file=root/'.runtime/factory-native/sikh552-rider-face-turban-c166-skinroots166-front/frames.json'
    helpers.checked(camera_file,'e00aaa9886b4c6ab8a5e3404dc5b269be58591dbb0135df22f35ee0bc4a4dd7b')
    camera=np.array(json.loads(camera_file.read_text())['frames'][0]['camera_matrix'])
    scale=768/(3.82*1.15)
    world=np.array(head.matrix_world)
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    local=head.matrix_world.inverted_safe()@Matrix(camera.tolist())
    direction=(local.to_3x3()@Vector((0,0,-1))).normalized()
    count=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('MESH','CURVE'):
            continue
        if ob.name=='Beard | tapered sublabial growth':
            ob.hide_render=True
            continue
        pts,counts=geometry.surface(ob)
        transform=np.array(head.matrix_world.inverted_safe()@ob.matrix_world);inverse=np.linalg.inv(transform)
        p=pts[:,:3]@transform[:3,:3].T+transform[:3,3]
        view=(p@world[:3,:3].T+world[:3,3]-camera[:3,3])@camera[:3,:3]
        x=scale*view[:,0];y=384-scale*view[:,1]
        band=np.clip(1-abs((y-487)/28),0,1)
        weight=band**1.4*np.clip(1-(abs(x)/65)**2,0,1)**2
        weight*=np.clip((-.30-p[:,1])/.27,0,1)
        use=weight>.0001
        if not use.any():continue
        p[use,1]+=.088*weight[use]
        p[use,2]-=.041*weight[use]
        pts[use,:3]=p[use]@inverse[:3,:3].T+inverse[:3,3];geometry.assign(ob,pts,counts)
        count+=int(use.sum())
    hair=bpy.data.curves.new('Skin-rooted growth immediately below the lip','CURVE')
    hair.dimensions='3D';hair.bevel_depth=.0017;hair.bevel_resolution=0
    ob=bpy.data.objects.new('Beard | short chin transition',hair);bpy.context.scene.collection.objects.link(ob);ob.parent=head
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(557);t=np.linspace(0,1,8)
    for _ in range(4100):
        u=rng.uniform(-1,1);v=rng.uniform(0,1)
        x=384+u*(15+16*v)+rng.normal(0,1.1)
        y=470+21*v+4*abs(u)**1.65+rng.normal(0,1.0)
        origin=local@Vector(((x-384)/scale,(384-y)/scale,0))
        hit,n,_,_=skin.ray_cast(origin,direction,25)
        if hit is None:continue
        travel=local.to_3x3()@Vector(((3.5*u+rng.normal(0,1.4))/scale,-(7+16*v+rng.uniform(0,6))/scale,0))
        curve=np.array(hit)+t[:,None]*np.array(travel)+np.outer(.0015+.009*np.sin(np.pi*t),np.array(n))
        sp=hair.splines.new('POLY');sp.points.add(7);sp.material_index=int(rng.choice(4,p=[.18,.54,.25,.03]))
        sp.points.foreach_set('co',np.column_stack([curve,np.ones(8)]).astype('f').ravel())
        sp.points.foreach_set('radius',np.array([.32,.73,.84,.83,.69,.48,.26,.025],'f'))
    return dict(reference_volume=True,chin_window_points=count,skin_rooted_hairs=len(hair.splines))


def connect(bpy,head,root,h):
    """Grow the sublabial tuft onto the chin and into the existing lower coat."""
    from mathutils import Matrix,Vector
    from mathutils.bvhtree import BVHTree
    frame=root/'.runtime/factory-native/sikh552-rider-face-turban-c166-skinroots166-front/frames.json'
    h.checked(frame,'e00aaa9886b4c6ab8a5e3404dc5b269be58591dbb0135df22f35ee0bc4a4dd7b')
    camera=Matrix(json.loads(frame.read_text())['frames'][0]['camera_matrix'])
    local=head.matrix_world.inverted_safe()@camera
    direction=(local.to_3x3()@Vector((0,0,-1))).normalized()
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get());scale=768/(3.82*1.15)
    obj=bpy.data.objects['Beard | short chin transition'];hair=obj.data
    hair.splines.clear();hair.bevel_depth=.0018
    rng=np.random.default_rng(557173)
    t=np.linspace(0,1,13);envelope=np.sin(np.pi*t)
    for group in range(300):
        x=rng.normal(0,12)
        if abs(x)>35:continue
        y=471+.22*abs(x)+rng.uniform(-1,9)
        length=rng.uniform(30,63)
        drift=rng.uniform(-8,8)+x*.22
        for child in range(10):
            xx=x+rng.normal(0,1.4)+(drift+rng.normal(0,1.8))*t
            xx+=rng.uniform(.7,3.2)*np.sin(t*5+rng.uniform(-.5,.5))*envelope
            yy=y+rng.normal(0,1.6)+t*(length+rng.normal(0,3))
            points=[]
            for u,v,q in zip(xx,yy,t):
                ray=local@Vector((u/scale,(384-v)/scale,0))
                p,n,_,_=skin.ray_cast(ray,direction,25)
                if p is None:break
                # Follow the convex chin instead of continuing its root tangent
                # into the skin. The tip merges under the longer jaw fibres.
                points.append(np.array(p)+np.array(n)*(.003+.016*np.sin(q*np.pi)+.010*q))
            if len(points)!=len(t):continue
            sp=hair.splines.new('POLY');sp.points.add(len(t)-1)
            sp.points.foreach_set('co',np.column_stack((points,np.ones(len(t)))).astype('f').ravel())
            sp.points.foreach_set('radius',(rng.uniform(.63,1)*np.minimum(1,.22+9*t)*(1-t**2.1)).astype('f'))
            sp.material_index=int(rng.choice(4,p=[.10,.41,.40,.09]))
    return dict(reference_volume=True,skin_following_chin_fibres=len(hair.splines))
