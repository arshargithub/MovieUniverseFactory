"""Register a smooth exterior curve and colour each physical fold from its best-facing study."""
from pathlib import Path
import json,importlib.util,struct,zlib
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    module=importlib.util.spec_from_file_location('radial_helpers',Path(__file__).with_name('sikh_rider_radial567.py'))
    helper=importlib.util.module_from_spec(module);module.loader.exec_module(helper);ease,sample=helper.ease,helper.sample
    h.checked(parent,'60816d006ca2bb7f4d77194fe6d911aaaaf0e7ee18d33d977444c555a0fc2930')
    base=root/'results/sikh567-wrap-and-twirl';f=base/'affine-dye-constraints.npz';p=base/'turn-pigments.npz';h.checked(f,'bca8e45ab08839af8105b52edd3d7b8ee8b1d899480e69481c3370f5d6e5dd40');h.checked(p,'a681d6bd96c03c9e242147e8a322f56de6d622caf0dc01199b87b470dd2d68bd')
    guide=np.load(f,allow_pickle=False);source=dict(np.load(p,allow_pickle=False));s=174.82
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=crown.data;keys=mesh.shape_keys.key_blocks;N=175*321
    old=np.array([v.co[:] for v in keys[0].data[:N]]).reshape(175,321,3)[:,:320];grid=old.copy();x,y,z=old.transpose(2,0,1)
    fx=384+s*(x+.000445);fy=384-s*(.999861*(z-.06)+.01666*(y+.1712));yy=np.arange(768)
    w=ease((fy-104)/130)
    for side in ['l','r']:
        bound=np.interp(fy,yy,guide['lo' if side=='l' else 'hi']);shift=np.interp(fy,yy,guide['d'+side]).clip(-.105*s,.105*s)
        grid[:,:,0]+=w*(1-ease(abs(fx-bound)/74))*shift/s
    # Smooth the lip-to-ear transition over several rows. Preserve the ordered
    # skin stand-off where a requested width goes through the outside of the ear.
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for i,j in np.argwhere((fy>299)&(abs(x)>.5)):
        pt=grid[i,j];d=Vector((pt[0],pt[1]+.08,0)).normalized();o=Vector((0,-.08,pt[2]));hit=skin.ray_cast(o+4*d,-d,6)[0]
        if hit is not None:pt+=np.array(d)*max(0,(np.array(hit)-pt)@np.array(d)+.020)
    shift=grid-old;full=np.concatenate([shift,shift[:,:1]],axis=1)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3);arr[N:]+=((1-ease(np.arange(1,78)/24))[:,None,None]*shift[0,82:93]).reshape(-1,3);key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    a=np.array([v.co[:] for v in strip.vertices])+shift.reshape(-1,3);strip.vertices.foreach_set('co',a.astype('f').ravel());strip.update()
    lining=bpy.data.objects['Pagg | turned temple selvage'].data;a=np.array([v.co[:] for v in lining.vertices]).reshape(9,320,3);a+=(1-np.arange(9)/8)[:,None,None]*shift[0];lining.vertices.foreach_set('co',a.astype('f').ravel());lining.update()
    g=np.concatenate([grid,grid[:,:1]],axis=1);atlas=source['base'].copy();H,W=atlas.shape[:2];M=4*W//5
    panels=[]
    for i,theta in enumerate([0,np.pi/2,np.pi,-np.pi/2]):
        hx=384+s*(np.cos(theta)*(g[:,:,0]+.000445)+np.sin(theta)*(g[:,:,1]+.1712))
        lo,hi=np.percentile(hx,[.10,99.90]);bounds=source['bounds'+str(i)];sy0,sy1=source['span'+str(i)]
        l=bounds[0,sy0:sy1].min();r=bounds[1,sy0:sy1].max()
        panels.append((i,theta,lo,hi,l,r,sy0,sy1,source['colour'+str(i)]))
    hero=guide['hero'];edge=guide['distance'][:,:,None]
    for start in range(0,H,40):
        v,u=np.mgrid[start:min(start+40,H),:M];x,y,z=sample(g,u/(M-1)*320,(1-v/(H-1))*174).transpose(2,0,1)
        hy=384-s*(.999861*(z-.06)+.01666*(y+.1712));angle=np.arctan2(x,-(y+.08));pig=np.zeros(hy.shape+(3,));total=np.zeros_like(hy)
        for i,theta,lo,hi,l,r,sy0,sy1,img in panels:
            hx=384+s*(np.cos(theta)*(x+.000445)+np.sin(theta)*(y+.1712));px=l+(hx-lo)/(hi-lo)*(r-l);py=sy0+(hy-55)/(483-55)*(sy1-sy0)
            rgb=sample(img,px,py)
            if i==0:rgb=sample(source['front'],hx,hy)
            w=np.maximum(0,np.cos(angle-theta))**6;total+=w;pig+=w[:,:,None]*rgb
        rgb=pig/np.maximum(.001,total[:,:,None])
        # The portrait governs its own side. Reflect its coherent diagonal onto
        # the opposite outer fold only where the actual side panels support it.
        hx=384+s*(.848048*(-abs(x)+.000445)-.529919*(y+.1712));py=hy+41*np.clip((300-hy)/246,0,1)
        val=sample(hero,hx,py);dist=sample(edge,hx,py)[:,:,0]
        portrait=ease((abs(angle)-.30)/.55)*(1-ease((abs(angle)-1.65)/.80))*(1-ease((dist-2)/11))*np.where(angle<0,1.,.67)
        rgb+=portrait[:,:,None]*(val-rgb)
        old_rgb=atlas[start:start+len(v),:M].astype(float);ochre=(1-ease((abs(angle)-.44)/.37))*(1-ease((old_rgb[:,:,2]-old_rgb[:,:,0]+3)/12))
        rgb=rgb*[.86,.81,.77]+.9;atlas[start:start+len(v),:M]=(rgb+(old_rgb-rgb)*ochre[:,:,None]).round().clip(0,255)
    def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    file=out/'angular-cotton.png';file.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(b'\0'+r.tobytes() for r in atlas),4))+chunk(b'IEND',b''))
    tex=next(k for k in mesh.materials[0].node_tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='polar-cotton.png');tex.image=bpy.data.images.load(str(file));tex.image.pack()
    # Export the actual evaluated net for geometric and UV projection tests.
    np.savez_compressed(out/'worn-surface.npz',grid=grid.astype('f'))
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,affine_positive_registration=True)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
