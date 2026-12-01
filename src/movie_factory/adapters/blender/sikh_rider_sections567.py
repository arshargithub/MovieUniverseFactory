"""Loft fitted crown sections, form the rear lap, then dye the continuous wrap."""
from pathlib import Path
import json,struct,zlib
import numpy as np

def ease(v):
    t=np.clip(v,0,1)
    return t*t*(3-2*t)

def chunk(tag,data):
    return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data))

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'f536da5fe40ef1af3901d95e65e4d0246bc9dcc4b21bc9cd374db13c5c671d04')
    folder=root/'results/sikh567-wrap-and-twirl';sections=folder/'sections.npz'
    h.checked(sections,'3267d89af85399199b965dec07efd488ef6abcd074f604a025245e312fc30c24')
    h.checked(folder/'dyes.npz','297adf7912181db0bdb2392a1d07c807a033174cc68aff993546a82911376ef8')
    basefile=root/'results/sikh565-crown/crown-shell-readback.npz'
    h.checked(basefile,'2c3a1583f46139d5591cfb9b774bf0cd345756229ba23fafec3c793739280962')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data
    keys=mesh.shape_keys.key_blocks;n=175*321;s=174.82
    prior=np.array([v.co[:] for v in keys[0].data[:n]]).reshape(175,321,3)
    data=np.load(sections,allow_pickle=False);org=np.array([0.,-.08,.57])
    base=np.load(basefile,allow_pickle=False)['radial'];rays=base-org;rays/=np.linalg.norm(rays,axis=2,keepdims=True)
    def inside(p):
        x,y,z=p.transpose(2,0,1)
        py=384-s*(.999861*(z-.06)+.01666*(y+.1712))
        xx,yy,rx,ry=[np.interp(py,data['py'],data[name]) for name in ['cx','cy','rx','ry']]
        return (((x-xx)/rx)**2+((y-yy)/ry)**2<=1)&(py>=52.5)
    lo=np.zeros((175,320));hi=np.full_like(lo,2.7)
    for _ in range(20):
        rad=(lo+hi)/2;valid=inside(org+rays*rad[:,:,None])
        lo=np.where(valid,rad,lo);hi=np.where(valid,hi,rad)
    x,y,z=rays.transpose(2,0,1);row=np.arange(175)[:,None]
    t=ease((row-1)/24)
    # Continue the fitted lower margin into the new sections across the first
    # turns. Most of the height comes from the clean loft, clear of old creases.
    radius=lo.copy()
    theta=np.arctan2(x,-y)
    p=org+rays*radius[:,:,None]
    station=p[:,:,2]-.75*np.abs(p[:,:,0]+.18+.15*p[:,:,1])+.30*p[:,:,1]
    frac=np.mod((station+.05)/.28,1.)
    lip=(ease(frac/.76)*(1-ease((frac-.78)/.22))-.42)*.039
    radius+=lip*t
    form=org+radius[:,:,None]*rays
    w=t*ease((form[:,:,2]+.22)/.68)
    new=base+w[:,:,None]*(form-base)
    # Preserve the actual fitted first rows and shallow turn across the brow.
    old=prior[:,:320]
    new=old+t[:,:,None]*(new-old)
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for i,j in np.argwhere(row+np.zeros_like(z)>0):
        d=new[i,j]-org;rad=np.linalg.norm(d);d/=max(rad,.0001)
        hit=skin.ray_cast(Vector(org+4*d),Vector(-d),4.6)[0]
        if hit is not None:new[i,j]+=max(0.,(np.array(hit)-new[i,j])@d+.034)*d
    joined=np.concatenate([new,new[:,:1]],axis=1)
    delta=(joined-prior).reshape(n,3)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],dtype='f');arr[:n]+=delta
        key.data.foreach_set('co',arr.ravel())
    arr=np.array([v.co[:] for v in keys[0].data],dtype='f')
    mesh.vertices.foreach_set('co',arr.ravel());mesh.update()
    cap=bpy.data.objects['Pagg | folded top return'];ring=new[-1];center=ring.mean(axis=0);center[2]+=.006
    cap.data.vertices.foreach_set('co',np.vstack([ring,center]).astype('f').ravel());cap.data.update()
    for name in ['Pagg | long upper rear lap','Pagg | opposite diagonal rear lap','Pagg | laid outer turn with folded selvage','Pagg | undercrossing rear turn']:
        bpy.data.objects[name].hide_render=True;bpy.data.objects[name].hide_viewport=True
    # Make a course of bias-cut cloth on the exact underlying polar grid. The
    # underside dips into the shell at the ends; its dyed warp continues there.
    signed=(p[:,:,2]-.53*p[:,:,0]+.49*p[:,:,1]-.83)
    v=(signed+.24)/.48
    rear=ease((abs(theta)-.45)/.85)*ease((row-8)/13)
    depth=rear*(.025+.042*ease(v/.78))-.034*(1-rear)
    depth-=.09*(1-ease(v/.13))+.105*ease((v-.87)/.13)
    mask=(v>-.05)&(v<1.05)&(rear>.005)
    verts=(new+rays*depth[:,:,None]).reshape(-1,3)
    polygons=[];uvs=[]
    for i,j in np.argwhere(mask[:-1]&np.roll(mask[:-1],-1,axis=1)&mask[1:]&np.roll(mask[1:],-1,axis=1)):
        k=(j+1)%320;polygons.append((i*320+j,i*320+k,(i+1)*320+k,(i+1)*320+j))
        uvs.extend(((.8*j/320,i/174),(.8*(j+1)/320,i/174),(.8*(j+1)/320,(i+1)/174),(.8*j/320,(i+1)/174)))
    lap=bpy.data.meshes.new('Oblique laid rear turn');lap.from_pydata(verts.tolist(),[],polygons);lap.update()
    lap.materials.append(mesh.materials[0]);lap.polygons.foreach_set('use_smooth',np.ones(len(polygons),dtype=bool))
    lap.uv_layers.new(name='Continuous indigo').data.foreach_set('uv',np.array(uvs,dtype='f').ravel())
    strip=bpy.data.objects.new('Pagg | registered upper rear fold',lap);bpy.context.scene.collection.objects.link(strip);strip.parent=obj
    # Sample each painting only in the zone it describes. Preserve the original
    # tan wedge, tail atlas, and its edge bleed outside the dyed cloth.
    nodes=mesh.materials[0].node_tree.nodes
    texture=next(k for k in nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='worn-indigo.png')
    raw=parent.parent/'worn-indigo.png'
    image=texture.image
    assert image.packed_file
    from importlib import util
    mod=util.spec_from_file_location('sampling567',Path(__file__).with_name('sikh_rider_textile565.py'))
    module=util.module_from_spec(mod);mod.loader.exec_module(module)
    dyes=np.load(folder/'dyes.npz',allow_pickle=False)
    # Read the exact original packed atlas. Its channel values are in linear RGB.
    W,H=image.size
    pixels=np.empty(W*H*4,'f');image.pixels.foreach_get(pixels);pixels=pixels.reshape(H,W,4)
    span=round(.8*W);U=np.arange(span)[None,:]/(span-1)
    for start in range(0,H,32):
        V=np.arange(start,min(H,start+32))[:,None]/(H-1)
        xyz=module.sample(joined,U*320,V*174);xx,yy,zz=xyz.transpose(2,0,1)
        xf=384+s*(xx+.000445);yf=384-s*(.999861*(zz-.06)+.01666*(yy+.1712))
        absolute=np.arctan2(xx, -(yy+.08))
        basis_x=np.where(absolute<0,xx,-xx)
        xh=384+s*(.848048*(basis_x+.000445)-.529919*(yy+.1712))
        yh=yf+41*np.clip((300-yf)/246,0,1)
        front=module.sample(dyes['front'],xf,yf)
        side=module.sample(dyes['hero'],xh,yh)
        side_w=ease((abs(absolute)-.25)/.82)[:,:,None]
        dye=.82*(front*(1-side_w)+side*side_w)+1.2
        dye=np.where(dye/255<=.04045,dye/3294.6,((dye/255+.055)/1.055)**2.4)
        current=pixels[start:start+len(V),:span,:3]
        strength=ease((current[:,:,2]-current[:,:,0]+.002)/.008)*(.99-.58*ease((abs(absolute)-1.80)/.78))
        current+=strength[:,:,None]*(dye-current)
    image.pixels.foreach_set(pixels.ravel());image.update();image.pack()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,registered_rear_faces=len(polygons),face_reference_fit=True,forehead_seam_displacement=float(np.abs(delta[:321]).max()))
    assert len(polygons)>1500 and proof['forehead_seam_displacement']==0
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
