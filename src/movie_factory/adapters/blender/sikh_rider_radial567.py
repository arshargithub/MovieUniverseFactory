"""Rebuild the lower winding on an ordered polar net fitted outside the actual skull."""
from pathlib import Path
import json,struct,zlib
import numpy as np

def ease(v):
    t=np.clip(v,0,1);return t*t*(3-2*t)

def blur(v,sigma):
    n=round(3*sigma);w=np.exp(-.5*(np.arange(-n,n+1)/sigma)**2);w/=w.sum()
    return np.convolve(np.pad(v,n,mode='edge'),w,mode='valid')

def sample(a,x,y):
    x=np.clip(x,0,a.shape[1]-1.0001);y=np.clip(y,0,a.shape[0]-1.0001)
    i=x.astype(int);j=y.astype(int);u=(x-i)[:,:,None];v=(y-j)[:,:,None]
    return (1-v)*((1-u)*a[j,i]+u*a[j,i+1])+v*((1-u)*a[j+1,i]+u*a[j+1,i+1])

def packed_image(out,g,source):
    atlas=source['base'].copy();H,W=atlas.shape[:2];M=4*W//5;s=174.82
    cameras=[]
    for i,theta in enumerate([0,np.pi/2,np.pi,-np.pi/2]):
        x=384+s*(np.cos(theta)*(g[:,:,0]+.000445)+np.sin(theta)*(g[:,:,1]+.1712));y=384-s*(g[:,:,2]-.06)
        yl=np.arange(768);lo=np.full(768,np.nan);hi=lo.copy()
        for yy in range(max(0,int(y.min())),min(767,int(y.max())+1)):
            points=x[np.abs(y-yy)<3]
            if len(points)>8:lo[yy],hi[yy]=np.quantile(points,[.004,.996])
        ok=np.isfinite(lo);yy=np.flatnonzero(ok);nl,nr=[blur(np.interp(yl,yy,field[ok]),7) for field in [lo,hi]]
        cameras.append((i,theta,yy[[0,-1]],nl,nr,source['colour'+str(i)],source['span'+str(i)],source['bounds'+str(i)]))
    for start in range(0,H,36):
        v,u=np.mgrid[start:min(start+36,H),:M];x,y,z=sample(g,u/(M-1)*320,(1-v/(H-1))*174).transpose(2,0,1)
        hy=384-s*(z-.06);angle=np.arctan2(x,-(y+.08));pig=np.zeros(hy.shape+(3,));total=np.zeros_like(hy)
        for i,theta,(y0,y1),nl,nr,img,(sy0,sy1),(sl,sr) in cameras:
            hx=384+s*(np.cos(theta)*(x+.000445)+np.sin(theta)*(y+.1712));yi=hy.clip(0,767).astype(int)
            yy=sy0+np.clip((hy-y0)/(y1-y0),.01,.988)*(sy1-sy0)
            t=np.clip((hx-nl[yi])/np.maximum(14,nr[yi]-nl[yi]),.012,.988)
            l=np.interp(yy,np.arange(len(sl)),sl);r=np.interp(yy,np.arange(len(sr)),sr)
            rgb=sample(img,l+(r-l)*t,yy)
            if i==0:
                registered=sample(source['front'],hx,hy);w=1-ease((np.abs(angle)-.45)/.55)
                rgb=rgb+(registered-rgb)*w[:,:,None]
            w=np.maximum(0,np.cos(angle-theta))**7;total+=w;pig+=w[:,:,None]*rgb
        old=atlas[start:start+len(v),:M].astype(float)
        ochre=(1-ease((np.abs(angle)-.43)/.40))*(1-ease((old[:,:,2]-old[:,:,0]+2)/12))
        rgb=pig/np.maximum(.001,total[:,:,None])*[.86,.82,.79]+.8
        atlas[start:start+len(v),:M]=(rgb+(old-rgb)*ochre[:,:,None]).round().clip(0,255)
    def chunk(t,p):
        return struct.pack('>I',len(p))+t+p+struct.pack('>I',zlib.crc32(t+p))
    raw=b''.join(b'\0'+r.tobytes() for r in atlas)
    out.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,4))+chunk(b'IEND',b''))

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'c6afdb543b25054a0a803a303229ce36c27f0268d2a9d293136379786d2eb01d')
    pigments=root/'results/sikh567-wrap-and-twirl/turn-pigments.npz';h.checked(pigments,'a681d6bd96c03c9e242147e8a322f56de6d622caf0dc01199b87b470dd2d68bd')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data;keys=mesh.shape_keys.key_blocks;N=175*321
    old=np.array([v.co[:] for v in keys[0].data[:N]]).reshape(175,321,3)[:,:320];grid=old.copy()
    head=bpy.data.objects['Sikh rider head'];skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    # Use a monotone azimuth. A lower ring that folds backward in longitude
    # cannot carry a physically continuous cloth texture around the ear.
    col=np.arange(320);standard=(col/320*2-1)*np.pi
    hem_angle=np.unwrap(np.arctan2(old[0,:,0],-(old[0,:,1]+.08)))
    hem_angle-=2*np.pi*round((hem_angle.mean()-standard.mean())/(2*np.pi))
    stable=standard+.60*blur(hem_angle-standard,7)
    end_z=blur(np.r_[old[0,-30:,2],old[0,:,2],old[0,:30,2]],4)[30:-30]
    count=84;outer=old[count].copy();topangle=np.unwrap(np.arctan2(outer[:,0],-(outer[:,1]+.08)))
    topangle-=2*np.pi*round((topangle.mean()-standard.mean())/(2*np.pi))
    rtop=np.hypot(outer[:,0],outer[:,1]+.08);s=174.82
    # Radius in the lowest row follows the *outside* of the head, including ear.
    # Filter skin clearance out over neighbouring azimuths so the folds span
    # the helix instead of embossing its shape or sinking behind it.
    radius=np.zeros((count+1,320));shape=(count+1,320)
    t=np.arange(count+1)[:,None]/count;ang=stable+ease(t)*(topangle-stable)
    z=end_z+t*(outer[:,2]-end_z);direction=np.stack([np.sin(ang),-np.cos(ang)],axis=2)
    for i,j in np.ndindex(shape):
        d=Vector((*direction[i,j],0));at=Vector((0,-.08,z[i,j]))
        hit=skin.ray_cast(at+4*d,-d,6)[0]
        if hit is not None:radius[i,j]=(hit-at).dot(d)
    broad=radius.copy()
    for _ in range(8):
        pad=np.pad(broad,((1,1),(0,0)),mode='edge')
        broad=np.maximum.reduce([broad,np.roll(broad,-1,axis=1)-.008,np.roll(broad,1,axis=1)-.008,pad[:-2]-.010,pad[2:]-.010])
    floor=broad+.021
    # Interpolate up from skin to the upper mass. A broad outward belly around
    # the temple is deliberate; the lower turns progressively narrow.
    r0=floor[0]+.009;py=384-s*(z-.06)
    r=r0+(rtop-r0)*t+.21*np.sin(np.pi*t)
    # Keep the likeness of the already traced outline where the upper turns
    # meet the new section. Hold long folded ridges on the bias, never level.
    station=z+.43*np.cos(ang-.6)-.15*np.sin(2*ang)
    fold=(.016*np.cos(2*np.pi*station/.28)+.006*np.cos(4*np.pi*station/.28))*np.sin(np.pi*t)
    r=np.maximum(r+fold,floor);region=ease((np.abs(ang)-.53)/.52)*(1-ease((t-.70)/.30))
    new=np.dstack([direction[:,:,0]*r,direction[:,:,1]*r-.08,z])
    grid[:count+1]+=region[:,:,None]*(new-old[:count+1])
    shift=grid-old;full=np.concatenate([shift,shift[:,:1]],axis=1)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3)
        arr[N:]+=((1-ease(np.arange(1,78)/24))[:,None,None]*shift[0,82:93]).reshape(-1,3);key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    a=np.array([v.co[:] for v in strip.vertices])+shift.reshape(-1,3);strip.vertices.foreach_set('co',a.astype('f').ravel());strip.update()
    lining=bpy.data.objects['Pagg | turned temple selvage'].data
    a=np.array([v.co[:] for v in lining.vertices]).reshape(9,320,3);a+=(1-np.arange(9)/8)[:,None,None]*shift[0]
    lining.vertices.foreach_set('co',a.astype('f').ravel());lining.update()
    tex=next(k for k in mesh.materials[0].node_tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='four-panel-cotton.png')
    newfile=out/'polar-cotton.png';packed_image(newfile,np.concatenate([grid,grid[:,:1]],axis=1),np.load(pigments,allow_pickle=False));tex.image=bpy.data.images.load(str(newfile));tex.image.pack()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,polar_ear_fit=True,skin_rays=radius.size,geometry_held=False)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
