"""Use actual closure reference and expose the hidden above-ear insertion for inspection."""
from pathlib import Path
import math
BASE=".runtime/factory-native/sikh552-rider-face-turban-c14-clearance-dress/scene.blend"
SHA="3eb1aacd7940c50df78829bd3894a9e986688125f2dc007e351601d50d9adea1"
REFERENCE="16e5c5d91b6e52c1bb424086cb65d4d1b086bd7518a50869ba21c93916e66049"
def build(out,root,parent,control,h):
    import bpy,numpy as np
    from mathutils import Vector
    import importlib.util
    if parent!=(root/BASE).resolve(strict=True):raise ValueError("RIDER_LID_SOURCE")
    h.checked(parent,SHA)
    guide=root/".runtime/art-direction/sikh552-head/guides/closed-lid-guide.png";h.checked(guide,REFERENCE)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_LID_DRIVER")
    head=bpy.data.objects["Sikh rider head"];mesh=head.data;mat=mesh.materials[0];tr=mat.node_tree;shader=tr.nodes["Principled BSDF"]
    orig=mesh.uv_layers.active.name;prior=shader.inputs["Base Color"].links[0].from_socket
    photo=bpy.data.images.load(str(guide));photo.pack()
    spec=importlib.util.spec_from_file_location("rider_lid_driver",Path(__file__).with_name("face_surface_integration.py"));method=importlib.util.module_from_spec(spec);spec.loader.exec_module(method)
    indices=np.array([l.vertex_index for l in mesh.loops])
    bounds=np.asarray(head.bound_box);cx,cy=bounds.mean(axis=0)[:2]
    tilt=math.atan(.05/3);scale=768/(3.82*1.15)
    for side,native_x,photo_x in (("Right",330,493),("Left",434,761)):
        shape=head.data.shape_keys.key_blocks["eyeBlink"+side]
        xyz=np.array([p.co[:] for p in shape.data])
        x=384+scale*(xyz[:,0]-cx)
        y=384-scale*((xyz[:,2]-.06)*math.cos(tilt)+(xyz[:,1]-cy)*math.sin(tilt))
        sx=photo_x+(x-native_x)*2.71;sy=472.+(y-342.1)*2.68
        uvs=np.stack((sx/1254.,1-sy/1254.),axis=1)
        # Include both canthi, lash line and the fixed neighboring orbital rim.
        # With no blink the original fit's full skin texture is untouched.
        norm=((x-native_x)/36.)**2+((y-336.1)/17.)**2
        weight=np.clip((1.47-norm)/.63,0,1)*np.clip((-.49-xyz[:,1])/.14,0,1)
        layername="Closure projection "+side;atname="Orbit registration "+side
        mesh.uv_layers.new(name=layername);mesh.attributes.new(atname,"FLOAT","POINT")
        mesh.uv_layers[layername].data.foreach_set("uv",uvs[indices].astype(np.float32).ravel());mesh.attributes[atname].data.foreach_set("value",weight.astype(np.float32))
        uv=tr.nodes.new("ShaderNodeUVMap");uv.uv_map=layername;tex=tr.nodes.new("ShaderNodeTexImage");tex.image=photo;tr.links.new(uv.outputs[0],tex.inputs[0])
        marker=tr.nodes.new("ShaderNodeAttribute");marker.attribute_name=atname
        mul=tr.nodes.new("ShaderNodeMath");mul.operation="MULTIPLY";tr.links.new(marker.outputs["Fac"],mul.inputs[0]);method.attach_blink_driver(mul.inputs[1],head,shape.name)
        mix=tr.nodes.new("ShaderNodeMixRGB");tr.links.new(mul.outputs[0],mix.inputs[0]);tr.links.new(prior,mix.inputs[1]);tr.links.new(tex.outputs[0],mix.inputs[2]);prior=mix.outputs[0]
    tr.links.new(prior,shader.inputs["Base Color"]);mesh.uv_layers.active=mesh.uv_layers[orig]
    # Establish the actual above-ear tuck from the fitted pinna, not a generic
    # world height. Follow the existing cloth to its terminal edge underneath
    # the same crown; the reverse views will show whether the joint is legible.
    xyz=np.array([v.co[:] for v in mesh.vertices])
    culled=xyz[(xyz[:,0]>.73)&(xyz[:,1]>-.26)&(xyz[:,1]<.40)&(xyz[:,2]>-.35)&(xyz[:,2]<.52)]
    side=culled[culled[:,0]>np.quantile(culled[:,0],.77)]
    helix=side[np.argmax(side[:,2])]
    crown=bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"];keys=crown.data.shape_keys.key_blocks
    cover=keys["Cover tucked above left ear"];start=321*175;end=np.array([v.co[:] for v in list(cover.data)[-11:]])
    goal=np.array([helix[0]-.025,helix[1]+.045,helix[2]+.045])
    delta=goal-end.mean(axis=0)
    for j in range(57,77):
        t=(j-56)/20;t=t*t*(3-2*t)
        for k in range(11):
            i=start+j*11+k;cover.data[i].co+=Vector(delta*t)
    report=dict(parent=SHA,lid_reference=REFERENCE,registered_canthi=["Right","Left"],helix_outer_surface=helix.tolist(),tuck_endpoint=goal.tolist(),tuck_displacement=delta.tolist())
    bpy.context.view_layer.update();h.report(out,"patch-evidence.json",report);h.report(out,"snapshot.json",h.snapshot(bpy));h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
