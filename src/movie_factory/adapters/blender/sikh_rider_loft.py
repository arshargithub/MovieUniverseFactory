"""Registered surface reconstruction for the Sikh rider, compared in the round."""
from math import sin, cos, pi, sqrt
from pathlib import Path
from random import Random

EDIT=dict(kind="sikh_rider_surface_loft",target="Sikh rider head",phase="turnaround_surface")
LID_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="closed_lid_and_ear_landmarks")
LOCKS_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="individual_wavy_lock_edges")
JAW_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="jaw_hem_and_photographic_flow")
BEARD_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="broad_wavy_jaw_growth")
SKIN_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="posterior_skin_completion")
CLEAR_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="dressed_cloth_clearance")
TUCK_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="ear_tuck_and_released_cloth")
REVEAL_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="registered_lip_surface")
PORTRAIT_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="portrait_and_eye_binding")
SMOOTH_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="smooth_groom_and_wrap")
FIT_EDIT=dict(kind=EDIT["kind"],target=EDIT["target"],phase="articulated_fit")
PARENT=".runtime/factory-native/sikh552-rider-face-turban-c5-wear-dress/scene.blend"
FILES={
    "cloth-atlas.png":"9e871d251495b906a8c47dc94cbd61f05f291895aed9e63aa212d12815cf9137",
    "cloth-loft.npy":"7d38bb7428499dae8f51929449d6d3dfb4fdf4062159bef1d7f1239dfad63aa0",
    "beard-atlas.png":"997a1cf2ac8cb21c50da63546c520af7f9e0a7fa870de52d4c978309d8bb4f9c",
    "beard-loft.npy":"de6aed7b337255522ba217e2c31c1bb54644a138150847a85671163bcb7d5ef8",
}
GROOM_PHASES = ("rooted_cheek_and_jaw_guides", "irregular_wavy_lower_locks")
RIDER554_PHASES=("continuous_follicles","tapered_wave_groups","cotton_material_path","dressed_endpoint_review","groom_surface_flow","garment_drape_finish")
RIDER554_EDITS=tuple(dict(EDIT,phase=phase) for phase in RIDER554_PHASES)
GROOM_EDITS = tuple(dict(EDIT, phase=phase) for phase in GROOM_PHASES)

NECK_EDIT=dict(EDIT,phase='wrapping_on_registered_dressed_neck')
FALL_EDIT=dict(EDIT,phase='bias_cut_mounted_cotton')
RETHREAD_EDIT=dict(EDIT,phase="fit_end_under_current_turban")
MOUNTED_SHAMLA_EDIT=dict(EDIT,phase="fixed_width_on_mounted_wrap")
LAYER_EDIT=dict(EDIT,phase="outer_wrap_over_riding_tunic")
SEWN_EDIT=dict(EDIT,phase="pattern_cut_riding_coat")
POSED_EDIT=dict(EDIT,phase="posed_shoulder_and_independent_leather")
JACKET_EDIT=dict(EDIT,phase="seated_weighted_jacket")
PATTERN_EDIT=dict(EDIT,phase="fixed_width_shamla_endpoints")
SHAMLA_EDIT=dict(EDIT,phase="released_shamla_shoulder_fit")
WINDING_EDIT=dict(EDIT,phase="continuous_winding_proof")

def validate(recipe):
    if recipe not in [dict(operation="nihang_patch",frame=310,width=768,height=768,samples=16,edits=[edit]) for edit in (NECK_EDIT,FALL_EDIT,RETHREAD_EDIT,MOUNTED_SHAMLA_EDIT,LAYER_EDIT,SEWN_EDIT,POSED_EDIT,JACKET_EDIT,PATTERN_EDIT,SHAMLA_EDIT,WINDING_EDIT,EDIT,FIT_EDIT,SMOOTH_EDIT,PORTRAIT_EDIT,REVEAL_EDIT,TUCK_EDIT,CLEAR_EDIT,LID_EDIT,SKIN_EDIT,BEARD_EDIT,JAW_EDIT,LOCKS_EDIT,*GROOM_EDITS,*RIDER554_EDITS)]:
        raise ValueError("RIDER_LOFT_RECIPE")

def material(bpy,part,path):
    m=bpy.data.materials.new("Indigo folded cotton" if part=="cloth" else "Dark curled facial hair")
    m.use_nodes=True
    tr=m.node_tree; sh=tr.nodes["Principled BSDF"]
    sh.inputs["Roughness"].default_value=.83
    sh.inputs["Specular IOR Level"].default_value=.22
    tex=tr.nodes.new("ShaderNodeTexImage");tex.image=bpy.data.images.load(str(path));tex.image.pack()
    tr.links.new(tex.outputs["Color"],sh.inputs["Base Color"])
    bump=tr.nodes.new("ShaderNodeBump");bump.inputs["Strength"].default_value=.22;bump.inputs["Distance"].default_value=.021 if part=="cloth" else .013
    tr.links.new(tex.outputs["Color"],bump.inputs["Height"]);tr.links.new(bump.outputs["Normal"],sh.inputs["Normal"])
    if part=="beard":tr.links.new(tex.outputs["Alpha"],sh.inputs["Alpha"])
    return m

def mesh(bpy,name,verts,faces):
    m=bpy.data.meshes.new(name);m.from_pydata(verts,[],faces);m.update()
    obj=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(obj)
    for p in m.polygons:p.use_smooth=True
    return obj

def build(out,job,control,h):
    import bpy, numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    validate(job["recipe"]);root=Path(job["repository_root"]).resolve(strict=True);parent=Path(job["parent_native"]).resolve(strict=True)
    handlers={e["phase"]:f for e,f in [(FIT_EDIT,"sikh_rider_articulation.py"),(SMOOTH_EDIT,"sikh_rider_finish.py"),(PORTRAIT_EDIT,"sikh_rider_portrait.py"),(REVEAL_EDIT,"sikh_rider_reveal.py"),(TUCK_EDIT,"sikh_rider_tuck.py"),(CLEAR_EDIT,"sikh_rider_clearance.py"),(LID_EDIT,"sikh_rider_lids.py"),(SKIN_EDIT,"sikh_rider_skinfill.py"),(BEARD_EDIT,"sikh_rider_beard.py"),(JAW_EDIT,"sikh_rider_jaw.py"),(LOCKS_EDIT,"sikh_rider_locks.py")]}
    handlers[NECK_EDIT["phase"]]="rider_cowl578.py"
    handlers[FALL_EDIT["phase"]]="rider_fall578.py"
    handlers[RETHREAD_EDIT["phase"]]="rider_retuck578.py"
    handlers[MOUNTED_SHAMLA_EDIT["phase"]]="rider_mounted_shamla578.py"
    handlers[LAYER_EDIT["phase"]]="rider_outer578.py"
    handlers[SEWN_EDIT["phase"]]="sikh_rider_sewn577.py"
    handlers[POSED_EDIT["phase"]]="sikh_rider_drape577.py"
    handlers[JACKET_EDIT["phase"]]="sikh_rider_jacket576.py"
    handlers[PATTERN_EDIT["phase"]]="sikh_rider_shamla574.py"
    handlers[SHAMLA_EDIT["phase"]]="sikh_rider_shamla573.py"
    handlers[WINDING_EDIT["phase"]]="sikh_rider_winding570.py"
    phase=job["recipe"]["edits"][0]["phase"]
    if phase in (*GROOM_PHASES,*RIDER554_PHASES):
        import importlib.util
        spec = importlib.util.spec_from_file_location("rider_rooted_groom", Path(__file__).with_name("sikh_rider_drape554.py" if phase in RIDER554_PHASES else "sikh_rider_rootgroom.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.build(out, root, parent, control, h, phase)
    if phase in handlers:
        import importlib.util
        spec=importlib.util.spec_from_file_location("rider_dressed_phase",Path(__file__).with_name(handlers[phase]))
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        return mod.build(out,root,parent,control,h)
    if parent!=(root/PARENT).resolve(strict=True):raise ValueError("RIDER_LOFT_EXACT_SOURCE")
    guides=root/".runtime/art-direction/sikh552-head/guides"
    for n,q in FILES.items():h.checked(guides/n,q)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_LOFT_UNSAFE_DEPENDENCY")
    head=bpy.data.objects["Sikh rider head"]
    # These exact four experimental meshes are replaced only in the derivative.
    for n in ("Crown lining","Forehead undercloth","Pagg | continuous wrapped cloth and tucked end","Beard | cheek, jaw and moustache growth"):
        bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
    head["mf_loft"]=True
    dg=bpy.context.evaluated_depsgraph_get()
    skin=BVHTree.FromObject(head,dg)
    rng=Random(1301)
    for part in ("beard","cloth"):
        grid=np.load(guides/(part+"-loft.npy"),allow_pickle=False)
        if grid.shape!=(175,321,3) or not np.isfinite(grid).all() or np.max(abs(grid))>2.5:raise ValueError("RIDER_LOFT_INPUT_BOUNDS")
        nr,nc,_=grid.shape
        if part=="beard":
            for j in range(nr):
                for k in range(nc):
                    x,y,z=grid[j,k]
                    if z < -.90:continue
                    a=2*pi*k/(nc-1)-pi
                    d=Vector((sin(a),-cos(a),0))
                    hit,_,_,_=skin.ray_cast(Vector((0,0,float(z)))+d*3,-d,4)
                    if hit is None:continue
                    blend=max(0,min(1,(z+.90)/.44))
                    blend=blend*blend*(3-2*blend)
                    growth=.034+.062*max(0,min(1,(-z+.05)/.77))
                    old=Vector((float(x),float(y),float(z)))
                    grid[j,k]=list(old.lerp(hit+d*growth,blend))
        vs=[tuple(row) for row in grid.reshape(-1,3)]
        uvs=[(i/(nc-1),j/(nr-1)) for j in range(nr) for i in range(nc)]
        faces=[(j*nc+k,j*nc+k+1,(j+1)*nc+k+1,(j+1)*nc+k) for j in range(nr-1) for k in range(nc-1)]
        first_tail=len(vs);covered=[]
        if part=="cloth":
            # The free section literally shares vertices with the crown at the
            # right ear. It can hang there or cross the face and tuck at the left.
            anchor=[int(nc*.257)+k for k in range(11)]
            centers=[Vector(vs[k]) for k in anchor]
            center=sum(centers,Vector((0,0,0)))/len(centers)
            start=anchor
            for i in range(1,78):
                t=i/77;new=[]
                for j,edge in enumerate(centers):
                    u=j/(len(centers)-1)-.5
                    width=.22+.24*sin(pi*t)**.65
                    angle=.90+5*t+.46*sin(t*6)
                    delta=Vector((width*u*cos(angle),width*u*sin(angle),.075*sin(4*u+3*t)*t))
                    p=center+Vector((.19*t-.05*sin(5*t),.51*t+.10*sin(3*t),-2.03*t)) + delta
                    p=p.lerp(edge,min(1,max(0,1-t*9)))
                    new.append(len(vs));vs.append(tuple(p));uvs.append((.704+u*.072,.12+t*.56))
                    # Conform the upper and lower edges around nose, cheek and
                    # moustache, preserving clearance at both tucked ends.
                    a=-1.54+3.10*t;span=sin(pi*t)**.72
                    z=(1-span)*(center.z+.08*t)+span*(-.27+.93*u)+.035*sin(9*u+1.2)*span
                    d=Vector((sin(a),-cos(a),0))
                    hit,_,_,_=skin.ray_cast(Vector((0,0,z))+d*3,-d,4)
                    dist=(hit.dot(d) if hit else .95)+.10+.12*span+.04*cos(5*pi*u+2*t)*span
                    q=Vector((d.x*dist,d.y*dist,z))
                    if t<.14:q=edge.lerp(q,t/.14)
                    covered.append(tuple(q))
                for k in range(len(start)-1):faces.append((start[k],new[k],new[k+1],start[k+1]))
                start=new
        name="Pagg | continuous wrapped cloth and tucked end" if part=="cloth" else "Beard | cheek, jaw and moustache growth"
        obj=mesh(bpy,name,vs,faces);obj.parent=head
        uv=obj.data.uv_layers.new(name="Turnaround UV")
        uv.data.foreach_set("uv",np.array([uvs[loop.vertex_index] for loop in obj.data.loops],np.float32).ravel())
        obj.data.materials.append(material(bpy,part,guides/(part+"-atlas.png")))
        if part=="cloth":
            group=obj.vertex_groups.new(name="Released cloth end");group.add(list(range(first_tail,len(vs))),1,"REPLACE")
            obj.shape_key_add(name="Uncovered")
            shape=obj.shape_key_add(name="Cover tucked above left ear")
            for i,co in enumerate(covered):shape.data[first_tail+i].co=co
            solid=obj.modifiers.new("Cotton thickness","SOLIDIFY");solid.thickness=.012;solid.offset=-1
            obj["construction"]="One joined crown and tail surface. Neutral state for the uncovered face. Cover shape is a static fitting trial."
        else:
            obj["material_detail"]="Multi-view beard colour on volumetric jaw growth with editable contact and UV."
    bpy.context.view_layer.update()
    snap=h.snapshot(bpy);h.report(out,"snapshot.json",snap)
    h.report(out,"patch-evidence.json",dict(fit_source=PARENT,inputs=FILES,parts=snap["dressing"]))
    h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
