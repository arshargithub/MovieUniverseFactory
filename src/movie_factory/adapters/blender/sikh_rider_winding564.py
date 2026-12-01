"""Replace front windings and their obsolete embossed colour seam on the fitted crown."""
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    sha='22de71f6b11087e3d4716aaee0175f88e1c3552f57e3cd0eeab6ac253a904c8c'
    side_registration=parent.parent.name=='sikh552-rider-face-turban-c228-cotton564-dress'
    texture_only=side_registration or parent.parent.name=='sikh552-rider-face-turban-c227-winding564-dress'
    if texture_only:
        sha='e4e252024344bd0ce0e8088c7b1125c64098ca9fafaa36d71419ecdf850ab164'
    if side_registration:sha='6dd6e43ede8f343f2683bc46a691774709ee677b06f28481e707476ab94e3051'
    h.checked(parent,sha)
    study=root/'results/sikh564-crown'
    atlas=study/'registered-winding.png';relief=study/'old-relief-removal.npy'
    if side_registration:
        atlas=study/'front-and-side.png'
        h.checked(atlas,'ffae806cdaa3a300732ce050503a2a3cb75629fe0ddee67dfa00edb865208056')
    elif texture_only:
        atlas=study/'winding-checked.png'
        h.checked(atlas,'050fd849dfd7327e790d8c931e643805f1d2b652506cdb6e851d2b3a97f1959c')
    else:
        h.checked(atlas,'c908b55d71545287d94da71f63353280b013dbb646b50e37f0f9f304427633be')
    h.checked(relief,'7544c599a78998d2c63c820633869f870764fccc802e6772f52389d45c1c2093')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    delta=np.load(relief,allow_pickle=False).reshape(-1,3)
    assert np.isfinite(delta).all() and np.max(abs(delta))<.016 and not np.any(delta[:321])
    def update(points):
        co=np.array([p.co[:] for p in points],dtype='f')
        co[:len(delta)]+=delta
        points.foreach_set('co',co.ravel())
    if not texture_only:
        for key in crown.data.shape_keys.key_blocks:update(key.data)
        update(crown.data.vertices);crown.data.update()
    tree=crown.data.materials[0].node_tree
    previous='registered-winding.png' if texture_only else 'frontal-cotton.png'
    if side_registration:previous='winding-checked.png'
    tex=next(n for n in tree.nodes if n.type=='TEX_IMAGE' and Path(n.image.filepath).name==previous)
    tex.image=bpy.data.images.load(str(atlas));tex.image.pack()
    sh=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
    sh.inputs['Specular IOR Level'].default_value=.055
    sh.inputs['Sheen Weight'].default_value=.015
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',dict(parent=sha,max_relief_displacement=0. if texture_only else float(np.linalg.norm(delta,axis=1).max()),
        forehead_seam_displacement=float(abs(delta[:321]).max()),free_end_displacement=0,registered_front_camera=True))
    h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
