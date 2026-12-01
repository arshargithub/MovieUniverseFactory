"""Restore the winding's dyed surface from all four actual character studies."""
import json
from pathlib import Path

def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'014bf336390e1dd88a8066a43798691257bd3b7656ebcf58c77eeba45932f4d3')
    dye=root/'results/sikh567-wrap-and-twirl/four-panel-cotton.png'
    h.checked(dye,'202079f54bec85a88153ee47783598cc2981ce6df15558a8b43363233e0533f6')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data
    tree=mesh.materials[0].node_tree
    tex=next(k for k in tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='temple-indigo.png')
    tex.image=bpy.data.images.load(str(dye));tex.image.pack()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,four_actual_panels=True,geometry_held=True)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
