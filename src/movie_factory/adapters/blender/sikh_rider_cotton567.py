"""Seat the lower side turns against the registered trace and pack their sRGB dye."""
import importlib.util
import json
import struct
import zlib
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    spec=importlib.util.spec_from_file_location('textile567',Path(__file__).with_name('sikh_rider_textile565.py'))
    tools=importlib.util.module_from_spec(spec);spec.loader.exec_module(tools)
    ease,sample=tools.ease,tools.sample
    h.checked(parent,'ca446fab29d9fb00ea23ebc84d7260d3d8bb05726b456eb3bb56eeaa488e7636')
    folder=root/'results/sikh567-wrap-and-twirl'
    def read(name,digest):
        p=folder/(name+'.npz');h.checked(p,digest);return np.load(p,allow_pickle=False)
    edge=read('edge-positions','d582b7fbe683fe0bbc51224e2127cfffc81e3737e8a3891475f07f8c5ce8889a')
    rgb=read('cotton-original','b0b221fb26f6c4527142c85b68f1f054d11e53379cd711bac7ed5f150442322e')['srgb'].copy()
    dye=read('dyes','297adf7912181db0bdb2392a1d07c807a033174cc68aff993546a82911376ef8')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data
    keys=mesh.shape_keys.key_blocks;n=175*321;s=174.82
    old=np.array([v.co[:] for v in keys[0].data[:n]]).reshape(175,321,3)[:,:320];grid=old.copy()
    for _ in range(130):
        side=np.roll(grid,1,axis=1)+np.roll(grid,-1,axis=1)
        grid[1:-1]=.36*grid[1:-1]+.16*(side[1:-1]+grid[2:]+grid[:-2])
    x,y,z=grid.transpose(2,0,1);px=384+s*(x+.000445);py=384-s*(.999861*(z-.06)+.01666*(y+.1712))
    for pri,tar in zip(edge['prior'],edge['goal']):
        where=np.interp(py,edge['rows'],pri);shift=np.interp(py,edge['rows'],tar-pri)
        x+=shift*(1-ease(abs(px-where)/68))*ease((py-60)/36)*(1-ease((py-404)/58))/s
    z-=.023*(1-ease((py-58)/65))
    t=ease(np.arange(175)[:,None]/12)[:,:,None];grid=old+t*(grid-old)
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    origin=np.array([0.,-.08,.57]);dirs=grid-origin;dirs/=np.linalg.norm(dirs,axis=2,keepdims=True)
    for i,j in np.argwhere((grid[:,:,2]<1.72)&(np.arange(175)[:,None]>0)):
        d=dirs[i,j];hit=skin.ray_cast(Vector(origin+4*d),Vector(-d),4.6)[0]
        if hit is not None:grid[i,j]+=max(0.,(np.array(hit)-grid[i,j])@d+.029)*d
    movement=grid-old;joined=np.concatenate([grid,grid[:,:1]],axis=1)
    delta=np.concatenate([movement,movement[:,:1]],axis=1).reshape(n,3)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:n]+=delta;key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    verts=np.array([v.co[:] for v in strip.vertices],'f');verts+=movement.reshape(-1,3)
    strip.vertices.foreach_set('co',verts.ravel());strip.update()
    cap=bpy.data.objects['Pagg | folded top return'].data;ring=grid[-1];ctr=ring.mean(axis=0);ctr[2]+=.006
    cap.vertices.foreach_set('co',np.vstack((ring,ctr)).astype('f').ravel());cap.update()
    H,W=rgb.shape[:2];span=round(.8*W);u=np.arange(span)[None,:]/(span-1)
    for i in range(0,H,40):
        v=np.arange(i,min(i+40,H))[:,None]/(H-1)
        x,y,z=sample(joined,320*u,174*(1-v)).transpose(2,0,1)
        angle=np.arctan2(x,-(y+.08));f=384+s*(x+.000445);p=384-s*(.999861*(z-.06)+.01666*(y+.1712))
        hx=384+s*(.848048*(np.where(angle<0,x,-x)+.000445)-.529919*(y+.1712))
        w=ease((abs(angle)-.58)/.64)[:,:,None]
        art=(1-w)*sample(dye['front'],f,p)+w*sample(dye['hero'],hx,p+41*np.clip((300-p)/246,0,1))
        base=rgb[i:i+len(v),:span].astype(float)
        strength=(ease((base[:,:,2]-base[:,:,0]+2)/14)*(1-.83*ease((abs(angle)-1.75)/.94)))[:,:,None]
        rgb[i:i+len(v),:span]=np.clip(base+(1.14*art+3-base)*strength,0,255).round()
    f=out/'worn-indigo.png';data=b''.join(b'\0'+r.tobytes() for r in rgb)
    f.write_bytes(b'\x89PNG\r\n\x1a\n'+tools.chunk(b'IHDR',struct.pack('>2I5B',W,H,8,2,0,0,0))+tools.chunk(b'IDAT',zlib.compress(data,5))+tools.chunk(b'IEND',b''))
    tex=next(k for k in mesh.materials[0].node_tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name==f.name)
    tex.image=bpy.data.images.load(str(f));tex.image.pack()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,seam_delta=float(abs(delta[:321]).max()),atlas='packed sRGB')
    assert proof['seam_delta']==0
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
