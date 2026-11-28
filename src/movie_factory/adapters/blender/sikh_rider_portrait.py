"""Bound, shot-scale lip groom and eye articulation on the fitted protagonist."""
from pathlib import Path
from random import Random
from math import pi, sin, cos, sqrt
import json
PARENT=".runtime/factory-native/sikh552-rider-face-turban-c8-finish-dress/scene.blend"
SHA="baf61f397e4239506ce02baeb8befe483bdbf83b55d98b6df8dac1168d1e145e"
FILES={"cloth-final.png":"d67f01732f56918c0fafa0bc1dcb6741f608d06a03fcc5956097633d057c5069","beard-final.png":"707315cc75743f1172593c25d5716472b3fe799ebfc4de3ab945479d73806662"}
def build(out,root,parent,control,h):
    import bpy,numpy as np,importlib.util
    from mathutils import Vector
    from mathutils.geometry import barycentric_transform
    from mathutils.bvhtree import BVHTree
    if parent!=(root/PARENT).resolve(strict=True):raise ValueError("RIDER_PORTRAIT_SOURCE")
    h.checked(parent,SHA)
    guide=root/".runtime/art-direction/sikh552-head/guides"
    for n,q in FILES.items():h.checked(guide/n,q)
    donor=root/".runtime/art-direction/series01-facebuilder-trial-01/face-surface-build-02/result.json"
    h.checked(donor,"5dd1fb45427be6aa5878d86579922f59402351dfb4ce8c3b9a38cf8f48db2b49")
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_PORTRAIT_DRIVER")
    head=bpy.data.objects["Sikh rider head"];mesh=head.data
    beard=bpy.data.objects["Beard | cheek, jaw and moustache growth"];crown=bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"]
    for ob,part in ((crown,"cloth"),(beard,"beard")):
        nodes=ob.data.materials[0].node_tree.nodes
        n=next(n for n in nodes if n.type=="TEX_IMAGE");n.image=bpy.data.images.load(str(guide/(part+"-final.png")));n.image.pack()
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    # Upper-lip hair originates on the true upper lip. The ends overlap
    # adjacent cheek growth and leave the actual lower lip exposed.
    curve=bpy.data.curves.new("Fitted upper-lip groom","CURVE");curve.dimensions="3D";curve.resolution_u=1;curve.bevel_resolution=1;curve.bevel_depth=.0033
    moustache=bpy.data.objects.new("Moustache | rooted upper lip",curve);bpy.context.scene.collection.objects.link(moustache);moustache.parent=head
    for m in bpy.data.objects["Beard | loose curl ends"].data.materials:curve.materials.append(m)
    rng=Random(5529)
    for sign in (-1,1):
        for _ in range(2600):
            u=rng.random();xabs=.013+.39*u
            rootz=-.215-.119*u**1.65+rng.uniform(-.053,.028)
            length=rng.uniform(.070,.22)*(1+.45*u);drop=rng.uniform(.04,.094)+.055*u
            phase=rng.uniform(-pi,pi);sp=curve.splines.new("POLY");sp.points.add(13);sp.material_index=rng.choices((0,1,2),(.67,.29,.04))[0]
            for i,pt in enumerate(sp.points):
                t=i/13;x=sign*(xabs+length*t);z=rootz-drop*t-.022*sin(pi*t)
                p,_,_,_=skin.ray_cast(Vector((x,-3,z)),Vector((0,1,0)),5)
                if p is None:
                    # Fibres leave the fitted skin at their free ends. Continue
                    # their last supported depth rather than snapping to the neck.
                    if i==0:raise ValueError("RIDER_LIP_ROOT_OUTSIDE_FACE")
                    p=last_support.copy()
                    p.y+=.008
                last_support=p.copy()
                y=p.y-.008-.051*sin(.89*pi*t)-.023*t+.006*sin(8*t+phase)*t
                pt.co=(x,y,z,1);pt.radius=(.78+.22*t)*(1-.91*t*t)
    print("Fitted moustache complete",flush=True)
    # Taper and break up the lower envelope to reproduce the broad, wavy beard.
    hair_grid=np.array([v.co[:] for v in beard.data.vertices]).reshape(175,321,3)
    for j in range(82):
        for k in range(321):
            a=2*pi*k/320-pi;t=(1-j/82)
            hair_grid[j,k,0]+=.024*t*(sin(8*a+1.2)+.52*sin(15*a))*sin(a)
            hair_grid[j,k,2]+=.071*t*(cos(5*a+.65)+.43*sin(11*a))-.030*t
    beard.data.vertices.foreach_set("co",hair_grid.astype(np.float32).ravel());beard.data.update()
    w=bpy.data.objects["Beard | loose curl ends"].data
    for _ in range(1800):
        a=rng.uniform(-1.74,1.74);k=round((a/pi+1)*160);j=rng.randrange(10,135)
        if j>106 and abs(a)<.75:continue
        length=rng.randrange(9,29);swing=rng.randrange(-4,5);phase=rng.uniform(-pi,pi);radius=rng.uniform(.018,.049)
        sp=w.splines.new("POLY");sp.points.add(15);sp.material_index=rng.choices((0,1,2),(.63,.31,.06))[0]
        for i,pt in enumerate(sp.points):
            t=i/15;row=j-length*t;col=round(k+swing*t+1.8*sin(4*t+phase)*t)
            v=Vector(hair_grid[max(0,round(row)),col]);v.z+=min(0,row)*.011
            v.x+=sin(a)*(radius*sin(pi*t)+.012)+radius*sin(6*t+phase)*t
            v.y-=cos(a)*(radius*sin(pi*t)+.012)
            pt.co=(*v,1);pt.radius=.94*(1-.92*t**1.7)
    print("Beard complete",flush=True)
    spec=importlib.util.spec_from_file_location("pashtun_eye_fit",Path(__file__).with_name("face_surface_integration.py"));legacy=importlib.util.module_from_spec(spec);spec.loader.exec_module(legacy)
    coords=np.array([v.co[:] for v in mesh.vertices]);mesh.calc_loop_triangles()
    tris=[(t.polygon_index,tuple(t.vertices),tuple(t.loops)) for t in mesh.loop_triangles]
    orig_name=mesh.uv_layers.active.name
    original_uv=np.array([uv.uv[:] for uv in mesh.uv_layers[orig_name].data])
    full=BVHTree.FromPolygons([Vector(v) for v in coords],[vertices for _,vertices,_ in tris],all_triangles=True)
    def mapped(triangle,hit):
        _,vertices,loops=triangle
        return barycentric_transform(hit,*[Vector(coords[q]) for q in vertices],*[Vector((*original_uv[q],0)) for q in loops]).xy
    mat=mesh.materials[0];tr=mat.node_tree;bs=tr.nodes["Principled BSDF"]
    bscolor=bs.inputs["Base Color"].links[0].from_socket
    transparent=bpy.data.materials.new("Replaced internal eye caps");transparent.use_nodes=True;n=transparent.node_tree.nodes;n.clear();e=n.new("ShaderNodeBsdfTransparent");o=n.new("ShaderNodeOutputMaterial");transparent.node_tree.links.new(e.outputs[0],o.inputs["Surface"]);mesh.materials.append(transparent)
    measurements=[]
    for donor_eye in json.loads(donor.read_text())["eyes"]:
        inds=set(donor_eye["replaced_face_indices"]);side=donor_eye["side"]
        cap_verts=np.array(sorted({v for i in inds for v in mesh.polygons[i].vertices}))
        center,radius,rms=legacy.sphere_fit(coords[cap_verts])
        if rms>.008 or not .09<radius<.22 or center[1]>-.45:raise ValueError("RIDER_OCULAR_FIT:"+str((center,radius,rms)))
        local=[t for t in tris if t[0] in inds]
        print("Ocular fit", side, float(radius), float(rms),flush=True)
        tree=BVHTree.FromPolygons([Vector(v) for v in coords],[t[1] for t in local],all_triangles=True)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=radius,location=center)
        eye=bpy.context.object;eye.name="Rider eye | "+side;eye.parent=head
        eye_mat=mat.copy();eye.data.materials.append(eye_mat)
        dest=eye.data.uv_layers.active
        for poly in eye.data.polygons:poly.use_smooth=True
        uv_at=[]
        for v in eye.data.vertices:
            hit,_,ix,_=tree.find_nearest(v.co+Vector(center));t=local[ix]
            uv_at.append(mapped(t,hit))
        for loop in eye.data.loops:dest.data[loop.index].uv=uv_at[loop.vertex_index]
        for i in inds:mesh.polygons[i].material_index=len(mesh.materials)-1
        # Reconstruct the lid from neighboring skin when it closes. The proxy
        # shape and the zero-value neutral are checked again after reopening.
        blink=head.data.shape_keys.key_blocks["eyeBlink"+side]
        delta=np.array([v.co[:] for v in blink.data])-coords
        lname="Closed lid "+side;aname="Lid blend "+side
        mesh.uv_layers.new(name=lname);mesh.attributes.new(aname,"FLOAT","POINT")
        layer=mesh.uv_layers[lname];attr=mesh.attributes[aname];custom={}
        for i,(p,change) in enumerate(zip(coords,delta)):
            weight=float(np.clip((-change[2]-.004)/.031,0,1)) if abs(p[0]-center[0])<.27 and abs(p[2]-center[2])<.22 and p[1]<-.6 else 0
            attr.data[i].value=weight
            if weight:
                q=Vector(p);q.z=center[2]-.17+.25*(p[2]-center[2]);hit,_,ii,_=full.find_nearest(q);t=tris[ii]
                custom[i]=mapped(t,hit)
                vv=blink.data[i].co;rad=radius**2-(vv.x-center[0])**2-(vv.z-center[2])**2
                if rad>0:vv.y=min(vv.y,center[1]-sqrt(rad)-.002)
        for loop in mesh.loops:layer.data[loop.index].uv=custom.get(loop.vertex_index,original_uv[loop.index])
        uv=tr.nodes.new("ShaderNodeUVMap");uv.uv_map=layer.name
        tex=tr.nodes.new("ShaderNodeTexImage");tex.image=tr.nodes["Image Texture"].image;tr.links.new(uv.outputs[0],tex.inputs[0])
        mask=tr.nodes.new("ShaderNodeAttribute");mask.attribute_name=attr.name
        mult=tr.nodes.new("ShaderNodeMath");mult.operation="MULTIPLY";tr.links.new(mask.outputs["Fac"],mult.inputs[0]);legacy.attach_blink_driver(mult.inputs[1],head,blink.name)
        mix=tr.nodes.new("ShaderNodeMixRGB");tr.links.new(mult.outputs[0],mix.inputs[0]);tr.links.new(bscolor,mix.inputs[1]);tr.links.new(tex.outputs[0],mix.inputs[2]);bscolor=mix.outputs[0]
        print("Closed lid finished",side,flush=True)
        measurements.append(dict(side=side,center=center.tolist(),radius=radius,fit_error=rms,cap_faces=len(inds)))
    tr.links.new(bscolor,bs.inputs["Base Color"]);mesh.uv_layers.active=mesh.uv_layers[orig_name]
    # Give a reopened file a clear studio view and a selected primary asset.
    bpy.ops.object.select_all(action="DESELECT");head.select_set(True);bpy.context.view_layer.objects.active=head
    from mathutils import Quaternion
    for scr in bpy.data.screens:
        for area in scr.areas:
            if area.type=="VIEW_3D":
                space=area.spaces.active;space.region_3d.view_distance=6.;space.region_3d.view_location=(0,0,0)
                space.region_3d.view_rotation=Vector((.35,1,-.06)).to_track_quat("-Z","Y");space.shading.color_type="TEXTURE";space.overlay.show_overlays=False
    bpy.context.view_layer.update()
    eyecheck=dict(source=SHA,eyes=measurements,facs=len(mesh.shape_keys.key_blocks)-1,registered_groom_hairs=len(curve.splines))
    h.report(out,"patch-evidence.json",eyecheck);h.report(out,"snapshot.json",h.snapshot(bpy));h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
