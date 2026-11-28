"""Reopen the exact dressed source, measure visible layers and create the licensed facial keys."""
from pathlib import Path
SOURCE=".runtime/factory-native/sikh552-rider-face-turban-c6-loft-dress/scene.blend"
HASH="a814940b6a0dcf3de36a337259f63951f297059c287b23dac45110a1657ab4c3"
def build(out,root,parent,control,h):
    import bpy, addon_utils, importlib, os, pwd, sys
    import numpy as np
    if parent!=(root/SOURCE).resolve(strict=True):raise ValueError("RIDER_ARTICULATION_PARENT")
    h.checked(parent,HASH)
    extensions=Path(pwd.getpwuid(os.getuid()).pw_dir)/"Library/Application Support/Blender"/(".".join(map(str,bpy.app.version[:2])))/"extensions/user_default"
    sys.path.insert(0,str(extensions))
    if addon_utils.enable("keentools",default_set=True) is None:raise ValueError("FACEBUILDER_EXTENSION_ENABLE")
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_FACS_DRIVER")
    cfg=importlib.import_module("keentools.addon_config").fb_settings()
    head=cfg.get_head(0)
    obj=head.headobj
    count=importlib.import_module("keentools.utils.blendshapes").create_facs_blendshapes(obj,head.model_scale)
    if count<45:raise ValueError("FACEBUILDER_FACS_INCOMPLETE:"+str(count))
    crown=bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"]
    beard=bpy.data.objects["Beard | cheek, jaw and moustache growth"]
    key=crown.data.shape_keys.key_blocks["Cover tucked above left ear"]
    initial=dict(show_only_shape_key=crown.show_only_shape_key,value=key.value,active=crown.active_shape_key_index)
    crown.show_only_shape_key=False;crown.active_shape_key_index=0;key.value=0
    for o in (crown,beard):
        tr=o.data.materials[0].node_tree
        bump=next(n for n in tr.nodes if n.type=="BUMP")
        bump.inputs["Strength"].default_value=.06 if o==crown else .025
    # Replacement albedo for the unseen posterior skin and the photographed
    # collar on the open neck rim. An attribute keeps the intact facial UV.
    mat=obj.data.materials[0];tr=mat.node_tree;tex=next(n for n in tr.nodes if n.type=="TEX_IMAGE")
    attr=obj.data.attributes.new("Nape finish","FLOAT","POINT")
    for v,a in zip(obj.data.vertices,attr.data):
        x,y,z=v.co
        a.value=max(min(1,max(0,(y+.015)/.36)),min(1,max(0,(-z-1.00)/.27)))
    mark=tr.nodes.new("ShaderNodeAttribute");mark.attribute_name=attr.name
    mix=tr.nodes.new("ShaderNodeMixRGB")
    tr.links.new(mark.outputs["Fac"],mix.inputs[0]);tr.links.new(tex.outputs["Color"],mix.inputs[1])
    noise=tr.nodes.new("ShaderNodeTexNoise");noise.inputs["Scale"].default_value=35
    ramp=tr.nodes.new("ShaderNodeValToRGB");ramp.color_ramp.elements[0].color=(.16,.070,.035,1);ramp.color_ramp.elements[1].color=(.25,.128,.066,1)
    tr.links.new(noise.outputs["Fac"],ramp.inputs[0]);tr.links.new(ramp.outputs[0],mix.inputs[2])
    for link in list(tex.outputs["Color"].links):
        if link.to_node!=mix:tr.links.new(mix.outputs[0],link.to_socket)
    alpha=tex.outputs.get("Alpha")
    if alpha:
        for link in list(alpha.links):
            a=link.to_socket;tr.links.remove(link)
            if a.type=="VALUE":a.default_value=1.
    bpy.context.view_layer.update()
    dims={}
    for o in (obj,crown,beard):
        evaluated=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
        vertices=np.array([v.co[:] for v in evaluated.data.vertices])
        dims[o.name]=dict(bounds=[vertices.min(0).tolist(),vertices.max(0).tolist()],matrix=[list(r) for r in o.matrix_world],mats=[m.name for m in o.data.materials])
    evidence=dict(initial_crown=initial,geom=dims,facs=count,names=[k.name for k in obj.data.shape_keys.key_blocks],materials=[(n.name,n.type) for n in tr.nodes])
    h.report(out,"patch-evidence.json",evidence);h.report(out,"snapshot.json",h.snapshot(bpy));h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
