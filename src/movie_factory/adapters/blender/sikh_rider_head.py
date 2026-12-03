"""Fixed, two-photo FaceBuilder solve for the recurring Sikh rider.

The operator uses the installed add-on in a disposable Blender process. Only
the two reviewed images may supply pixels. Its output is a fitted source,
requiring separate visual review before use as a principal.
"""
import hashlib
import json
from pathlib import Path
import sys

SOURCE = ".runtime/art-direction/series01-sikh257/hero-05/hero-control.blend"
PARENT_HASH = "17859208eff3492a6b90212101cf75bd7acf5ed18e3766773ee2676498084cd4"
GUIDES = {
    "fit-front.png": "6ba8178b2cf91566158ad7d9290ecec00be44f1c9fa7e214f1fe158d66b68416",
    "fit-oblique.png": "54e188798ea6434664a5aedd2a743cce6bd647381821d829e44f8a647ac57e40",
}
PROFILE = dict(width=768,height=768,samples=16)
EDIT = dict(kind="sikh_rider_facebuilder_fit",target="Sikh rider head",phase="two_view_fit")
VIEW = "sikh_rider_head_study"
VIEWS = {310:"front",311:"left",312:"right",313:"profile",314:"rear-oblique",315:"rear"}

CHECK_VIEWS={316:("skin-only",28),317:("crown-only",0),318:("hair-only",0),319:("covered",28),320:("blink",28),321:("gaze",28),322:("returned",28),323:("reveal",32),324:("high-rear",151),325:("blink-front",0),326:("gaze-front",0),327:("return-front",0),328:("ear-covered",87),329:("ear-cutaway",87),330:("ear-bare",87),331:("half-blink",28),332:("eye-mask-open",0),333:("eye-mask-closed",0),334:("released-tail",-137),335:("covered-tail",-137)}

CHECK_VIEWS.update({336:("shoulder-released",-34),337:("shoulder-covered",-34),338:("shoulder-rear",-141),339:("raised-quarter",-34),340:("raised-half",-34),341:("raised-three-quarter",-34),342:("shoulder-profile",-77),343:("face-frontal",0),344:("root-detail",-107),345:("root-cutaway",-107),346:("root-anatomy",-107),347:("full-ear-drape",-107),348:("full-ear-inspection",-107),349:("pinna-worn-worst",0),350:("pinna-bare-control",0),351:("pinna-worn-side",-107),352:("pinna-worn-reveal",32),353:("low-frontal-worn",0)})

CHECK_VIEWS.update({354:('sideburn-under-wrap',-107),355:('sideburn-exposed',-107),356:('sideburn-worn',-107),357:('auricle-clay',-107),358:('auricle-albedo',-107),359:('auricle-original-clay',-107)})
CHECK_VIEWS.update({364:('ear-terminal',87),365:('cotton-macro',-18)})
CHECK_VIEWS[366]=('released-weave',-22)
CHECK_VIEWS.update({367:('profile-components',88),369:('continuous-tuck',87),370:('covered-opposite',-59)})
NASAL_TARGETS={380:('front','shadow'),381:('front','mid'),382:('front','light'),
              383:('oblique','shadow'),384:('oblique','mid'),385:('oblique','light')}
NASAL_REFLECTANCE={'shadow':(.11,.042,.020),'mid':(.34,.155,.080),'light':(.67,.36,.205)}
CHECK_VIEWS.update({f:('skin-target-'+angle+'-'+level,0) for f,(angle,level) in NASAL_TARGETS.items()})
CHECK_VIEWS.update({376:('source-front-bare',0),377:('front-pigment',0),378:('front-clay',0),379:('source-front-worn',0)})
CHECK_VIEWS.update({374:('nasal-clay',34),375:('nasal-pigment',34)})
CHECK_VIEWS.update({371:('source-oblique-bare',34),372:('source-oblique-worn',34),373:('source-oblique-sideburn',34)})
CHECK_VIEWS.update({360:('temple-without-cotton',0),361:('temple-without-groom',0),362:('temple-material-ids',0),363:('temple-bare-ids',0)})

def validate_fit(recipe):
    if recipe != dict(operation="nihang_patch",frame=310,edits=[EDIT],**PROFILE):
        raise ValueError("SIKH_FACE_RECIPE")

def validate_view(recipe):
    if recipe == dict(operation="nihang_save",frame=310,view=VIEW,**PROFILE): return recipe
    if (recipe.get("operation") != "nihang_render" or recipe.get("frame") not in {**VIEWS,**CHECK_VIEWS}
        or recipe != dict(operation="nihang_render",frame=recipe["frame"],view=VIEW,**PROFILE)):
        raise ValueError("SIKH_FACE_VIEW")
    return recipe

def checked(path, digest):
    if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("SIKH_FACE_SOURCE_CHANGED:"+path.name)

def report(out, filename, value):
    (out / filename).write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")

def snapshot(bpy):
    import numpy as np
    h=bpy.data.objects["Sikh rider head"]
    vertices=np.empty(len(h.data.vertices)*3,dtype=np.float32)
    h.data.vertices.foreach_get("co",vertices)
    info={"Sikh rider head":{"vertices":len(h.data.vertices),"faces":len(h.data.polygons),
        "positions":hashlib.sha256(vertices.tobytes()).hexdigest(),"views":json.loads(h["mf_fit_views"]),
        "bounds":[list(x) for x in h.bound_box],"uv_layers":len(h.data.uv_layers)}}

    if h.get("mf_dressed"):
        crown=bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"]
        beard=bpy.data.objects["Beard | cheek, jaw and moustache growth"]
        cloth=np.empty(len(crown.data.vertices)*3,dtype=np.float32)
        crown.data.vertices.foreach_get("co",cloth)
        tex=next(n.image for n in h.data.materials[0].node_tree.nodes if n.type=="TEX_IMAGE" and n.image)
        info["dressing"]={"crown":hashlib.sha256(cloth.tobytes()).hexdigest(),"crown_vertices":len(crown.data.vertices),
                          "beard_curves":len(beard.data.splines) if beard.type=="CURVE" else 0,"beard_vertices":len(beard.data.vertices) if beard.type=="MESH" else 0,"texture_size":list(tex.size),"packed_skin":bool(tex.packed_file)}
    return info

def fit(out,job,control):
    import addon_utils
    import bpy
    import importlib
    import pwd
    import os
    import numpy as np
    validate_fit(job["recipe"])
    root=Path(job["repository_root"]).resolve(strict=True)
    parent=Path(job["parent_native"]).resolve(strict=True)
    if parent != (root/SOURCE).resolve(strict=True):
        raise ValueError("SIKH_FACE_PARENT")
    checked(parent,PARENT_HASH)
    guides=root/".runtime/art-direction/sikh552-head/guides"
    for name,digest in GUIDES.items():
        checked(guides/name,digest)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:
        raise ValueError("SIKH_FACE_PARENT_DRIVER")
    # Start with an empty derivative. The predecessor is only a provenance source.
    bpy.ops.wm.read_factory_settings(use_empty=True)
    account=Path(pwd.getpwuid(os.getuid()).pw_dir)
    extensions=account/"Library/Application Support/Blender"/(".".join(map(str,bpy.app.version[:2])))/"extensions/user_default"
    if not (extensions/"keentools/blender_manifest.toml").is_file():
        raise ValueError("SIKH_FACE_EXTENSION_MISSING")
    sys.path.insert(0,str(extensions))
    addon=addon_utils.enable("keentools",default_set=True,persistent=False)
    if addon is None:
        raise RuntimeError("FACEBUILDER_EXTENSION_ENABLE")
    settings=importlib.import_module("keentools.addon_config").fb_settings()
    head_module=importlib.import_module("keentools.facebuilder.head")
    loader=settings.loader()
    obj=head_module.MESH_OT_FBAddHead.new_head()
    head_module.attrs.add_to_fb_collection(obj)
    loader.set_keentools_attributes(obj)
    obj.name="Sikh rider head"
    head=settings.heads.add()
    head.headobj=obj
    head.reset_sensor_size()
    settings.current_headnum=settings.get_last_headnum()
    index=settings.current_headnum
    fb=loader.get_builder()
    fb.set_use_emotions(False)
    picker=importlib.import_module("keentools.facebuilder.pick_operator")
    picker.configure_focal_mode_and_fixes(fb,head)
    views=[]
    for name in GUIDES:
        cam=loader.add_new_camera_with_image(index,str(guides/name))
        kid=cam.get_keyframe()
        pixels=picker.load_rgba(cam)
        if pixels is None or pixels.shape[:2] != (887,887):
            raise ValueError("FACEBUILDER_IMAGE_DIMENSIONS:"+name)
        faces=fb.detect_faces(pixels,fb.pixel_aspect_ratio(kid))
        if len(faces)!=1 or not fb.detect_face_pose(kid,faces[0]):
            raise ValueError("FACEBUILDER_SINGLE_FACE_POSE:"+name)
        fb.remove_pins(kid)
        fb.add_preset_pins_and_solve(kid)
        count=fb.pins_count(kid)
        if count<8:
            raise ValueError("FACEBUILDER_INSUFFICIENT_PINS:"+name)
        loader.update_camera_pins_count(index,len(views))
        cam.cam_image.pack()
        views.append(dict(source=name,keyframe=kid,pins=count,sha256=GUIDES[name]))
    picker.update_head_mesh_non_neutral(fb,head)
    loader.update_all_camera_positions(index)
    loader.update_all_camera_focals(index)
    for cam, view in zip(head.cameras, views, strict=True):
        observations=[]
        for pin in fb.projected_pins(view["keyframe"]):
            src=np.asarray(pin.img_pos,dtype=float)
            mesh=np.asarray(pin.surface_point,dtype=float)
            if src.shape != (2,) or mesh.shape != (2,) or not np.isfinite([src,mesh]).all():
                raise ValueError("FACEBUILDER_NONFINITE_PIN")
            observations.append({"source_px":src.tolist(),"mesh_px":mesh.tolist(),"residual_px":float(np.linalg.norm(src-mesh))})
        if len(observations)!=view["pins"]:
            raise ValueError("FACEBUILDER_PIN_READBACK")
        view.update(landmarks=observations,focal_mm=float(cam.camobj.data.lens),camera_world=[list(row) for row in cam.camobj.matrix_world])
    coords=np.array([v.co[:] for v in obj.data.vertices])
    if not np.isfinite(coords).all() or np.min(np.ptp(coords,axis=0))<=0 or len(head.cameras)!=2:
        raise ValueError("FACEBUILDER_DEGENERATE_HEAD")
    loader.save_fb_serial_and_image_pathes(index)
    obj["mf_fit_views"]=json.dumps(views)
    bpy.context.view_layer.update()
    snap=snapshot(bpy)
    if not np.isfinite(snap[obj.name]["bounds"]).all():
        raise ValueError("FACEBUILDER_INVALID_MESH")
    diag=control.script_diagnostics(bpy)
    if diag["blocked_drivers"]:
        raise ValueError("FACEBUILDER_OUTPUT_DRIVER")
    report(out,"snapshot.json",snap)
    report(out,"patch-evidence.json",{"parent":SOURCE,"native_fit":snap,"image_roles":"geometry input only"})
    report(out,"dependencies.json",control.dependencies(bpy,root))
    report(out,"script-diagnostics.json",diag)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["snapshot.json","dependencies.json","patch-evidence.json","script-diagnostics.json","scene.blend"]

def study(out,job,control):
    import bpy
    from mathutils import Vector
    from math import radians,sin,cos
    q=validate_view(job["recipe"])
    root=Path(job["repository_root"]).resolve(strict=True)
    parent=Path(job["parent_native"]).resolve(strict=True)
    if not parent.is_relative_to(root/".runtime/factory-native") or parent.name!="scene.blend":
        raise ValueError("SIKH_FACE_STUDY_PARENT")
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    head=bpy.data.objects["Sikh rider head"]
    snap=snapshot(bpy)
    if q["operation"]=="nihang_save":
        diag=control.script_diagnostics(bpy)
        if diag["blocked_drivers"]: raise ValueError("SIKH_FACE_STUDY_DRIVER")
        report(out,"snapshot.json",snap)
        report(out,"dependencies.json",control.dependencies(bpy,root))
        report(out,"script-diagnostics.json",diag)
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
        return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json"]
    if s.get('jacket576') and (q['frame'] in (310,311,312,315) or (s.get('drape577') and q['frame'] in (319,324)) or (s.get('mounted_shamla578') and q['frame'] in (328,329,344,345))):
        import importlib.util
        spec=importlib.util.spec_from_file_location('jacket576',Path(__file__).with_name('sikh_rider_jacket576.py'))
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        return module.capture(out,s,q,report,control,root,snap)
    studio=bpy.data.collections.get("Portrait setup")
    if studio:studio.hide_render=True
    clay=bpy.data.materials.new("Untextured neutral clay")
    clay.diffuse_color=(0.41,0.39,0.36,1)
    clay.use_nodes=True
    clay.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=clay.diffuse_color
    clay.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=0.67
    if not head.get("mf_dressed"): s.view_layers[0].material_override=clay
    corners=[head.matrix_world@Vector(c) for c in head.bound_box]
    center=sum(corners,Vector((0,0,0)))/8
    height=max(c.z for c in corners)-min(c.z for c in corners)
    if head.get("mf_dressed"):
        center.z=.06
        height=3.82
    s.render.engine="CYCLES"
    s.cycles.samples=q["samples"]
    s.cycles.use_denoising=True
    s.world=bpy.data.worlds.new("Portrait studio")
    s.world.use_nodes=True
    s.world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.12,0.14,0.18,1)
    angles={310:0,311:-32,312:36,313:88,314:143,315:180,**{f:a for f,(_,a) in CHECK_VIEWS.items()}}
    azimuth=radians(angles[q["frame"]])
    if q["frame"] in CHECK_VIEWS:
        crown=bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"]
        beard=bpy.data.objects["Beard | cheek, jaw and moustache growth"]
        if q['frame'] in (371,373,374,375,376,377,378) or q['frame'] in NASAL_TARGETS:
            for ob in bpy.context.scene.objects:
                if (ob==crown or ob.name.startswith(('Forehead undercloth','Crown lining')) or
                    ((q['frame'] in (371,374,375,376,377,378) or q['frame'] in NASAL_TARGETS) and ob.name.startswith(('Beard |','Moustache |')))):
                    ob.hide_render=True
        if q["frame"]==353:azimuth=radians(float(crown.get('pinna_worst_az',12.0)))
        if 360<=q['frame']<=363:
            azimuth=radians(float(crown['pinna_worst_az']))
            for ob in bpy.context.scene.objects:
                if q['frame'] in (360,363) and (ob==crown or ob.name.startswith(('Forehead undercloth','Crown lining'))):
                    ob.hide_render=True
                if q['frame'] in (361,363) and ob.name.startswith(('Beard |','Moustache |')):
                    ob.hide_render=True
            if q['frame'] in (362,363):
                import importlib.util
                file=Path(__file__).with_name('sikh_rider_seam555.py')
                spec=importlib.util.spec_from_file_location('face_regions',file)
                mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
                mod.face_regions(bpy,head,crown)
        if q["frame"] in (349,350,351,352):
            import importlib.util
            file=Path(__file__).with_name('sikh_rider_seam555.py')
            spec=importlib.util.spec_from_file_location('pinna_inspection',file)
            module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            module.pinna_id(bpy,head)
            if q["frame"] in (349,350):azimuth=radians(float(crown['pinna_worst_az']))
            if q["frame"]==350:
                crown.hide_render=True
                for ob in bpy.context.scene.objects:
                    if ob.name.startswith(('Beard |','Moustache |','Forehead undercloth','Crown lining')):ob.hide_render=True
        if q["frame"] in (354,355,356,357,358,359):
            if q["frame"]!=355:
                center=Vector((-.83,.055,-.19));height=2.15
            if q["frame"]!=356:
                crown.hide_render=True
                for ob in bpy.context.scene.objects:
                    if ob.name.startswith(('Forehead undercloth','Crown lining')):ob.hide_render=True
        if q["frame"] in (357,358,359):
            for ob in bpy.context.scene.objects:
                if ob != head and ob.type in ('MESH','CURVE'):ob.hide_render=True
            if q["frame"] in (357,359):
                for slot in head.material_slots:slot.material=clay
                if q["frame"]==359:
                    for key in head.data.shape_keys.key_blocks:
                        if key.name.startswith('Pinna |'):key.value=0
            else:
                for slot in head.material_slots:
                    mat=slot.material
                    if not mat or not mat.use_nodes:continue
                    nt=mat.node_tree;sh=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
                    if sh and sh.inputs['Base Color'].links:
                        src=sh.inputs['Base Color'].links[0].from_socket
                        destination=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
                        em=nt.nodes.new('ShaderNodeEmission');nt.links.new(src,em.inputs[0]);nt.links.new(em.outputs[0],destination.inputs['Surface'])
        if q["frame"] in (316,317,318):
            beard.hide_render=q["frame"]!=318
            crown.hide_render=q["frame"]!=317
        if q["frame"] in (328,329,330,364):
            center=Vector((.83,.00,.10))
            height=2.1
            if q["frame"]==329 and not crown.get('fit_face555'):
                ghost=bpy.data.materials.new("Inspection - expose crown interior");ghost.use_nodes=True
                nt=ghost.node_tree;nt.nodes.clear();bs=nt.nodes.new("ShaderNodeBsdfTransparent");dst=nt.nodes.new("ShaderNodeOutputMaterial");nt.links.new(bs.outputs[0],dst.inputs[0])
                crown.data.materials[0]=ghost
            if q["frame"]==330:
                crown.hide_render=True;beard.hide_render=True
                for o in bpy.context.scene.objects:
                    if o.name.startswith(("Beard |","Moustache |","Crown lining","Forehead undercloth")):o.hide_render=True
        if q["frame"] in (344,345,346,347,348):
            center=Vector((-.83,.055,-.19));height=2.15
            if q["frame"] in (347,348):center=Vector((-.10,0,-1.26));height=6.98
            if q["frame"] in (345,346,348):
                import importlib.util
                file=Path(__file__).with_name('sikh_rider_seam555.py')
                spec=importlib.util.spec_from_file_location('seam_inspection',file)
                module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
                module.cutaway(bpy,crown,head)
                if q["frame"]==346:crown.hide_render=True
        if crown.get("released_shoulder555") and 336<=q["frame"]<=342:
            center=Vector((-.10,0,-1.26));height=6.98
        if crown.get("fixed_material554"):
            f=q["frame"];cloth=crown.data.shape_keys
            travel={319:1,328:1,329:1,335:1,337:1,339:.25,340:.50,341:.75}
            cloth.eval_time=crown["cover_time"]*travel.get(f,0)
            if 336<=f<=342:
                center=Vector((-.10,0,-.52));height=5.26
        elif q["frame"] in (319,328,329,335) or (crown.get('fit_face555') and q['frame'] in (337,343,364,365,369,370)):
            crown.data.shape_keys.key_blocks["Cover tucked above left ear"].value=1.
        if crown.get('fit_face555') and q['frame'] in (329,334,335,364,369):
            import importlib.util
            file=Path(__file__).with_name('sikh_rider_cover555.py')
            spec=importlib.util.spec_from_file_location('covered_inspection',file)
            mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);mod.inspection(bpy,crown,q['frame'])
            if q['frame'] in (334,335):
                center=Vector((-.1,0,-1.26));height=6.98;azimuth=radians(-34)
        if q['frame']==365:
            center=Vector((-.41,-1.12,-.35));height=.19
        if q['frame']==366:
            center=Vector((-.72,-.57,-2.10));height=.22
        if q['frame'] in NASAL_TARGETS:
            _,level=NASAL_TARGETS[q['frame']]
            material=head.data.materials[0]
            tree=material.node_tree
            colour=tree.nodes['Principled BSDF'].inputs['Base Color']
            for link in list(colour.links):tree.links.remove(link)
            colour.default_value=(*NASAL_REFLECTANCE[level],1)
        if q['frame'] in (374,378):
            for slot in head.material_slots:slot.material=clay
        if q['frame'] in (375,377):
            for slot in head.material_slots:
                mat=slot.material
                if not mat or not mat.use_nodes:continue
                tree=mat.node_tree
                bs=next((n for n in tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
                if bs and bs.inputs['Base Color'].links:
                    source=bs.inputs['Base Color'].links[0].from_socket
                    output=next(n for n in tree.nodes if n.type=='OUTPUT_MATERIAL')
                    diffuse=tree.nodes.new('ShaderNodeEmission')
                    tree.links.new(source,diffuse.inputs[0]);tree.links.new(diffuse.outputs[0],output.inputs['Surface'])
        if q['frame']==367:
            colours={}
            for ob in bpy.context.scene.objects:
                if ob.type not in ('MESH','CURVE') or ob.hide_render:continue
                if ob==head: key,rgb='Skin',(.68,.36,.20)
                elif ob.name.startswith(('Beard |','Moustache |')):key,rgb='Hair',(.33,.55,.17)
                elif ob==crown or ob.name.startswith(('Crown lining','Forehead undercloth')):key,rgb='Cotton',(.10,.21,.60)
                else:key,rgb='Other',(.48,.48,.48)
                if key not in colours:
                    marker=bpy.data.materials.new('Inspection | '+key);marker.use_nodes=True
                    nt=marker.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs['Color'].default_value=(*rgb,1)
                    outnode=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],outnode.inputs[0]);colours[key]=marker
                for slot in ob.material_slots:slot.material=colours[key]
        if q["frame"] in (320,321,322,325,326,327):
            keys=head.data.shape_keys.key_blocks
            lookup={k.name.lower():k for k in keys}
            targets=("eyeBlinkLeft","eyeBlinkRight") if q["frame"] not in (321,326) else ("eyeLookOutLeft","eyeLookInRight")
            for n in targets:lookup[n.lower()].value=.42 if q["frame"] in (321,326) else 1
            if q["frame"] in (321,326):
                for side in ("Right","Left"):
                    eye=bpy.data.objects.get("Rider eye | "+side)
                    if eye:eye.rotation_euler.z=radians(8)
            if q["frame"] in (322,327):
                for n in targets:lookup[n.lower()].value=0
        if q["frame"]==331:
            for side in ("Left","Right"):head.data.shape_keys.key_blocks["eyeBlink"+side].value=.52
        if q["frame"] in (332,333):
            def flat(name,rgb):
                mat=bpy.data.materials.new(name);mat.use_nodes=True;nt=mat.node_tree;nt.nodes.clear()
                e=nt.nodes.new("ShaderNodeEmission");e.inputs[0].default_value=(*rgb,1)
                o=nt.nodes.new("ShaderNodeOutputMaterial");nt.links.new(e.outputs[0],o.inputs[0]);return mat
            dark=flat("Visibility black",(0,0,0));white=flat("Visibility white",(1,1,1))
            head.data.materials[0]=dark
            for ob in bpy.context.scene.objects:
                if ob.name.startswith("Rider eye |"):ob.data.materials[0]=white
                elif ob!=head and ob.type in ("MESH","CURVE"):ob.hide_render=True
            for side in ("Left","Right"):head.data.shape_keys.key_blocks["eyeBlink"+side].value=float(q["frame"]==333)
        bpy.context.view_layer.update()
    def aim(o):
        o.rotation_euler=(center-o.location).to_track_quat("-Z","Y").to_euler()
    fit_crown=bpy.data.objects.get("Pagg | continuous wrapped cloth and tucked end")
    if fit_crown and fit_crown.get("shamla573_fitting") and q["frame"] in (310,312,315,336,337,338,342):
        if q["frame"]==337:
            fit_crown.data.shape_keys.key_blocks["Cover tucked above left ear"].value=1.
        center=Vector((-.05,0,-1.15))
        height=6.55
    cam=bpy.data.cameras.new("Portrait lens")
    camera=bpy.data.objects.new("Head study camera",cam)
    s.collection.objects.link(camera)
    camera.location=center+height*Vector((3*sin(azimuth),-3*cos(azimuth),0.89 if q["frame"]==324 else .05))
    if q["frame"] in (349,350,353,360,361,362,363):
        from math import tan
        camera.location.z=center.z+height*3*tan(radians(float(crown.get('pinna_worst_el',-10.0))))
    aim(camera)
    cam.type="ORTHO"
    cam.ortho_scale=height*1.15
    s.camera=camera
    if q['frame'] in (371,372,373,374,375,376,377,378,379) or q['frame'] in NASAL_TARGETS:
        # Re-use the solved portrait camera. Relative heights of the nose,
        # eyes and ear change in the low reverse-angle inspection camera.
        from mathutils import Matrix
        fitting=next(v for v in snap[head.name]['views'] if v['source']==('fit-front.png' if 376<=q['frame']<=382 else 'fit-oblique.png'))
        camera.matrix_world=Matrix(fitting['camera_world'])
        cam.type='PERSP'
        cam.sensor_fit='HORIZONTAL'
        cam.sensor_width=36.
        cam.lens=fitting['focal_mm']
    if head.get("mf_dressed") and q["frame"] in (323,324):cam.ortho_scale=4.84;camera.location.z-=.16
    for name,offset,intensity in [("Broad key",(-1.1,-1.4,1.3),75),("Fill",(1.1,-1.4,1.3),75),("Rim",(0.3,1.3,1.1),75)]:
        light=bpy.data.lights.new(name,"AREA")
        lamp=bpy.data.objects.new(name,light)
        s.collection.objects.link(lamp)
        lamp.location=center+height*Vector(offset)
        aim(lamp)
        if q["frame"]==323:
            color,level={"Broad key":((1.,.73,.49),1.22),"Fill":((.54,.66,1.),.47),"Rim":((.60,.73,1.),1.7)}[name]
            light.color=color;intensity*=level
        light.energy=intensity*height**2
        light.shape="DISK"
        light.size=height*1.2
    s.render.resolution_x=q["width"]
    s.render.resolution_y=q["height"]
    s.render.resolution_percentage=100
    s.render.image_settings.file_format="PNG"
    s.render.filepath=str(out/"frame.png")
    diag=control.script_diagnostics(bpy)
    if diag["blocked_drivers"]: raise ValueError("SIKH_FACE_STUDY_DRIVER")
    bpy.ops.render.render(write_still=True)
    report(out,"frames.json",{"frames":[dict(frame=q["frame"],view=q["view"],engine=s.render.engine,
            samples=int(s.cycles.samples),camera_matrix=[list(v) for v in camera.matrix_world],
            sha256=hashlib.sha256((out/"frame.png").read_bytes()).hexdigest())]})
    report(out,"snapshot.json",snap)
    report(out,"dependencies.json",control.dependencies(bpy,root))
    report(out,"script-diagnostics.json",diag)
    return ["frame.png","snapshot.json","dependencies.json","script-diagnostics.json","frames.json"]
