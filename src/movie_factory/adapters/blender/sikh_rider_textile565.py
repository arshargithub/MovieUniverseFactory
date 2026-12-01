"""Fair the frontal turns and map the same indigo cotton over the folded root."""
from pathlib import Path
import struct,zlib
import numpy as np

def ease(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

def sample(img,u,v):
    x=np.clip(u,0,img.shape[1]-1);y=np.clip(v,0,img.shape[0]-1)
    i=x.astype(int);j=y.astype(int)
    p=np.minimum(i+1,img.shape[1]-1);q=np.minimum(j+1,img.shape[0]-1)
    h=(x-i)[...,None];w=(y-j)[...,None]
    return ((1-h)*img[j,i]+h*img[j,p])*(1-w)+((1-h)*img[q,i]+h*img[q,p])*w

def chunk(tag,data):
    return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data))

def atlas(out,mesh,guide,old,side_limited=False):
    n,m=1200,2400
    # Rasterize in UV space from the actual native coordinates. Extend only verified
    # indigo pixels to the grazing edge; preserve the seated ochre brow region.
    rgb=np.empty((n,m+600,3),dtype=np.uint8)
    col=np.arange(m)[None,:]/(m-1);angle=np.pi*(2*col-1)
    strength=ease((np.cos(angle+.559)+.22)/.55)
    if side_limited:
        strength=ease((angle+2.38)/.52)*(1-ease((angle-.11)/.63))
    for first in range(0,n,40):
        row=np.arange(first,min(n,first+40))[:,None]/(n-1)
        staged=sample(mesh,320*col,174*(1-row))
        x,y,z=staged.transpose(2,0,1)
        px=384+174.82*(.848048*(x+.000445)-.529919*(y+.1712))
        py=384-174.82*(.008831*(x+.000445)+.014132*(y+.1712)+.999861*(z-.06))
        original=sample(old,(old.shape[1]-1)*col,(old.shape[0]-1)*row)
        art=sample(guide['donor'],px,py)*np.array([.91,.89,.92])+1.5
        blue=ease((original[:,:,2]-original[:,:,0]+2)/15)
        blend=(.93*strength*blue)[:,:,None]
        rgb[first:first+len(row),:m]=np.rint(art*blend+original*(1-blend)).clip(0,255)
    v,u=np.mgrid[:n,:600]
    rgb[:,m:]=np.clip(sample(guide['strip'],u/599*255,(1-v/(n-1))*511)*.97+1,0,255).round()
    f=out/'worn-indigo.png'
    data=b''.join(b'\0'+r.tobytes() for r in rgb)
    f.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',m+600,n,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(data,5))+chunk(b'IEND',b''))
    return f

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    if parent.parent.name=='sikh552-rider-face-turban-c237-textile565-dress':
        return limit_projection(out,root,parent,control,h)
    h.checked(parent,'66ff225e39cf79fe4c910fc35137b9bde4dde6b53431e1e27412ea02008104fc')
    work=root/'results/sikh565-crown'
    h.checked(work/'fabric-guide.npz','4aeba8605473de9f879ff1e50885c5df647c3050c3cf16aef9c4ed4915da76d4')
    h.checked(work/'matte-pixels.npy','5880912404227435f30d98e8352594cd6f184599bccb0e23df18724714859241')
    guide=np.load(work/'fabric-guide.npz',allow_pickle=False);old=np.load(work/'matte-pixels.npy',allow_pickle=False)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data
    head=bpy.data.objects['Sikh rider head'];skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    assert np.allclose(obj.matrix_world,head.matrix_world,atol=1e-5)
    blocks=list(mesh.shape_keys.key_blocks);poses=[]
    for key in blocks:
        coords=np.empty((len(key.data),3),dtype='f');key.data.foreach_get('co',coords.ravel());poses.append(coords)
    size=175*321;x,y,z=poses[0][:size].T.astype(float);s=174.82;px=384+s*(x+.000445);py=384-s*(.01666*(y+.1712)+.999861*(z-.06))
    lo=np.interp(py,np.arange(768),guide['front_l']);hi=np.interp(py,np.arange(768),guide['front_r'])
    levels=[155,180,205,230,250,270,290,310,335,360,385,410]
    widths=[111,141,160,174,182,186,189,188,182,171,154,140]
    ww=np.interp(py,levels,widths);diff=(ww-(hi-lo)*.5)
    which=np.sign(px-(lo+hi)/2)
    w=(1-ease(np.minimum(abs(px-lo),abs(px-hi))/58))*ease((py-165)/55)*(1-ease((py-356)/53))
    delta=np.zeros((size,3),dtype='f');delta[:,0]=which*np.clip(diff,-12,7)*w/s
    delta[:321]=0
    # Preserve the inward temple/skin boundary when narrowing the lateral shoulders.
    for i in np.flatnonzero(abs(delta[:,0])>.0005):
        xx,yy,zz=poses[0][i]+delta[i];r=Vector((float(xx),float(yy),0));r.normalize()
        hit=skin.ray_cast(Vector((0,0,float(zz)))+3*r,-r,4)[0]
        if hit is not None:
            shift=hit.dot(r)+.019-xx*r.x-yy*r.y
            if shift>0:delta[i]+=np.asarray(r)*shift
    grid=poses[0][:size].copy()+delta
    texfile=atlas(out,grid.reshape(175,321,3),guide,old)
    tree=mesh.materials[0].node_tree
    tex=next(node for node in tree.nodes if node.type=='TEX_IMAGE' and Path(node.image.filepath).name=='matte.png')
    tex.image=bpy.data.images.load(str(texfile));tex.image.pack()
    uv=mesh.uv_layers.active
    for poly in mesh.polygons:
        if poly.index<174*320:
            for idx in poly.loop_indices:uv.data[idx].uv.x*=.8
        else:
            j,k=divmod(poly.index-174*320,10);poly.material_index=0
            for idx,(c,r) in zip(poly.loop_indices,((k,j),(k,j+1),(k+1,j+1),(k+1,j))):
                uv.data[idx].uv=(.8004+.1992*c/10,.002+.996*r/77)
    rows=poses[0][size:].reshape(77,11,3).copy()
    seam=poses[0][82:93];centers=np.vstack([seam.mean(axis=0),rows.mean(axis=1)])
    lengths=np.linalg.norm(np.diff(centers,axis=0),axis=1)
    widths=np.linalg.norm(np.diff(rows,axis=1),axis=2)
    across=np.array([.85,-.53,-.06])
    if np.dot(seam[-1]-seam[0],across)<0:across=-across
    back=np.array([-.53,-.85,.02]);center=centers[0].copy()
    newrows=np.empty_like(rows)
    for j,line in enumerate(rows):
        t=(j+1)/77
        orig=centers[j+1]-centers[j];orig/=max(lengths[j],1e-8)
        # Follow the length of the real material over and behind the shoulder.
        goal=np.array([-.34-.04*np.sin(3*t),.36+.10*t,-.87])
        w=ease(t/.16);direction=(1-w)*orig+w*goal
        center=center+lengths[j]*direction/np.linalg.norm(direction)
        seg=[]
        for k in range(10):
            phi=.85*np.sin(2*np.pi*(k/10-.18*t))+.20+.16*np.sin(3*t)
            ori=(line[k+1]-line[k])/max(widths[j,k],1e-8)
            wanted=np.cos(phi)*across+np.sin(phi)*back
            direction=(1-w)*ori+w*wanted
            seg.append(widths[j,k]*direction/np.linalg.norm(direction))
        strip=np.vstack([np.zeros(3),np.cumsum(seg,axis=0)])
        newrows[j]=strip-strip.mean(axis=0)+center
    error=np.max(np.abs(np.linalg.norm(np.diff(newrows,axis=1),axis=2)-widths))
    center_error=np.max(abs(np.linalg.norm(np.diff(np.vstack([centers[0],newrows.mean(axis=1)]),axis=0),axis=1)-lengths))
    assert error<2e-6 and center_error<3e-6
    for i,(key,p) in enumerate(zip(blocks,poses)):
        p[:size]+=delta
        if i==0:p[size:]=newrows.reshape(-1,3)
        key.data.foreach_set('co',p.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel());mesh.update()
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',dict(forehead_seam_displacement=0.,root_seam=0.,free_end_displacement=float(abs(newrows[-1]-rows[-1]).max()),material_width_error=float(error),centerline_length_error=float(center_error),covered_panel_geometry_change=0.,packed_shared_atlas=tex.image.name))
    h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']

def limit_projection(out,root,parent,control,h):
    import bpy,json
    h.checked(parent,'ac6ba94097ce86d20d90eeb23b7be4070dcb6447ed566660c0ddaa7575dd84b4')
    work=root/'results/sikh565-crown'
    h.checked(work/'indigo-guide.npz','be93265be04af951e1bca6d783e5c702c496e5ac823259068a767ab703994fdb')
    h.checked(work/'reverse-cotton.npy','2be71146f7d9597881b7f68e56eabaa6d30518d776206ada50537f3c616847ee')
    guide=np.load(work/'indigo-guide.npz',allow_pickle=False);old=np.load(work/'reverse-cotton.npy',allow_pickle=False)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    points=obj.data.shape_keys.key_blocks[0].data
    verts=np.empty((len(points),3),dtype='f');points.foreach_get('co',verts.ravel())
    path=atlas(out,verts[:56175].reshape(175,321,3),guide,old,side_limited=True)
    tex=next(n for n in obj.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and Path(n.image.filepath).name=='worn-indigo.png')
    tex.image=bpy.data.images.load(str(path),check_existing=False);tex.image.pack()
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(surface_only=True,parent=parent.parent.name)
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
