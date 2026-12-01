"""Smooth the actual draped and groomed envelopes while retaining the eyelid and tuck controls."""
from pathlib import Path
from math import pi,cos,sin
from random import Random
SOURCE=".runtime/factory-native/sikh552-rider-face-turban-c7-articulate-dress/scene.blend"
SHA="40b94721cd883d4bc2d401e966440fdaa7bc1e2e94adfb74155bbd172334358f"
FILES={"beard-smooth.npy":"443457004e97f557de926089f1ba8b3b1591f7eb1851ee80eef50d0373e2afc1","beard-smooth.png":"12dd9a72720893293ac6634e4db754d587b88accbbbd5c7926fd5b2c13e91a5b","cloth-smooth.npy":"d9fd1dd37188f5f8c885a04df852c09224fcd068fffcafb0cecd74f1a7f33a65","cloth-smooth.png":"e5867ad49ce87a715d1eb7182bc29659d33f81a8cd8368814b24496ace8b9c83"}
def build(out,root,parent,control,h):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    crown_sources = {"sikh552-rider-face-turban-c308-sidehem568-dress":"sikh_rider_skinseat568.py",
        "sikh552-rider-face-turban-c307-meridians568-dress":"sikh_rider_sidehem568.py",
        "sikh552-rider-face-turban-c306-hemfacing568-dress":"sikh_rider_meridians568.py",
        "sikh552-rider-face-turban-c305-lapcontrol568-dress":"sikh_rider_facing568.py",
        "sikh552-rider-face-turban-c304-sewnturn568-dress":"sikh_rider_wrapowner568.py",
        "sikh552-rider-face-turban-c299-twirlreliefbasegatherfringelocksgrainarcbendround567-dress":"sikh_rider_frontal568.py",
        "sikh552-rider-face-turban-c272-volume567-dress":"sikh_rider_seat567.py",
        "sikh552-rider-face-turban-c271-peak567-dress":"sikh_rider_volume567.py",
        "sikh552-rider-face-turban-c270-crestfall567-dress":"sikh_rider_peak567.py",
                     "sikh552-rider-face-turban-c269-visible567-dress":"sikh_rider_crestfall567.py",
                     "sikh552-rider-face-turban-c268-bias567-dress":"sikh_rider_visible567.py",
                     "sikh552-rider-face-turban-c267-affine567-dress":"sikh_rider_bias567.py",
                     "sikh552-rider-face-turban-c266-radial567-dress":"sikh_rider_affine567.py",
                     "sikh552-rider-face-turban-c265-fourpanel567-dress":"sikh_rider_radial567.py",
                     "sikh552-rider-face-turban-c264-seam567-dress":"sikh_rider_fourpanel567.py",
                     "sikh552-rider-face-turban-c263-settled567-dress":"sikh_rider_seam567.py",
                     "sikh552-rider-face-turban-c262-registered567-dress":"sikh_rider_settled567.py",
                     "sikh552-rider-face-turban-c261-fitread567-dress":"sikh_rider_registered567.py",
                     "sikh552-rider-face-turban-c260-outerturn567-dress":"sikh_rider_fitread567.py",
                     "sikh552-rider-face-turban-c259-contact567-dress":"sikh_rider_outerturn567.py",
                     "sikh552-rider-face-turban-c258-corners567-dress":"sikh_rider_contact567.py",
                     "sikh552-rider-face-turban-c257-draped567-dress":"sikh_rider_corners567.py",
                     "sikh552-rider-face-turban-c256-back567-dress":"sikh_rider_draped567.py",
                     "sikh552-rider-face-turban-c255-edge567-dress":"sikh_rider_back567.py",
                     "sikh552-rider-face-turban-c253-cotton567-dress":"sikh_rider_margin567.py",
                     "sikh552-rider-face-turban-c252-sections567-dress":"sikh_rider_cotton567.py",
                     "sikh552-rider-face-turban-c251-wound567-dress":"sikh_rider_sections567.py",
                     "sikh552-rider-face-turban-c250-neutral567-dress":"sikh_rider_courses567.py",
                     "sikh552-rider-face-turban-c248-crease565-dress":"sikh_rider_wound567.py",
                     "sikh552-rider-face-turban-c247-cross565-dress":"sikh_rider_creased565.py",
                     "sikh552-rider-face-turban-c246-turn565-dress":"sikh_rider_turn565.py",
                     "sikh552-rider-face-turban-c245-fair565-dress":"sikh_rider_turn565.py",
                     "sikh552-rider-face-turban-c244-lapform565-dress":"sikh_rider_lapped565.py",
                     "sikh552-rider-face-turban-c243-shell565-dress":"sikh_rider_lapped565.py",
                     "sikh552-rider-face-turban-c242-layer565-dress":"sikh_rider_shell565.py",
                     "sikh552-rider-face-turban-c241-hem565-dress":"sikh_rider_layers565.py",
                     "sikh552-rider-face-turban-c240-pressed565-dress":"sikh_rider_hem565.py",
                     "sikh552-rider-face-turban-c239-ridge565-dress":"sikh_rider_pressed565.py",
                     "sikh552-rider-face-turban-c238-indigo565-dress":"sikh_rider_ridge565.py",
                     "sikh552-rider-face-turban-c237-textile565-dress":"sikh_rider_textile565.py",
                     "sikh552-rider-face-turban-c236-outline565-dress":"sikh_rider_textile565.py",
                     "sikh552-rider-face-turban-c235-lap565-dress":"sikh_rider_outline565.py",
                     "sikh552-rider-face-turban-c234-fold565-dress":"sikh_rider_crownshape565.py",
                     "sikh552-rider-face-turban-c233-planes565-dress":"sikh_rider_crownshape565.py",
                     "sikh552-rider-face-turban-c232-brow565-dress":"sikh_rider_crownshape565.py",
                     "sikh552-rider-face-turban-c231-crest565-dress":"sikh_rider_crownshape565.py",
                     "sikh552-rider-face-turban-c229-quarters564-dress":"sikh_rider_crownshape565.py",
                     "sikh552-rider-face-turban-c222-liplocks563-dress":"sikh_rider_crown564.py",
                     "sikh552-rider-face-turban-c225-seat564-dress":"sikh_rider_temples564.py",
                     "sikh552-rider-face-turban-c226-temples564-dress":"sikh_rider_winding564.py",
                     "sikh552-rider-face-turban-c227-winding564-dress":"sikh_rider_winding564.py",
                     "sikh552-rider-face-turban-c228-cotton564-dress":"sikh_rider_winding564.py"}
    if parent.name == "scene.blend" and parent.parent.name in crown_sources:
        import importlib.util
        spec = importlib.util.spec_from_file_location("rider_crown_seat", Path(__file__).with_name(crown_sources[parent.parent.name]))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.build(out,root,parent,control,h)
    if parent!=(root/SOURCE).resolve(strict=True):raise ValueError("RIDER_FINISH_SOURCE")
    h.checked(parent,SHA)
    guides=root/".runtime/art-direction/sikh552-head/guides"
    for n,sha in FILES.items():h.checked(guides/n,sha)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_SURFACE_DRIVER")
    head=bpy.data.objects["Sikh rider head"];skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    for part,name in (("cloth","Pagg | continuous wrapped cloth and tucked end"),("beard","Beard | cheek, jaw and moustache growth")):
        obj=bpy.data.objects[name];grid=np.load(guides/(part+"-smooth.npy"),allow_pickle=False)
        if grid.shape!=(175,321,3) or not np.isfinite(grid).all() or abs(grid).max()>2.5:raise ValueError("RIDER_SURFACE_DOMAIN")
        nr,nc,_=grid.shape
        if part=="beard":
            for j in range(nr):
                for k in range(nc):
                    x,y,z=grid[j,k];angle=(k/(nc-1)*2-1)*pi
                    if z<-.92:continue
                    d=Vector((sin(angle),-cos(angle),0))
                    p,_,_,_=skin.ray_cast(Vector((0,0,float(z)))+d*3,-d,4)
                    if p is None:continue
                    t=min(1,max(0,(z+.92)/.52));t=t*t*(3-2*t)
                    grid[j,k]=Vector((float(x),float(y),float(z))).lerp(p+d*(.028+.04*min(1,max(0,(-z-.18)/.55))),t)
        coords=np.array([v.co[:] for v in obj.data.vertices],dtype=np.float32)
        new=coords.copy();new[:nr*nc]=grid.reshape(-1,3)
        if part=="cloth":
            # Attach the loose selvage to the new base while keeping the tuck
            # on the far side of the face and the neutral end on the shoulder.
            tail=nr*nc;anchor=int(nc*.257);delta=new[anchor:anchor+11]-coords[anchor:anchor+11]
            keys=obj.data.shape_keys.key_blocks
            for j in range(77):
                t=(j+1)/77
                new[tail+11*j:tail+11*(j+1)]+=delta*(1-t)**2
            for key in keys:
                points=np.array([v.co[:] for v in key.data],np.float32)
                points[:tail]=new[:tail]
                if key==keys[0]:points[tail:]=new[tail:]
                else:
                    for j in range(12):
                        points[tail+11*j:tail+11*(j+1)]+=delta*(1-(j+1)/12)
                key.data.foreach_set("co",points.ravel())
            keys["Cover tucked above left ear"].value=0.
            obj.modifiers["Cotton thickness"].use_rim=False
            group=obj.vertex_groups.new(name="Joined rear seam")
            group.add([j*nc+k for j in range(nr) for k in (0,nc-1)],1.,"REPLACE")
            weld=obj.modifiers.new("Close duplicate rear seam","WELD");weld.vertex_group=group.name;weld.merge_threshold=.00005
            obj.modifiers.move(len(obj.modifiers)-1,0)
        obj.data.vertices.foreach_set("co",new.ravel());obj.data.update()
        tree=obj.data.materials[0].node_tree;image=next(n for n in tree.nodes if n.type=="TEX_IMAGE")
        image.image=bpy.data.images.load(str(guides/(part+"-smooth.png")));image.image.pack()
        bs=next(n for n in tree.nodes if n.type=="BSDF_PRINCIPLED")
        bs.inputs["Specular IOR Level"].default_value=.035 if part=="beard" else .12
        next(n for n in tree.nodes if n.type=="BUMP").inputs["Strength"].default_value=.005 if part=="beard" else .045
        if part=="beard":
            rng=Random(5528)
            curve=bpy.data.curves.new("Beard perimeter flyaways","CURVE");curve.dimensions="3D";curve.resolution_u=1;curve.bevel_depth=.002;curve.bevel_resolution=0
            wisps=bpy.data.objects.new("Beard | loose curl ends",curve);bpy.context.scene.collection.objects.link(wisps);wisps.parent=obj
            for tint in ((.017,.012,.008),(.030,.019,.012),(.051,.035,.025)):
                mat=bpy.data.materials.new("Individual beard fibre");mat.use_nodes=True;sh=mat.node_tree.nodes["Principled BSDF"];sh.inputs["Base Color"].default_value=(*tint,1);sh.inputs["Roughness"].default_value=.86;sh.inputs["Specular IOR Level"].default_value=.06;curve.materials.append(mat)
            for _ in range(2100):
                k=rng.randrange(60,261);angle=(k/(nc-1)*2-1)*pi
                j=rng.randrange(8,68)
                p=Vector(grid[j,k]);idx=rng.randrange(-7,8);length=rng.randrange(7,23);phase=rng.uniform(0,6.28);r=rng.uniform(.008,.021)
                line=curve.splines.new("POLY");line.points.add(11);line.material_index=rng.choices((0,1,2),(.52,.40,.08))[0]
                for i,pt in enumerate(line.points):
                    t=i/11;row=j-length*t;bend=k+idx*t+3*sin(t*pi*1.5+phase)*t
                    v=Vector(grid[max(0,round(row)),round(bend)]) if row>=0 else Vector(grid[0,round(bend)])+Vector((0,0,row*.010))
                    v.x+=sin(angle)*(.003+.023*t)+r*sin(phase+6*t)*t;v.y-=cos(angle)*(.003+.023*t)
                    pt.co=(*v,1);pt.radius=(.27+.71*sin(min(1,t*4)*pi/2))*(1-.91*t)
    bpy.context.view_layer.update()
    h.report(out,"patch-evidence.json",dict(parent=SHA,inputs=FILES,rest=head.data.shape_keys.key_blocks[0].name))
    h.report(out,"snapshot.json",h.snapshot(bpy));h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
