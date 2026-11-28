"""Register the upper-lip groom to the fitted actor and leave an immediately renderable portrait."""
import math
from pathlib import Path
BASE=".runtime/factory-native/sikh552-rider-face-turban-c11-eye-fit-dress/scene.blend"
SHA="6a91a5314b7881601482a794da06184155ded84c949d9528c4a4febfb2a9f615"
LIP_SHA="e781670b944e431f1d28998dd06d959a001aa2aa6fe91f549799cbe95e8a679d"
def build(out,root,parent,control,h):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    if parent!=(root/BASE).resolve(strict=True):raise ValueError("RIDER_REVEAL_SOURCE")
    h.checked(parent,SHA);lip=root/".runtime/art-direction/sikh552-head/guides/registered-moustache.png";h.checked(lip,LIP_SHA)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_REVEAL_DRIVER")
    head=bpy.data.objects["Sikh rider head"];beard=bpy.data.objects["Beard | cheek, jaw and moustache growth"]
    bpy.data.objects.remove(bpy.data.objects["Moustache | rooted upper lip"],do_unlink=True)
    geo=bpy.context.evaluated_depsgraph_get();skin=BVHTree.FromObject(head,geo);hair=BVHTree.FromObject(beard,geo)
    verts=[];uv=[];faces=[];nx=126;nz=71
    for j in range(nz):
        z=-.743+.718*j/(nz-1)
        for k in range(nx):
            x=-.69+1.38*k/(nx-1)
            o=Vector((x,-3.,z));d=Vector((0,1,0));hit=skin.ray_cast(o,d,5)[0];outer=hair.ray_cast(o,d,5)[0]
            if hit is None:hit=outer
            if hit is None:hit=skin.find_nearest(Vector((x,-.84,z)))[0]
            px=abs(x)
            center=-.225-.166*min(1.2,px/.54)**1.5
            bulk=.055*math.exp(-((z-center)/.119)**2)*max(0,1-(px/.75)**4)
            y=hit.y-.015-bulk
            if outer is not None and px>.35:
                t=min(1,(px-.35)/.19);y=(1-t)*y+t*min(y,outer.y-.017)
            verts.append((x,y,z))
            u=268+187*(x*math.cos(-.139626)+hit.y*math.sin(-.139626))
            row=372.5-182*z
            uv.append((u/543,1-row/724))
            if j and k:
                n=j*nx+k;faces.append((n-nx-1,n-nx,n,n-1))
    m=bpy.data.meshes.new("Cheek-contoured moustache");m.from_pydata(verts,[],faces);m.update()
    moust=bpy.data.objects.new("Moustache | upper lip and cheek curls",m);bpy.context.scene.collection.objects.link(moust);moust.parent=head
    for face in m.polygons:face.use_smooth=True
    coords=m.uv_layers.new(name="Hair registration");coords.data.foreach_set("uv",np.array([uv[l.vertex_index] for l in m.loops],np.float32).ravel())
    mat=bpy.data.materials.new("Wavy upper-lip growth");mat.use_nodes=True;tr=mat.node_tree;bs=tr.nodes["Principled BSDF"];bs.inputs["Roughness"].default_value=.86;bs.inputs["Specular IOR Level"].default_value=.045
    tex=tr.nodes.new("ShaderNodeTexImage");tex.image=bpy.data.images.load(str(lip));tex.image.pack();tr.links.new(tex.outputs[0],bs.inputs["Base Color"]);tr.links.new(tex.outputs["Alpha"],bs.inputs["Alpha"]);m.materials.append(mat)
    # Narrow the lower third gently. Keep the garment and the whole fitted head
    # independent of any shape change on this small hair volume.
    def taper(point):
        t=min(1,max(0,(-point.z-.94)/.76))
        point.x*=1-.092*t*t;point.z-=.074*t
    for v in beard.data.vertices:taper(v.co)
    for sp in bpy.data.objects["Beard | loose curl ends"].data.splines:
        for pt in sp.points:
            p=pt.co.copy();taper(p);pt.co=p
    def look(o,center):
        o.rotation_euler=(Vector(center)-o.location).to_track_quat("-Z","Y").to_euler()
    scene=bpy.context.scene;collection=bpy.data.collections.new("Portrait setup");scene.collection.children.link(collection)
    target=(0,0,-.17)
    data=bpy.data.cameras.new("Reveal portrait");camera=bpy.data.objects.new("Review camera",data);collection.objects.link(camera)
    camera.location=(4,-9,.31);look(camera,target);data.type="ORTHO";data.ortho_scale=4.88;scene.camera=camera
    for name,loc,color,energy in [("Portrait key",(-4.2,-5.4,4.5),(1.,.79,.62),1500),("Portrait fill",(3.,-4.,2.),(.64,.74,1.),610),("Portrait rim",(2,3.8,3.6),(.71,.81,1.),1600)]:
        light=bpy.data.lights.new(name,"AREA");o=bpy.data.objects.new(name,light);collection.objects.link(o);o.location=loc;look(o,target);light.energy=energy;light.color=color;light.shape="DISK";light.size=4
    scene.render.engine="CYCLES";scene.cycles.samples=32;scene.cycles.use_denoising=True;scene.render.resolution_x=scene.render.resolution_y=960;scene.render.resolution_percentage=100
    scene.world=bpy.data.worlds.new("Portrait ambient");scene.world.use_nodes=True;scene.world.node_tree.nodes["Background"].inputs["Color"].default_value=(.11,.135,.18,1)
    for scr in bpy.data.screens:
        for area in scr.areas:
            if area.type=="VIEW_3D":area.spaces.active.region_3d.view_perspective="CAMERA"
    bpy.context.view_layer.update()
    h.report(out,"patch-evidence.json",dict(source=SHA,upper_lip= LIP_SHA,registered_surface=len(verts),crown_and_head_separate=True,
              eyes=[o.name for o in bpy.data.objects if o.name.startswith("Rider eye |")],packed=bool(tex.image.packed_file)))
    h.report(out,"snapshot.json",h.snapshot(bpy));h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
