"""Resample a folded crown as one outward-facing surface on radial rays."""
from pathlib import Path
import json
import numpy as np


def ease(a):
    a=np.clip(a,0,1)
    return a*a*(3-2*a)


def smooth(grid,sigma,axis):
    steps=np.arange(-int(2.7*sigma),int(2.7*sigma)+1)
    weights=np.exp(-.5*(steps/sigma)**2);weights/=weights.sum()
    if axis==1:return sum(w*np.roll(grid,k,axis=1) for k,w in zip(steps,weights))
    rows=np.arange(len(grid))
    return sum(w*grid[np.clip(rows+k,0,len(grid)-1)] for k,w in zip(steps,weights))


def turns(a,origin):
    d=a-origin
    s=np.roll(a,-1,axis=1)-np.roll(a,1,axis=1)
    n=np.cross(s,np.gradient(a,axis=0))
    quality=np.sum(d*n,axis=2)/np.maximum(1e-8,np.linalg.norm(d,axis=2)*np.linalg.norm(n,axis=2))
    return int((quality[2:-2]<0).sum())


def build(out,root,parent,control,h):
    import bpy,importlib.util
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'b971a74c607b43e9c58e5f0715e57af6e98f5c9739fdfeec265143e196f68d03')
    source=root/'results/sikh565-crown'
    h.checked(source/'indigo-guide.npz','be93265be04af951e1bca6d783e5c702c496e5ac823259068a767ab703994fdb')
    h.checked(source/'reverse-cotton.npy','2be71146f7d9597881b7f68e56eabaa6d30518d776206ada50537f3c616847ee')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    scene=bpy.context.scene;dep=bpy.context.evaluated_depsgraph_get()
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    mesh=obj.data;keys=mesh.shape_keys.key_blocks
    poses=[]
    for key in keys:
        p=np.empty((len(key.data),3),dtype='f');key.data.foreach_get('co',p.ravel());poses.append(p)
    n=175*321
    grid=poses[0][:n].reshape(175,321,3)
    original=grid[:,:320].astype(float).copy()
    face=[tuple(poly.vertices) for poly in mesh.polygons[:174*320]]
    tree=BVHTree.FromPolygons(grid.reshape(-1,3).tolist(),face)
    origin=np.array([0.,-.08,.57]);rr,cc=np.mgrid[:175,:320]
    # Identify exterior owners in the hero image before making any intervention.
    # The cut excludes the skin-side diagonal, background, nape and undercloth.
    head=bpy.data.objects['Sikh rider head']
    w=head.matrix_world
    right=Vector((.848048,-.529919,0));up=Vector((.008831,.014132,.999861))
    eye=right.cross(up);point=Vector((-.000445,-.1712,.06))
    def owners():
        dep=bpy.context.evaluated_depsgraph_get();counts={}
        for yy in range(115,308,7):
            for xx in range(216,506,7):
                if xx<450-1.35*(yy-92) or xx>485-.54*(yy-118):continue
                o=point+right*((xx-384)/174.82)+up*((384-yy)/174.82)+eye*6
                hit,_,_,_,who,_=scene.ray_cast(dep,w@o,-(w.to_3x3()@eye).normalized(),distance=15)
                key=who.name if hit else 'sky';counts[key]=counts.get(key,0)+1
        return counts
    owners_before=owners()
    # Make both angle indices monotonically increasing. Dense original positions
    # can reverse direction through the crown, making multiple surfaces visible.
    hem=original[0]-origin
    phi=np.unwrap(np.arctan2(hem[:,0],-hem[:,1]))
    polar0=np.arctan2(hem[:,2],np.hypot(hem[:,0],hem[:,1]))
    old=original-origin
    elevation=np.arctan2(old[:,:,2],np.hypot(old[:,:,0],old[:,:,1]))
    progress=np.median((elevation-elevation[0])/(1.557-elevation[0]),axis=1)
    progress=np.maximum.accumulate(progress)
    t=np.linspace(0,1,175)
    progress=ease(0*t)+.80*np.clip((progress-progress[0])/max(.01,progress[-1]-progress[0]),0,1)+.20*t
    theta=polar0+(1.556-polar0)*progress[:,None]
    unit=np.stack([np.cos(theta)*np.sin(phi),-np.cos(theta)*np.cos(phi),np.sin(theta)],axis=2)
    rho=np.zeros((175,320));miss=0
    for i in range(175):
        for j in range(320):
            v=unit[i,j];hit=tree.ray_cast(Vector(origin+v*3.6),Vector(-v),4.2)[0]
            if hit is None:miss+=1;continue
            rho[i,j]=np.dot(np.array(hit)-origin,v)
    good=rho>.15
    actual=np.linalg.norm(old,axis=2)
    for j in range(320):
        ok=np.flatnonzero(good[:,j])
        if len(ok)<130:raise ValueError('INSUFFICIENT_SHELL_RAY_COVERAGE')
        rho[:,j]=np.interp(t,t[ok],rho[ok,j])
    # Fair the radial depth without folding back in 3D, retaining the larger shape.
    large=smooth(smooth(rho,6.,1),4.6,0)
    depth=large+.10*np.clip(rho-large,-.05,.05)
    depth[0]=actual[0]
    rebuilt=origin+unit*depth[:,:,None]
    # Keep all eleven sewn root vertices and the actual lower hem in both states.
    foot=ease(rr/13)[:,:,None]
    rebuilt=original*(1-foot)+rebuilt*foot
    skin=BVHTree.FromObject(head,dep)
    for j,k in np.argwhere((rr>0)&(rebuilt[:,:,2]<1.84)):
        xx,yy,zz=rebuilt[j,k];ray=Vector((float(xx),float(yy),0))
        if ray.length<.14:continue
        ray.normalize();hit=skin.ray_cast(Vector((0,0,float(zz)))+3*ray,-ray,4)[0]
        if hit is not None:
            gap=hit.dot(ray)+.023-xx*ray.x-yy*ray.y
            if gap>0:rebuilt[j,k]+=np.asarray(ray)*gap
    new=np.concatenate([rebuilt,rebuilt[:,:1]],axis=1)
    delta=(new-grid).astype('f');delta[0]=0
    for key,p in zip(keys,poses):
        p[:n]+=delta.reshape(-1,3);key.data.foreach_set('co',p.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel());mesh.update()
    # Remap the portrait from actual reconstructed coordinates; the reverse
    # retains its own winding and uses local UV rather than mirrored facial art.
    spec=importlib.util.spec_from_file_location('cotton_atlas',Path(__file__).with_name('sikh_rider_textile565.py'))
    atlas=importlib.util.module_from_spec(spec);spec.loader.exec_module(atlas)
    path=atlas.atlas(out,new,np.load(source/'indigo-guide.npz',allow_pickle=False),np.load(source/'reverse-cotton.npy',allow_pickle=False),side_limited=True)
    tree=mesh.materials[0].node_tree
    tex=next(k for k in tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='worn-indigo.png')
    tex.image=bpy.data.images.load(str(path),check_existing=False);tex.image.pack()
    bpy.context.view_layer.update()
    np.savez_compressed(out/'crown-shell-readback.npz',original=original.astype('f'),radial=rebuilt.astype('f'))
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,source_inward=turns(original,origin),rebuilt_inward=turns(rebuilt,origin),
                 crown_ray_misses=miss,source_owners=owners_before,rebuilt_owners=owners(),actual_hem_change=float(abs(delta[0]).max()))
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
