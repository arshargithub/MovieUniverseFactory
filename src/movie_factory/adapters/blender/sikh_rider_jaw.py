"""Register the beard hem and growing fibers to the reference jaw rather than an ellipse."""
from math import atan2,cos,exp,hypot,pi,sin
from random import Random
SOURCE='.runtime/factory-native/sikh552-rider-face-turban-c18-groom-dress/scene.blend'
SHA='5decefe2e96c78718ca02ffd56bd6a1816fbf8e0c1444c87d396b303350480e7'
PIGMENT='214fbe3c866af39649a103b3b2cf2d9163f2f3bd9c30803aaaf375528a961d8a'


def shape(x,y,z):
    load=max(0.,min(1.,(-.91-z)/.67));load=load*load*(3.-2.*load)
    z-=load*.245*exp(-(x/.46)**2)
    end=-1.76+.19*(x/.76)**2+.095*(x/.83)**6+.030*sin(14*x+.5)+.013*sin(31*x)
    if z<end:z=end+.23*(z-end)
    return x,y,z


def build(out,root,parent,control,h):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    if parent!=(root/SOURCE).resolve(strict=True):raise ValueError('RIDER_JAW_SOURCE')
    h.checked(parent,SHA);pigment=root/'.runtime/art-direction/sikh552-head/guides/portrait-jaw-albedo.png';h.checked(pigment,PIGMENT)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('RIDER_JAW_DRIVER')
    head=bpy.data.objects['Sikh rider head'];beard=bpy.data.objects['Beard | cheek, jaw and moustache growth'];locks=bpy.data.objects['Beard | layered jaw locks'];loose=bpy.data.objects['Beard | loose curl ends'];crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    for v in beard.data.vertices:v.co=shape(*v.co)
    beard.data.update();tree=beard.data.materials[0].node_tree;photo=next(n for n in tree.nodes if n.type=='TEX_IMAGE');photo.image=bpy.data.images.load(str(pigment));photo.image.pack()
    rng=Random(55219)
    for obj in (locks,loose):
        for s in obj.data.splines:
            for pt in s.points:
                x,y,z,w=pt.co;pt.co=(*shape(x,y,z),w)
            if obj==locks:
                # Reduce the heavy regular pencil-line clusters and break up the
                # ends before they meet the hem, particularly on both flanks.
                pts=np.array([p.co[:] for p in s.points]);radii=[p.radius for p in s.points];n=len(pts);f=rng.uniform(.68,.97)
                for i,p in enumerate(s.points):
                    t=i/(n-1);loc=t*f*(n-1);j=int(loc);u=loc-j;p.co=pts[j]*(1-u)+pts[min(n-1,j+1)]*u;p.radius=.77*radii[i]*(1-.36*t*t)
    locks.data.bevel_depth=.0019
    graph=bpy.context.evaluated_depsgraph_get();skin=BVHTree.FromObject(head,graph);mass=BVHTree.FromObject(beard,graph)
    def front(tree,x,z):
        v=tree.ray_cast(Vector((x,-3,z)),Vector((0,1,0)),5)[0];return v.y if v is not None else None
    # Short, varied growth under the lower lip connects it to the chin. The
    # mucosal rim remains visible. Longer cheek fibres flow back into the jaw.
    g=loose.data
    for i in range(1650):
        x=rng.uniform(-.30,.30);extent=max(0,1-abs(x/.31)**1.55);z=-.448-.048*(1-extent)+rng.uniform(-.057,.014);phase=rng.uniform(0,2*pi);length=rng.uniform(.095,.19)*(.6+.4*extent);drift=.045*(x/.30)+rng.uniform(-.028,.028)
        s=g.splines.new('POLY');s.points.add(12);s.material_index=rng.choices((0,1,2),(.69,.28,.03))[0]
        for j,p in enumerate(s.points):
            t=j/12;xx=x+drift*t+.006*sin(phase+5*t)*t;zz=z-length*t;hity=front(skin,xx,zz);hairy=front(mass,xx,zz)
            if hity is None:raise ValueError('RIDER_SUBLABIAL_ROOT')
            depth=hity-.003-t*(.014+.012*sin(pi*t));depth=min(depth,(hairy-.008) if hairy is not None and t>.62 else depth)
            p.co=(xx,depth,zz,1);p.radius=(.38+.48*sin(.85*pi*t))*(1-.9*t*t)
    bpy.context.view_layer.update();graph=bpy.context.evaluated_depsgraph_get()
    surfaces=[BVHTree.FromObject(o,graph) for o in bpy.context.scene.objects if o==head or (o.name.startswith(('Beard |','Moustache |')) and not o.hide_render)]
    cover=crown.data.shape_keys.key_blocks['Cover tucked above left ear'];start=321*175;panel=np.array([v.co[:] for v in list(cover.data)[start:]]).reshape(77,11,3)
    def clearance():
        low=10.
        for j in range(12,65):
            for k in range(10):
                for t,u in ((.25,.25),(.5,.5),(.75,.75),(.25,.75),(.75,.25)):
                    xyz=(1-t)*((1-u)*panel[j,k]+u*panel[j,k+1])+t*((1-u)*panel[j+1,k]+u*panel[j+1,k+1]);x,y,z=xyz;r=hypot(x,y);d=Vector((x/r,y/r,0));origin=Vector((0,0,z))+d*3
                    for tr in surfaces:
                        v=tr.ray_cast(origin,-d,5)[0]
                        if v is not None:low=min(low,r-v.dot(d))
        return float(low)
    before=clearance()
    if before<.018:
        shift=.025-before
        if shift>.11:raise ValueError('RIDER_JAW_COVER_NEEDS_NEW_FIT')
        for j in range(10,65):
            for p in panel[j]:p[:2]+=shift*p[:2]/np.linalg.norm(p[:2])
        for i,p in enumerate(panel.reshape(-1,3)):cover.data[start+i].co=p
    remaining=clearance()
    if remaining<.015:raise ValueError('RIDER_JAW_CLIP')
    import json
    original=json.loads((parent.parent/'patch-evidence.json').read_text());proof=dict(parent=SHA,source_pigment=PIGMENT,central_hair_clearance=remaining,minimum_before=before,registered_samples=2650,section=original['section'],terminal=original['terminal'],plane_y=original['plane_y'],probe=original['probe'])
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy));bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
