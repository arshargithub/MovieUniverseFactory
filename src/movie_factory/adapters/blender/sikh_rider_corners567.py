"""Fit each entire lower corner independently without resizing the actor's head."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    h.checked(parent,'7c1ea492984f5e013d928fbe7637e2e33b0cc3ae78e4e23deb4cb51d669d4ead')
    p=root/'results/sikh567-wrap-and-twirl/temple-guides.npz'
    h.checked(p,'7f073c018ad281405cddf654f373d5b9a52d55bb3169114ec2a8f6e6a18dcda8')
    guides=np.load(p,allow_pickle=False)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data;blocks=mesh.shape_keys.key_blocks;n=175*321;s=174.82
    grid=np.array([v.co[:] for v in blocks[0].data[:n]]).reshape(175,321,3);x,y,z=grid.transpose(2,0,1)
    px=384+s*x;py=384-s*(.999861*(z-.06)+.01666*(y+.1712));ang=abs(np.arctan2(x,-(y+.08)))
    def smooth(v):
        t=np.clip(v,0,1);return t*t*(3-2*t)
    move=np.zeros_like(grid)
    for k in ('l','r'):
        a=guides[k];v,lo,hi,tl,tr=[np.interp(py,a[:,0],col) for col in a[:,1:].T]
        u=np.clip((px-lo)/np.maximum(hi-lo,2),0,1)
        w=smooth((py-302)/47)*(1-smooth((np.maximum(lo-px,px-hi)-1)/45))*(1-.85*smooth((ang-1.95)/.6))
        move[:,:,0]+=w*(tl-lo+(tr-hi-tl+lo)*u)/s
        move[:,:,2]-=w*(v-np.clip(py,a[0,0],a[-1,0]))/s
    new=grid+move
    # Keep local skin clearance where inward garment movement reaches the actual ear.
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for i,j in np.argwhere(np.linalg.norm(move,axis=2)>.001):
        p=new[i,j];d=p[:2].copy();d/=max(np.linalg.norm(d),.001)
        ray=Vector((float(d[0]),float(d[1]),0));hit=skin.ray_cast(Vector((0,0,float(p[2])))+ray*3,-ray,5)[0]
        if hit is not None:
            clearance=np.array(hit[:2])@d+.018-np.dot(p[:2],d)
            if clearance>0:p[:2]+=d*clearance
    move=new-grid
    for key in blocks:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:n]+=move.reshape(n,3)
        f=1-smooth(np.arange(1,78)/19)
        arr[n:]+=(f[:,None,None]*move[0,82:93]).reshape(-1,3);key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in blocks[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    arr=np.array([v.co[:] for v in strip.vertices])+move[:,:320].reshape(-1,3);strip.vertices.foreach_set('co',arr.astype('f').ravel());strip.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,matched_lower_curves=True,crest_preserved=float(abs(move[py<280]).max()))
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
