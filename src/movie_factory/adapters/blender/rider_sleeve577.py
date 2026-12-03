"""Support a loose jacket at the deltoid through the two calibrated arm poses."""
import numpy as np


def build_shoulders(bpy, rig, coat, scene, times, pose_keys):
    from mathutils import Matrix
    mesh = coat.data
    rest = np.empty(len(mesh.vertices)*3, np.float32)
    mesh.vertices.foreach_get('co', rest)
    rest = rest.reshape(-1, 3).astype(float)
    from pathlib import Path
    import importlib.util,json
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    ids=np.arange(len(rest),dtype=int)
    root=next(q for q in Path(__file__).resolve().parents if (q/'MOVIE_FACTORY_3D_FEASIBILITY_SPEC.md').is_file())
    src=root/'.runtime/art-direction/sikh576-jacket/boho-top/mens_boho_top1elv.obj'
    polygons=[[int(v.split('/')[0])-1 for v in l.split()[1:]] for l in src.read_text().splitlines() if l.startswith('f ')]
    count=1+max(max(f) for f in polygons)
    spec=importlib.util.spec_from_file_location('fabric',Path(__file__).with_name('rider_fabric577.py'))
    fab=importlib.util.module_from_spec(spec);spec.loader.exec_module(fab)
    cloth=fab.Cloth(rest[:count],polygons)
    detail=rest-cloth.interpolate(rest[:count])
    anatomy=json.loads((root/'results/sikh575-body/body-faces.json').read_text())
    actor=bpy.data.objects['Sikh265 coherent MPFB male']
    witness={}
    positions = rest[ids]
    # Find how the armature actually maps local displacements. This includes
    # dual-quaternion skinning and all source weights, even in the armhole.
    coat.shape_key_add(name='Basis')
    probe = coat.shape_key_add(name='Fit calibration')
    keys=coat.data.shape_keys.key_blocks
    dg = bpy.context.evaluated_depsgraph_get()
    def posed():
        ob=coat.evaluated_get(dg)
        out=np.empty(len(ob.data.vertices)*3,np.float32)
        ob.data.vertices.foreach_get('co',out)
        return out.reshape(-1,3)[:len(rest)][ids].astype(float)
    corrections=[]
    for frame in times:
        scene.frame_set(frame)
        for key,m in pose_keys.get(str(frame),{}).items():
            rig.pose.bones[key].matrix_basis=Matrix(m)
        bpy.context.view_layer.update()
        observed=posed()
        deriv=[]
        for axis in range(3):
            shift=rest.copy()
            shift[ids,axis]+=.005
            probe.data.foreach_set('co',shift.astype('f').ravel())
            probe.value=1
            bpy.context.view_layer.update()
            deriv.append((posed()-observed)/.005)
            probe.value=0
            bpy.context.view_layer.update()
        delta=np.zeros_like(observed)
        for side in ('L','R'):
            bone=rig.pose.bones['upperarm01.'+side]
            pivot=np.array(bone.head); bind=np.array(bone.bone.head_local)
            d=positions-bind
            # A cap is supported over the ball of the shoulder. Its exterior
            # travels with the upper arm without collapsing into the socket.
            from mathutils import Vector
            sign=1 if side=='L' else -1
            restaxis=rig.data.bones['lowerarm01.'+side].head_local-bone.bone.head_local
            liveaxis=rig.pose.bones['lowerarm01.'+side].head-bone.head
            sq=restaxis.rotation_difference(liveaxis)
            axis=np.array(sq.axis)
            along=d@np.array(restaxis.normalized())
            def smooth(x):
                u=np.clip(x,0,1)
                return u*u*(3-2*u)
            swing=smooth((along+.085)/.215)*sq.angle
            # A tailored cap turns progressively from neckline to upper arm.
            # Rotate each cross-section about the shoulder without importing
            # forearm twist into its crest.
            q=d*np.cos(swing[:,None])+np.cross(axis,d)*np.sin(swing[:,None])+np.outer(d@axis,axis)*(1-np.cos(swing[:,None]))
            target=pivot+q
            mask=smooth((sign*positions[:,0]-.073)/.056)*smooth((positions[:,2]-1.355)/.090)
            mask*=1-smooth((along-.130)/.080)
            mask*=1-smooth((np.linalg.norm(d,axis=1)-.190)/.060)
            delta+=(target-observed)*mask[:,None]
        jac=np.stack(deriv,axis=2)
        base=observed+delta
        body=actor.evaluated_get(dg)
        into_rig=rig.matrix_world.inverted()@body.matrix_world
        skin=BVHTree.FromPolygons([tuple(into_rig@v.co) for v in body.data.vertices],anatomy)
        def collide(points,movable):
            for ix in np.flatnonzero(movable):
                point=Vector(points[ix])
                loc,normal,face,dist=skin.find_nearest(point,.085)
                if loc is None:continue
                penetration=.0035-(point-loc).dot(normal)
                if penetration>0:points[ix]+=np.array(normal)*min(penetration,.012)
        relaxed=cloth.solve(base[:count],collide)
        desired=cloth.interpolate(relaxed)+(jac@detail[...,None])[...,0]
        delta=desired-observed
        local=(np.linalg.pinv(jac)@delta[...,None])[...,0]
        a,b=cloth.edges.T
        natural=np.linalg.norm(rest[a]-rest[b],axis=1)
        witness[str(frame)]=dict(initial_p99=float(np.percentile(np.linalg.norm(base[a]-base[b],axis=1)/natural,99)),relaxed_p99=float(np.percentile(np.linalg.norm(relaxed[a]-relaxed[b],axis=1)/natural,99)))
        result=rest.copy();result[ids]+=local
        corrections.append(result.astype('f'))
    coat.shape_key_remove(probe)
    for i,(frame,correction) in enumerate(zip(times,corrections)):
        k=coat.shape_key_add(name='Tailored shoulder '+str(frame))
        k.data.foreach_set('co',correction.ravel())
        for j in range(max(0,i-1),min(i+2,len(times))):
            k.value=float(i==j);k.keyframe_insert('value',frame=times[j])
    return witness
