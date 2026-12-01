"""Smooth short puckers across broad indigo laps while retaining the fitted outline."""
import json
import numpy as np


def blur(values,sigma,axis):
    radius=int(np.ceil(3*sigma))
    offsets=np.arange(-radius,radius+1)
    w=np.exp(-.5*(offsets/sigma)**2);w/=w.sum()
    if axis==1:
        return sum(f*np.roll(values,i,axis=1) for i,f in zip(offsets,w))
    indices=np.arange(len(values))
    return sum(f*values[np.clip(indices+i,0,len(values)-1)] for i,f in zip(offsets,w))


def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'fa09f0778407283285aabb37809c55e3e1e08ea137a53406bcd291d1a1bb45f9')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    mesh=obj.data;keys=mesh.shape_keys.key_blocks
    poses=[]
    for key in keys:
        coords=np.empty((len(key.data),3),dtype='f')
        key.data.foreach_get('co',coords.ravel());poses.append(coords)
    count=175*321
    grid=poses[0][:count].reshape(175,321,3)
    values=grid[:,:320].astype(float)
    fair=blur(blur(values,4.2,1),2.4,0)
    # Filter the high-frequency displacement along the surface normal. Preserve
    # native UV registration and the cross section of the designed angular crest.
    side=np.roll(values,-1,axis=1)-np.roll(values,1,axis=1)
    normal=np.cross(side,np.gradient(values,axis=0))
    normal/=np.maximum(1e-9,np.linalg.norm(normal,axis=2,keepdims=True))
    depth=np.sum((fair-values)*normal,axis=2)
    # Broad fluctuations keep the existing lap volume. Attenuate local bumps only.
    depth-=blur(blur(depth,7.5,1),5,0)
    rows=np.arange(175)[:,None]
    w=np.clip((rows-5)/17,0,1)*np.clip((173-rows)/13,0,1)
    offset=normal*(np.clip(depth,-.028,.028)*w*.93)[:,:,None]
    delta=np.concatenate([offset,offset[:,:1]],axis=1).reshape(-1,3).astype('f')
    project=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for i in np.flatnonzero((np.linalg.norm(delta,axis=1)>.0005)&(grid.reshape(-1,3)[:,2]<1.82)):
        xx,yy,zz=poses[0][i]+delta[i];ray=Vector((float(xx),float(yy),0))
        if ray.length<.2:continue
        ray.normalize();hit=project.ray_cast(Vector((0,0,float(zz)))+3*ray,-ray,4)[0]
        if hit is not None:
            gap=hit.dot(ray)+.018-xx*ray.x-yy*ray.y
            if gap>0:delta[i]+=gap*np.asarray(ray)
    assert not np.any(delta[:321])
    for key,pose in zip(keys,poses):
        pose[:count]+=delta;key.data.foreach_set('co',pose.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel());mesh.update()
    mat=mesh.materials[0];sh=mat.node_tree.nodes.get('Principled BSDF')
    if sh is None:raise ValueError('COTTON_SHADER_REQUIRED')
    sh.inputs['Roughness'].default_value=.91
    sh.inputs['Specular IOR Level'].default_value=.035
    sh.inputs['Sheen Weight'].default_value=.025
    for node in mat.node_tree.nodes:
        if node.type=='BUMP':
            node.inputs['Strength'].default_value=min(node.inputs['Strength'].default_value,.055)
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,high_frequency_peak=float(np.max(abs(delta))),hem_change=0.)
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
