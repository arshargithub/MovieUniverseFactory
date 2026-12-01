"""Rebuild the outer surface from broad tensioned cloth panels and asymmetric folded lips."""
import json
import numpy as np


def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)


def filtered(a,sigma,axis):
    rad=int(np.ceil(2.6*sigma))
    shifts=np.arange(-rad,rad+1)
    weights=np.exp(-.5*(shifts/sigma)**2);weights/=weights.sum()
    if axis==1:
        return sum(w*np.roll(a,s,axis=axis) for s,w in zip(shifts,weights))
    rows=np.arange(len(a))
    return sum(w*a[np.clip(rows+s,0,len(a)-1)] for s,w in zip(shifts,weights))


def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    import importlib.util
    from pathlib import Path
    h.checked(parent,'7eaf7d1d9c925d4a50ad10f81bd66d68592508a1ba86f17424f3c840f0898e30')
    source=root/'results/sikh565-crown'
    h.checked(source/'indigo-guide.npz','be93265be04af951e1bca6d783e5c702c496e5ac823259068a767ab703994fdb')
    h.checked(source/'reverse-cotton.npy','2be71146f7d9597881b7f68e56eabaa6d30518d776206ada50537f3c616847ee')
    # In C241 the physical row moved but the separately modelled underside remained
    # attached to its old edge. Read the original hem before updating the current one.
    before=root/'.runtime/factory-native/sikh552-rider-face-turban-c240-pressed565-dress/scene.blend'
    h.checked(before,'c25f00ca07e3bb600bf6240d370f6c90d441ef67b1f03fc0ee1be381f979ff14')
    name='Pagg | continuous wrapped cloth and tucked end'
    def open_scene(path):
        bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
        if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
        return bpy.data.objects[name]
    def positions(points):
        a=np.empty((len(points),3),dtype='f');points.foreach_get('co',a.ravel());return a
    oldhem=positions(open_scene(before).data.shape_keys.key_blocks[0].data)[:320].copy()
    obj=open_scene(parent);mesh=obj.data;keys=mesh.shape_keys.key_blocks
    poses=[positions(key.data) for key in keys]
    n=175*321;grid=poses[0][:n].reshape(175,321,3)
    inner=bpy.data.objects['Pagg | turned temple selvage']
    innercoords=positions(inner.data.vertices).reshape(9,320,3)
    innercoords+=grid[0,:320]-oldhem
    inner.data.vertices.foreach_set('co',innercoords.ravel());inner.data.update()
    form=grid[:,:320].astype(float)
    smooth=filtered(filtered(form,5.2,1),5.5,0)
    # Triangular interpolation on an angular cage gives a broad cloth face for
    # each turn. Refine the coarse shape at the ends of the roll, not each wrinkle.
    i,j=np.mgrid[:175,:320]
    ir=(i//12)*12; it=np.minimum(ir+12,174)
    jc=(j//16)*16;jt=(jc+16)%320
    u=(i-ir)/np.maximum(1,it-ir);v=(j-jc)/16
    at,bt,ab,bb=smooth[ir,jc],smooth[it,jc],smooth[ir,jt],smooth[it,jt]
    lerp=at+(bt-at)*u[:,:,None]+(ab-at)*v[:,:,None]
    lerp+=(bb-bt-ab+at)*np.maximum(0,u+v-1)[:,:,None]
    vals=form.reshape(-1,3);x,y,z=vals.T
    nrm=np.cross(np.roll(form,-1,axis=1)-np.roll(form,1,axis=1),np.gradient(form,axis=0))
    nrm/=np.maximum(np.linalg.norm(nrm,axis=2,keepdims=True),1e-8)
    signed=np.sum((lerp-form)*nrm,axis=2)
    rowweight=ease(i/14)*ease((174-i)/9)
    warp=nrm*(rowweight*np.clip(signed,-.115,.10))[:,:,None]
    # Project two descending lap seams on the actual convex outer cotton and
    # the crossed return on the far side. Emphasise one edge and taper the other.
    for side,angle in [(1,32),(-1,36)]:
        co,si=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
        sx=384+174.82*(side*co*(x+.000445)-si*(y+.1712))
        sy=384-174.82*(side*si*.01666*(x+.000445)+co*.01666*(y+.1712)+.999861*(z-.06))
        exposed=ease((-(side*si*x+co*(y+.1))+.01)/.55)
        seams=[([91,115,152,199,243,293,336,389,431,458],[455,431,385,331,279,226,195,170,159,185]),
               ([101,129,162,205,248,295,347,391,435,465],[488,475,452,422,381,337,286,251,224,218])]
        height=np.zeros_like(sx)
        for yy,xx in seams:
            dist=sx-np.interp(sy,yy,xx)
            support=ease((sy-yy[0]+5)/13)*ease((yy[-1]+7-sy)/17)
            # An overlap has a shallow ascent across its face and a rapid drop
            # over its free edge. A symmetric groove looks like a moulded cord.
            ledge=.055*ease((dist+48)/46)*(1-ease((dist-.3)/5.5))
            trough=.012*np.exp(-((dist-6)/4.)**2)
            height+=support*(ledge-trough)
        height*=exposed*rowweight.ravel()
        direction=np.column_stack([-.8*side*si*np.ones_like(x),-.8*co*np.ones_like(x),.28*ease((z-.95)/.58)])
        warp+=(height[:,None]*direction).reshape(form.shape)
    delta=np.concatenate([warp,warp[:,:1]],axis=1).reshape(-1,3).astype('f')
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for ix in np.flatnonzero((np.linalg.norm(delta,axis=1)>.0005)&(grid.reshape(-1,3)[:,2]<1.82)):
        xx,yy,zz=poses[0][ix]+delta[ix];ray=Vector((float(xx),float(yy),0))
        if ray.length<.2:continue
        ray.normalize();hit=skin.ray_cast(Vector((0,0,float(zz)))+3*ray,-ray,4)[0]
        if hit is not None:
            sep=hit.dot(ray)+.019-xx*ray.x-yy*ray.y
            if sep>0:delta[ix]+=sep*np.asarray(ray)
    assert not np.any(delta[:321])
    for key,p in zip(keys,poses):
        p[:n]+=delta;key.data.foreach_set('co',p.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel());mesh.update()
    spec=importlib.util.spec_from_file_location('textile_atlas',Path(__file__).with_name('sikh_rider_textile565.py'))
    material=importlib.util.module_from_spec(spec);spec.loader.exec_module(material)
    guide=np.load(source/'indigo-guide.npz',allow_pickle=False);old=np.load(source/'reverse-cotton.npy',allow_pickle=False)
    path=material.atlas(out,poses[0][:n].reshape(175,321,3),guide,old,side_limited=True)
    tree=mesh.materials[0].node_tree
    node=next(k for k in tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='worn-indigo.png')
    node.image=bpy.data.images.load(str(path),check_existing=False);node.image.pack()
    # Keep the physical cotton light response while allowing the designed indigo
    # and shadow on each painted lap to stay legible under the strong studio key.
    sh=tree.nodes.get('Principled BSDF');output=tree.nodes.get('Material Output')
    coordinates=tree.nodes.new('ShaderNodeTexCoord')
    centered=tree.nodes.new('ShaderNodeVectorMath');centered.operation='ADD'
    centered.inputs[1].default_value=(0,-.04,-.46)
    tree.links.new(coordinates.outputs['Object'],centered.inputs[0])
    orient=tree.nodes.new('ShaderNodeVectorTransform');orient.vector_type='NORMAL'
    orient.convert_from='OBJECT';orient.convert_to='WORLD'
    tree.links.new(centered.outputs[0],orient.inputs[0])
    painted=tree.nodes.new('ShaderNodeBsdfDiffuse');painted.inputs['Roughness'].default_value=.82
    tree.links.new(node.outputs['Color'],painted.inputs['Color'])
    tree.links.new(orient.outputs[0],painted.inputs['Normal'])
    blend=tree.nodes.new('ShaderNodeMixShader');blend.inputs[0].default_value=.58
    tree.links.new(sh.outputs[0],blend.inputs[1]);tree.links.new(painted.outputs[0],blend.inputs[2])
    tree.links.new(blend.outputs[0],output.inputs['Surface'])
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,returned_hem_max_separation=float(np.max(abs(innercoords[0]-grid[0,:320]))),panel_delta=float(abs(delta).max()))
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
