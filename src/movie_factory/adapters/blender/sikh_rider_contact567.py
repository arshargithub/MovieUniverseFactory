"""Check the visible ear pixel by ray and soften the return into the nape."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'663e2bbb7f0612910200bc0d56446d65efe08bba1f1ad0f72507b40f335c43ac')
    record=root/'.runtime/factory-native/sikh552-rider-face-turban-c258-corners567-front/frames.json'
    h.checked(record,'8ec194b271b0948ad27b96e6716f840213344961261db88c0165bf9adb323429')
    cam=np.array(json.loads(record.read_text())['frames'][0]['camera_matrix']);s=768/(3.82*1.15)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    graph=bpy.context.evaluated_depsgraph_get();head=bpy.data.objects['Sikh rider head']
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=crown.data;N=175*321
    camera=cam[:3,3];source=camera+(526-384)*cam[:3,0]/s+(384-380.4)*cam[:3,1]/s
    d=-cam[:3,2];hits={}
    for o in bpy.context.scene.objects:
        if o.hide_render or o.type!='MESH' or not (o==head or o.name.startswith(('Pagg |','Crown lining','Forehead undercloth'))):continue
        m=np.asarray(o.matrix_world);inv=np.linalg.inv(m);bvh=BVHTree.FromObject(o,graph)
        point,normal,_,_=bvh.ray_cast(Vector(inv[:3,:3]@source+inv[:3,3]),Vector(inv[:3,:3]@d).normalized(),30)
        if point is not None:
            pt=m[:3,:3]@np.array(point)+m[:3,3];hits[o.name]=dict(distance=float((pt-source)@d),pos=pt.tolist(),normal=(m[:3,:3]@np.array(normal)).tolist())
    ear=np.array(hits[head.name]['pos']);inv=np.linalg.inv(np.asarray(crown.matrix_world));ear=inv[:3,:3]@ear+inv[:3,3]
    blocks=mesh.shape_keys.key_blocks;grid=np.array([v.co[:] for v in blocks[0].data[:N]]).reshape(175,321,3)
    def smooth(v):
        t=np.clip(v,0,1);return t*t*(3-2*t)
    def displacement(arr):
        x,y,z=arr.transpose(2,0,1);py=384-s*(.999861*(z-.06)+.01666*(y+.1712));angle=abs(np.arctan2(x,-(y+.08)))
        local=np.exp(-np.sum(((arr-ear)/[.11,.21,.10])**2,axis=2))
        correction=local[:,:,None]*np.array([.047,-.055,.004])
        # Towards the bottom the rear boundary should turn continuously into
        # the nape on both sides, including the gathered root.
        rear=smooth((angle-1.40)/.53)*smooth((y+.09)/.36)
        correction[:,:,1]-=.27*rear*smooth((py-419)/66)
        correction[:,:,1]+=.073*rear*np.exp(-((py-348)/22)**2)
        return correction
    move=displacement(grid)
    for key in blocks:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=move.reshape(N,3)
        t=np.arange(1,78)/77;arr[N:]+=((1-smooth(t/.21))[:,None,None]*move[0,82:93]).reshape(-1,3)
        key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in blocks[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    a=np.array([v.co[:] for v in strip.vertices])+move[:,:320].reshape(-1,3);strip.vertices.foreach_set('co',a.astype('f').ravel());strip.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,ear_pixel_surfaces=hits,ear_point_local=ear.tolist())
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
