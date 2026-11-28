"""Fit the donor auricle in three dimensions and retain the actor's facial rig."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def smooth(t):
    t=np.clip(t,0,1);return t*t*(3-2*t)

def uv_distance(u,v):
    central=386+.24*(v-286)
    return np.sqrt(((u-central)/47)**2+((v-290)/88)**2)

def signed_rim(u,v):
    # Profile of the actor's helix and lobule, from the registered fitting view.
    pts=np.array([(380,207),(393,209),(405,216),(414,236),(417,255),(411,275),(418,293),(415,316),(424,344),(424,360),(414,373),(404,374),(379,344),(366,321),(350,291),(346,263),(350,241),(360,223)])
    d=np.full(np.shape(u),1e8);inside=np.zeros(np.shape(u),bool)
    for a,b in zip(pts,np.roll(pts,-1,axis=0)):
        vec=b-a;t=np.clip(((u-a[0])*vec[0]+(v-a[1])*vec[1])/(vec@vec),0,1)
        d=np.minimum(d,np.hypot(u-a[0]-t*vec[0],v-a[1]-t*vec[1]))
        if vec[1]:
            inside^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1])+a[0])
    return np.where(inside,d,-d)

def graft(bpy,head,root,h):
    path=root/'results/sikh555-rider/auricle-triangles.npz'
    h.checked(path,'12898696b85b5057deaba5c03594b4ae2344e7f18ba7e9c43900d2d1ee8564dc')
    img=root/'.runtime/art-direction/sikh552-head/guides/fit-oblique.png'
    h.checked(img,h.GUIDES['fit-oblique.png'])
    with np.load(path,allow_pickle=False) as f: xyz=f['xyz'];uv=f['uv'];tris=f['tri']
    if xyz.shape!=(411,3) or tris.shape!=(780,3):raise ValueError('DONOR_TOPOLOGY')
    mesh=head.data;surface=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    theta=np.deg2rad(-107);tilt=np.arctan(.05/3);scale=768/(2.15*1.15)
    right=np.array([np.cos(theta),np.sin(theta),0]);near=np.array([np.sin(theta)*np.cos(tilt),-np.cos(theta)*np.cos(tilt),np.sin(tilt)])
    up=np.cross(near,right);center=np.array([-.83,.055,-.19])
    p=np.array([v.co[:] for v in mesh.vertices]);mir=p.copy();mir[:,0]=-abs(mir[:,0])
    d=uv_distance(384+scale*((mir-center)@right),384-scale*((mir-center)@up))
    sr=signed_rim(384+scale*((mir-center)@right),384-scale*((mir-center)@up))
    u,v,relief=xyz.T;dist=uv_distance(u,v)
    base=center+(u[:,None]-384)*right/scale+(384-v[:,None])*up/scale
    hits=np.array([surface.ray_cast(Vector(s+2*near),Vector(-near),4)[0][:] for s in base])
    skin=np.sum((hits-base)*near,axis=1);affine=np.c_[np.ones(len(u)),(u-384)/135,(v-290)/160]
    outer=(dist>1.11)&(dist<1.64)
    base_skin=affine@np.linalg.lstsq(affine[outer],skin[outer],rcond=None)[0]
    baseline=affine@np.linalg.lstsq(affine[outer],relief[outer],rcond=None)[0]
    points=base+(base_skin+.015+1.18*(relief-baseline))[:,None]*near
    donor=BVHTree.FromPolygons(points.tolist(),tris.tolist(),all_triangles=True)
    U=384+scale*((mir-center)@right);V=384-scale*((mir-center)@up)
    coeff=.50*smooth((sr-5)/20)*smooth((abs(p[:,0])-.50)/.15)
    moved=p.copy();count=0;max_change=0
    for k in np.flatnonzero(coeff):
        origin=center+(U[k]-384)*right/scale+(384-V[k])*up/scale+near*3
        original=surface.ray_cast(Vector(origin),Vector(-near),5)[0]
        target=donor.ray_cast(Vector(origin),Vector(-near),5)[0]
        if original is None or target is None:continue
        delta=np.clip((np.array(target)-np.array(original))@near,-.072,.072)*coeff[k]
        normal=near.copy();normal[0]=np.sign(p[k,0])*abs(normal[0])
        moved[k]+=delta*normal;count+=1;max_change=max(max_change,abs(delta))
    # Translate the whole thickness at each ray. This keeps the original single
    # connected head, including both surfaces at the tucked-back outer rim.
    key=head.shape_key_add(name='Pinna | donor cartilage on continuous head',from_mix=False)
    key.data.foreach_set('co',moved.astype('f').ravel());key.value=1.
    # The older photo-fill mask admitted pieces of grey or very dark photo
    # background around the raised rim. Replace that local sampling as a unit.
    preserve=mesh.attributes['Preserve photographed pinna']
    preserve.data.foreach_set('value',np.zeros(len(p),'f'))
    layer=mesh.uv_layers.new(name='Continuous auricle pigment')
    loop=np.empty(len(mesh.loops),'i');mesh.loops.foreach_get('vertex_index',loop)
    original_uv=next(x for x in mesh.uv_layers if x.active_render)
    uv=np.c_[(U-282)/239,1-(V-147)/279];layer.data.foreach_set('uv',uv[loop].astype('f').ravel())
    mesh.uv_layers.active_index=mesh.uv_layers.find(original_uv.name);original_uv.active_render=True
    tree=mesh.materials[0].node_tree;sh=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
    previous=sh.inputs['Base Color'].links[0].from_socket
    # The outer border was already continuous on the original skin in the clay
    # control. Keep it. The unlit pass also reveals the old photographic field
    # ending abruptly on the rear cheek. Fade it to the same native nape dye.
    temple=mesh.attributes.new('Temple transition at photographic edge','FLOAT','POINT')
    cheek=smooth((613-U)/58)*smooth((U-440)/32)*smooth((abs(p[:,0])-.37)/.23)*smooth((p[:,2]+1.59)/.29)*smooth((.65-p[:,2])/.25)
    temple.data.foreach_set('value',cheek.astype('f'))
    ramp=next(n for n in tree.nodes if n.type=='VALTORGB' and n.inputs[0].links and n.inputs[0].links[0].from_node.type=='TEX_NOISE')
    att=tree.nodes.new('ShaderNodeAttribute');att.attribute_name=temple.name
    edge=tree.nodes.new('ShaderNodeMixRGB');tree.links.new(att.outputs['Fac'],edge.inputs[0])
    tree.links.new(previous,edge.inputs[1]);tree.links.new(ramp.outputs[0],edge.inputs[2])
    previous=edge.outputs[0]
    atlas=root/'results/sikh555-rider/whole-pinna.png';h.checked(atlas,'013f721c302d8f346c55d3a9913a8259fe77ef5477b1a62bc92fd1b532cb9046')
    tex=tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(atlas));tex.image.pack();tex.extension='CLIP'
    coord=tree.nodes.new('ShaderNodeUVMap');coord.uv_map=layer.name;tree.links.new(coord.outputs[0],tex.inputs['Vector'])
    limit=mesh.attributes.new('Auricle pigment reach','FLOAT','POINT')
    limit.data.foreach_set('value',smooth((abs(p[:,0])-.51)/.16).astype('f'))
    attr=tree.nodes.new('ShaderNodeAttribute');attr.attribute_name=limit.name
    mul=tree.nodes.new('ShaderNodeMath');mul.operation='MULTIPLY'
    tree.links.new(attr.outputs['Fac'],mul.inputs[0]);tree.links.new(tex.outputs['Alpha'],mul.inputs[1])
    col=tree.nodes.new('ShaderNodeMixRGB');tree.links.new(mul.outputs[0],col.inputs[0]);tree.links.new(previous,col.inputs[1])
    tree.links.new(tex.outputs['Color'],col.inputs[2]);tree.links.new(col.outputs[0],sh.inputs['Base Color'])
    return dict(donor_vertices=len(xyz),donor_triangles=len(tris),bilateral=True,continuous_head=True,
                changed_vertices=count,max_displacement=max_change)
