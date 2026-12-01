"""Shape the descending temple corners and the released end on the same continuous cotton."""
import json
from pathlib import Path
import numpy as np

def ease(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

def build(out,root,parent,control,h):
    import bpy
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    h.checked(parent,'b37aee75c71ba00c16af4526c4e082981a59ad70f9e372b8717dc67f9e50dcce')
    dye=root/'results/sikh567-wrap-and-twirl/hanging-cotton.png'
    h.checked(dye,'646e723c32ede3c93431a6a0c75a706a6706cb9abcc7fc5c3b39537800bf82c2')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data;blocks=mesh.shape_keys.key_blocks;s=174.82;n=175*321
    pts=np.array([v.co[:] for v in blocks[0].data]);grid=pts[:n].reshape(175,321,3);x,y,z=grid.transpose(2,0,1)
    px=384+s*x;py=384-s*(.999861*(z-.06)+.01666*(y+.1712))
    angle=np.arctan2(x,-(y+.08));aa=abs(angle);lateral=ease((aa-.53)/.52)
    low=ease((py-301)/117)*lateral
    move=np.zeros_like(grid)
    move[:,:,2]-=(.16+.025*np.cos(angle))*low
    # The old lower rim reversed towards the centre too soon on the front left.
    # Carry its tip down and outward, while turning the fuller right side inward.
    move[:,:,0]+=(np.where(x<0,-.087,-.054))*low*ease((1.1-np.abs(y+.18))/.4)
    # Taper the leading profile into a single return instead of the square
    # posterior shelf. Moving in depth resolves the portrait without shrinking the front.
    rear=ease((y-.0)/.39);mid=np.exp(-((py-390)/49)**2)
    move[:,:,1]-=.22*rear*mid*ease((aa-1.20)/.55)
    move[:,:,0]-=.045*np.sign(x)*rear*mid
    new=grid+move
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for i,j in np.argwhere((low>.001)|(mid*rear>.08)):
        p=new[i,j];d=p[:2].copy();norm=np.linalg.norm(d)
        if norm<.1:continue
        d/=norm;ray=Vector((float(d[0]),float(d[1]),0))
        hit=skin.ray_cast(Vector((0,0,float(p[2])))+ray*3,-ray,5)[0]
        if hit is not None:
            clearance=np.array(hit[:2])@d+.023-np.dot(p[:2],d)
            if clearance>0:p[:2]+=d*clearance
    move=new-grid
    seam=new[0,82:93];anchor=seam.mean(axis=0)
    rows=pts[n:].reshape(77,11,3);widths=np.linalg.norm(np.diff(rows,axis=1),axis=2).sum(axis=1)
    t=np.arange(1,78)/77
    # Registered hero camera. The root is fixed to the moved course, with the
    # fall turning inward as the gathered hem reaches the line of the shoulder.
    ux=np.array([.848048,-.529919,0]);up=np.array([.008831,.014132,.999861]);forward=np.cross(ux,up)
    at=[0,.08,.20,.40,.60,.78,.91,1.]
    dx=np.interp(t,at,[0,-6,-23,-47,-60,-79,-97,-108]);dy=np.interp(t,at,[0,18,45,93,145,189,222,245])
    centers=anchor+dx[:,None]*ux/s-dy[:,None]*up/s+.10*np.sin(t*np.pi)[:,None]*forward
    endshape=np.empty_like(rows)
    for j,v in enumerate(t):
        u=np.linspace(-.5,.5,11);w=ease(v/.18)
        desired=np.interp(v,at,[.23,.27,.36,.45,.39,.37,.40,.32])
        # Transverse curl and longitudinal creases vary smoothly with height.
        cross=u*desired
        depth=.047*np.sin(2*np.pi*(1.45*u+.14*np.sin(4*v)))+.063*np.cos(1.7*np.pi*u-.9*v)
        height=.024*np.sin(np.pi*(u+.5)+3*v)+.075*ease((v-.78)/.22)*np.cos(np.pi*(u+.5))
        target=centers[j]+cross[:,None]*ux+depth[:,None]*forward+height[:,None]*up
        if np.dot(seam[-1]-seam[0],ux)<0:target=target[::-1]
        endshape[j]=target*w+(seam+centers[j]-anchor)*(1-w)
    for key in blocks:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:n]+=move.reshape(n,3)
        if key==blocks[0] or np.max(abs(arr[n:]-pts[n:]))<1e-4:arr[n:]=endshape.reshape(-1,3)
        else:
            # The end stays tucked in the covered state. Its joined root follows
            # the corrected temple with a smooth falloff over the first handspan.
            fall=1-ease(t/.20);arr[n:]+=(fall[:,None,None]*move[0,82:93]).reshape(-1,3)
        key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in blocks[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    arr=np.array([v.co[:] for v in strip.vertices])+move[:,:320].reshape(-1,3);strip.vertices.foreach_set('co',arr.astype('f').ravel());strip.update()
    tex=next(k for k in mesh.materials[0].node_tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='rear-and-front-indigo.png')
    tex.image=bpy.data.images.load(str(dye));tex.image.pack()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,original_panel_width_range=[float(widths.min()),float(widths.max())],corrected_projected_fall_px=245,upper_form_displacement=float(abs(move[py<220]).max()))
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
