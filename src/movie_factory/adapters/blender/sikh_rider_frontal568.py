"""Correct the local relief and dye in the frontal crossed indigo wrap."""
import json
import numpy as np


def build(out, root, parent, control, h):
    import bpy

    h.checked(parent,'e75b3dd66d2d5d6b2a2aded0779853470780e23a8ef664acc479c7b95095b302')
    project=root/'results/sikh568-rider'
    fit=project/'frontal-wrap.npz'
    pigment=project/'frontal-indigo.png'
    registered='registeredturns568' in out.name
    five_view='wovenarc568' in out.name
    slope='napeslope568' in out.name
    sewn='sewnturn568' in out.name
    if sewn:
        fit=project/'sewn-turns.npz'
        pigment=project/'sewn-indigo.png'
        h.checked(fit,'e9549dfeb6bddb1ae9962b025d2e1b761d63fbf7d00a81bf3cc9dfe48e727e12')
        h.checked(pigment,'eebc7c142696ad4ff66ec09e087ae8a706f85a85c596ed2c4305c1b246da4f21')
    elif slope:
        fit=project/'slope-turns.npz'
        pigment=project/'slope-indigo.png'
        h.checked(fit,'7fa9e0c411146f7fbaacbe78986e120b29a7aeaaf540c35caf15751dd80ebe9f')
        h.checked(pigment,'4f4bf7de51f6eb663bf5c57ed863b902edbc6335947329dc451e75b2fedeffc0')
    elif five_view:
        fit=project/'five-view-turns.npz'
        pigment=project/'five-view-indigo.png'
        h.checked(fit,'9a31598530dc675b6cabeb72ae444fd6f16fcf2fb963cd4b849cf3dff8075fab')
        h.checked(pigment,'6e0a3c893c6cf5585a9391b76d9e86745a16741870a48adafb02ef3c32310be1')
    elif registered:
        fit=project/'registered-turns.npz'
        pigment=project/'registered-indigo.png'
        h.checked(fit,'4518c7026af97937cfdef10ed59dd587aeb93a7b0d1fb4c16c5327bcdc0d5ae3')
        h.checked(pigment,'c93c1ca07dd7c90799dd069bd38505a8e30b465bf27df5dae7e5f2289dfa5ac1')
    else:
        h.checked(fit,'c6467f00face9270e58169626f3117688a35d0a832bc8bd2e0230db220ee8fd3')
        h.checked(pigment,'a512bc08d5eea30a2606420f47173156ccb347d1217c508ac5dd7ee92f8ef856')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:
        raise ValueError('UNTRUSTED_DRIVER')
    cloth=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data
    rings,columns=175,320
    delta=np.load(fit,allow_pickle=False)['delta']
    assert delta.shape==(rings,columns,3) and np.isfinite(delta).all() and abs(delta).max()<(.4 if sewn else .24 if slope else .13 if five_view else .12 if registered else .028)
    wrapped=np.concatenate((delta,delta[:,:1]),axis=1).reshape(-1,3)
    keys=cloth.shape_keys.key_blocks
    for key in keys:
        points=np.array([v.co[:] for v in key.data],'f')
        points[:len(wrapped)]+=wrapped
        if slope or sewn:
            trailing=points[len(wrapped):].reshape(77,11,3)
            t=np.clip(np.arange(1,78)/23,0,1)
            trailing+=(1-t*t*(3-2*t))[:,None,None]*delta[0,82:93]

        key.data.foreach_set('co',points.ravel())
    cloth.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel())
    cloth.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    vertices=np.array([v.co[:] for v in strip.vertices],'f').reshape(delta.shape)
    strip.vertices.foreach_set('co',(vertices+delta).ravel())
    strip.update()
    assert np.max(abs(delta[-1]))==0
    material=cloth.materials[0]
    nodes=[node for node in material.node_tree.nodes if node.type=='TEX_IMAGE' and node.image and 'seated-indigo' in (node.image.name+node.image.filepath)]
    if len(nodes)!=1:
        raise ValueError('EXPECTED_ONE_SEATED_WEAVE_MAP')
    dye=bpy.data.images.load(str(pigment),check_existing=False)
    dye.colorspace_settings.name='sRGB'
    dye.pack()
    nodes[0].image=dye
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof['frontal_cloth_relief']={'max_displacement':float(np.linalg.norm(delta,axis=2).max()),'changed_ring_points':int((np.linalg.norm(delta,axis=2)>1.e-5).sum()),'parent':parent.parent.name}
    h.report(out,'patch-evidence.json',proof)
    h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root))
    h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
