"""One registered cloth relaxation per wearing state on the same measured cotton cut."""
import numpy as np

def state(bpy,scene,crown,seed,covered,helpers,chart,garment,output):
    from mathutils import Vector
    n,m,_=seed.shape;matrix=np.asarray(crown.matrix_world);L=matrix[:3,:3];o=matrix[:3,3]
    def world(q):return q@L.T+o
    temp=bpy.data.scenes.new('Mounted shamla fitting');win=bpy.context.window
    temp.render.fps=30;temp.gravity=(0,0,-9.81)
    obs=[]
    def obstacle(label,pts,faces):
        ob=helpers.mesh_object(bpy,temp,label,world(pts).tolist(),faces)
        ob.modifiers.new('Contact surface','COLLISION');ob.collision.thickness_outer=.001;ob.collision.thickness_inner=.001
        ob.collision.use_culling=False;ob.collision.cloth_friction=8;obs.append(ob)
    if covered:
        packing=np.load(output/'posed-facial-envelope.npz')
        a,z=np.meshgrid(packing['angle'],packing['z']);r=packing['radius'].copy()
        # Dilate across fine curls and bridge the sparse ends.
        r=np.maximum.reduce([r,np.roll(r,1,axis=0),np.roll(r,-1,axis=0),np.roll(r,1,axis=1),np.roll(r,-1,axis=1)])+.011
        shell=np.stack((r*np.sin(a),-r*np.cos(a),z),axis=-1)
        obstacle('Mounted facial hair and head',shell.reshape(-1,3),helpers.grid(*a.shape))
    else:
        for k in range(5):obstacle('Riding garment '+str(k),garment[f'v{k}'],garment[f'f{k}'].tolist())
    cloth=helpers.mesh_object(bpy,temp,'Cotton trial',world(seed.reshape(-1,3)).tolist(),helpers.grid(n,m))
    pins=cloth.vertex_groups.new(name='Held material')
    for j in range(n):
        for i in range(m):
            u=i/(m-1)
            # The turn into each turban opening is held. The visible
            # panels can actually redistribute tension over the face and shoulder.
            w=.17
            if j<11 or covered and j>65:w=1.
            elif covered:
                w+=.62*(u**7)*np.sin(np.pi*(j-10)/56)**2
                w+=.14*np.exp(-((u-.23)/.13)**2)
            else:
                w+=.20*np.exp(-((j-36)/9)**2)+.16*np.exp(-((u-.16)/.12)**2)
            pins.add([j*m+i],w,'REPLACE')
    cloth.shape_key_add(name='Worn guide')
    flat=cloth.shape_key_add(name='43.4 by 18 cm common cut')
    Y,X=np.meshgrid(np.linspace(0,4.95,n),np.linspace(0,2.05,m),indexing='ij')
    metric=world(np.stack((X,np.zeros_like(X),Y),axis=2).reshape(-1,3))
    flat.data.foreach_set('co',np.asarray(metric,'f').ravel());flat.value=0
    mod=cloth.modifiers.new('Settle a single cut','CLOTH')
    c=mod.settings;c.quality=11;c.mass=.001;c.air_damping=5
    c.tension_stiffness=80;c.compression_stiffness=70;c.shear_stiffness=30;c.bending_stiffness=.035
    c.vertex_group_mass=pins.name;c.pin_stiffness=1;c.rest_shape_key=flat
    coll=mod.collision_settings;coll.use_collision=True;coll.distance_min=.001
    coll.use_self_collision=True;coll.self_distance_min=.001;coll.self_friction=6;coll.collision_quality=6
    mod.point_cache.frame_start=1;mod.point_cache.frame_end=50;mod.point_cache.use_disk_cache=False
    temp.frame_start=1;temp.frame_end=50
    win.scene=temp
    try:
        for fr in range(1,51):
            temp.frame_set(fr);mesh=cloth.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
            xyz=np.empty(n*m*3,'f');mesh.vertices.foreach_get('co',xyz)
            ret=(xyz.reshape(n,m,3)-o)@np.linalg.inv(L).T
            if not np.all(np.isfinite(ret)) or abs(ret).max()>12:raise ValueError('MOUNTED_COMMON_CUT_DIVERGED')
        # Explicitly retain the sewn and terminal guides. Test the joining
        # courses after this transfer along with the rest of the posed sheet.
        ret[:11]=seed[:11]
        if covered:ret[66:]=seed[66:]
        return ret.astype('f')
    finally:
        win.scene=scene
        for ob in [cloth,*obs]:bpy.data.objects.remove(ob,do_unlink=True)
        bpy.data.scenes.remove(temp)
