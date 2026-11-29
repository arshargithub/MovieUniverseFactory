"""Localized, reversible relief fitted to the actor's ear landmarks."""
import numpy as np


def register_to_actor(bpy,head,root,h):
    """Restore the span and inner folds of the visible ear in its solved camera."""
    import json
    mesh=head.data
    reference=root/'.runtime/art-direction/sikh552-head/guides/fit-oblique.png'
    h.checked(reference,h.GUIDES[reference.name])
    camera=next(r for r in json.loads(head['mf_fit_views']) if r['source']==reference.name)
    m=np.array(camera['camera_world'])
    transform=np.array(head.matrix_world)
    p=np.array([v.co[:] for v in head.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices])
    mirrored=p.copy();mirrored[:,0]=np.abs(mirrored[:,0])
    view=(mirrored@transform[:3,:3].T+transform[:3,3]-m[:3,3])@m[:3,:3]
    factor=450*camera['focal_mm']/(-36*view[:,2])
    u=225+factor*view[:,0];v=225-factor*view[:,1]
    def fade(x):
        t=np.clip(x,0,1);return t*t*(3-2*t)
    # Screen-space extents corresponding to the 450-pixel matched portrait.
    # Fall off on the attached side, keeping the cheek and cranium fixed.
    centre=335-.20*(v-195)
    inside=np.hypot((u-centre)/28,(v-199.5)/48)
    mask=fade((1.40-inside)/.38)*fade((np.abs(p[:,0])-.67)/.15)
    dv=.117*(v-199.5)-1.7
    du=-3.6-.028*(v-190)
    xyz=((du*mask/factor)[:,None]*m[:3,0]-(dv*mask/factor)[:,None]*m[:3,1])@np.linalg.inv(transform[:3,:3]).T
    xyz[:,0]*=np.sign(p[:,0])
    if not .02<np.max(np.linalg.norm(xyz,axis=1))<.11:
        raise ValueError('Unexpected registered ear correction')
    key=head.shape_key_add(name='Pinna | registered helix and lobule span',from_mix=False)
    base=np.array([w.co[:] for w in mesh.shape_keys.key_blocks[0].data])
    key.data.foreach_set('co',(base+xyz).astype('f').ravel());key.value=1
    old=mesh.uv_layers.active.name;uv=mesh.uv_layers.new(name='Matched actor inner ear')
    idx=np.array([l.vertex_index for l in mesh.loops])
    coords=np.stack(((u+du*mask)/450,1-(v+dv*mask)/450),axis=1)
    uv.data.foreach_set('uv',coords[idx].astype('f').ravel());mesh.uv_layers.active=mesh.uv_layers[old]
    weight=mesh.attributes.new('Registered concha colour reach','FLOAT','POINT')
    weight.data.foreach_set('value',(.72*mask*fade((1.02-inside)/.35)).astype('f'))
    nt=mesh.materials[0].node_tree;sh=nt.nodes['Principled BSDF'];src=sh.inputs['Base Color'].links[0].from_socket
    uvnode=nt.nodes.new('ShaderNodeUVMap');uvnode.uv_map=uv.name
    tex=nt.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(reference));tex.image.pack()
    nt.links.new(uvnode.outputs[0],tex.inputs[0])
    reach=nt.nodes.new('ShaderNodeAttribute');reach.attribute_name=weight.name
    mix=nt.nodes.new('ShaderNodeMixRGB');nt.links.new(reach.outputs['Fac'],mix.inputs[0])
    nt.links.new(src,mix.inputs[1]);nt.links.new(tex.outputs['Color'],mix.inputs[2]);nt.links.new(mix.outputs[0],sh.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(changed_vertices=int(np.count_nonzero(mask)),max_offset=float(np.linalg.norm(xyz,axis=1).max()))

def fit(bpy,head,root,h):
    folder=root/'results/sikh555-rider'
    atlas=folder/'actor-auricle.png';field=folder/'actor-auricle.npz'
    h.checked(atlas,'c07337f0014ef954ad6078b0e304dce95af6f34193c850056c6c06ea9831a3dc')
    h.checked(field,'ac62f2e9efd4a09b63bc5b6a46c11f9fa182293396da92175b1797753b56a7ed')
    with np.load(field,allow_pickle=False) as spec:depth=spec['relief'];mask=spec['mask']
    mesh=head.data;keys=mesh.shape_keys.key_blocks
    raw=np.empty(len(keys[0].data)*3,'f');keys[0].data.foreach_get('co',raw)
    p=raw.reshape(-1,3).copy();x,y,z=p.T
    theta=np.deg2rad(-107);tilt=np.arctan(.05/3);scale=768/(2.15*1.15)
    dx=-np.abs(x)+.83;dy=y-.055
    U=384+scale*(dx*np.cos(theta)+dy*np.sin(theta))
    V=384-scale*((z+.19)*np.cos(tilt)-(dx*np.sin(theta)-dy*np.cos(theta))*np.sin(tilt))
    u=(U-302)/191;v=(V-162)/255
    underside=np.clip((np.abs(x)-.66)/.12,0,1)
    ui=np.clip(np.rint(u*191).astype(int),0,191);vi=np.clip(np.rint(v*255).astype(int),0,255)
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    graph=bpy.context.evaluated_depsgraph_get();surf=BVHTree.FromObject(head,graph)
    right=np.array([np.cos(theta),np.sin(theta),0.])
    near=np.array([np.sin(theta)*np.cos(tilt),-np.cos(theta)*np.cos(tilt),np.sin(tilt)])
    up=np.cross(near,right);center=np.array([-.83,.055,-.19])
    # Read the original lateral surface, then fair its base under the pinna.
    # Replace its internal ridges with the registered auricle depth so there
    # cannot be two competing relief patterns under the same albedo.
    yy,xx=np.mgrid[0:65,0:49];bb=center+(302+4*xx-384)[:,:,None]*right/scale+(384-162-4*yy)[:,:,None]*up/scale
    front=np.zeros((65,49),float)
    for j,k in np.ndindex(front.shape):
        hit=surf.ray_cast(Vector(bb[j,k]+near*2),Vector(-near),4)[0]
        front[j,k]=np.dot(np.array(hit)-center,near) if hit is not None else .03
    kernel=np.exp(-np.arange(-11,12,dtype=float)**2/(2*4.8**2));kernel/=kernel.sum()
    def gauss(a):
        return np.apply_along_axis(lambda line:np.convolve(np.pad(line,11,mode='edge'),kernel,mode='valid'),0,a)
    fair=gauss(gauss(front).T).T
    def sample(a):
        xg=np.clip((U-302)/4,0,47.999);yg=np.clip((V-162)/4,0,63.999)
        i=xg.astype(int);j=yg.astype(int);fx=xg-i;fy=yg-j
        return (1-fy)*((1-fx)*a[j,i]+fx*a[j,i+1])+fy*((1-fx)*a[j+1,i]+fx*a[j+1,i+1])
    xyz=p.copy();xyz[:,0]=-np.abs(xyz[:,0])
    mydepth=(xyz-center)@near
    outer=sample(front);inner_weight=np.clip((mydepth-outer+.15)/.09,0,1)
    step=.85*(sample(fair)+depth[vi,ui]-outer)*mask[vi,ui]*underside*inner_weight
    key=head.shape_key_add(name='Pinna | fitted concha and antihelix',from_mix=False)
    directions=np.tile(near,(len(p),1));directions[:,0]=np.sign(x)*abs(near[0])
    p+=directions*step[:,None];key.data.foreach_set('co',p.ravel());key.value=1.
    act=mesh.uv_layers.active_index;render=next(m.name for m in mesh.uv_layers if m.active_render)
    uv=mesh.uv_layers.new(name='Local pinna relief')
    coords=np.column_stack((u,1-v))
    verts=np.empty(len(mesh.loops),'i');mesh.loops.foreach_get('vertex_index',verts)
    uv.data.foreach_set('uv',coords[verts].astype('f').ravel())
    mesh.uv_layers.active_index=act;mesh.uv_layers[render].active_render=True
    tree=mesh.materials[0].node_tree
    source=tree.nodes.new('ShaderNodeUVMap');source.uv_map=uv.name
    im=tree.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(str(atlas));im.image.colorspace_settings.name='sRGB'
    im.image.pack();im.extension='EXTEND';tree.links.new(source.outputs[0],im.inputs['Vector'])
    sh=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
    original=sh.inputs['Base Color'].links[0].from_socket
    shade=tree.nodes.new('ShaderNodeMixRGB')
    coverage=tree.nodes.new('ShaderNodeMath');coverage.operation='MULTIPLY'
    tree.links.new(im.outputs['Alpha'],coverage.inputs[0]);coverage.inputs[1].default_value=.83
    tree.links.new(coverage.outputs[0],shade.inputs[0]);tree.links.new(original,shade.inputs[1])
    tree.links.new(im.outputs['Color'],shade.inputs[2]);tree.links.new(shade.outputs['Color'],sh.inputs['Base Color'])
    return {'vertices_affected':int((abs(step)>1e-4).sum()),'max_offset':float(abs(step).max()),'reference':'Original actor oblique study reprojected onto his fitted pinna, with local CC0 relief. Fitted outer helix and base head preserved.'}
