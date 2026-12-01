"""Update the packed indigo pigment while preserving the fitted mesh and its return."""
import json


def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'f4f612fca40b74e0589d673574ff9de712aac4fb6d608272f3ab7347baa8c7d9')
    pigment=root/'results/sikh568-rider/registered-meridians.png'
    h.checked(pigment,'2fa30cd5fb40898e246d033139bf691a83527a90cbe3a027415f5520283ab0ab')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:
        raise ValueError('UNTRUSTED_DRIVER')
    cloth=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data
    nodes=[n for n in cloth.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and n.image and 'sewn-indigo' in n.image.name]
    if len(nodes)!=1:
        raise ValueError('EXPECTED_SEWN_INDIGO')
    dye=bpy.data.images.load(str(pigment),check_existing=False)
    dye.colorspace_settings.name='sRGB'
    dye.pack()
    nodes[0].image=dye
    evidence=json.loads((parent.parent/'patch-evidence.json').read_text())
    evidence['cloth_dye']=dict(uv_source=pigment.name, chart_axis='intrinsic circumferential coordinate',static_map=True)
    h.report(out,'patch-evidence.json',evidence)
    h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root))
    h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
