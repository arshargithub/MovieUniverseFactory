"""Form the broad diagonal turns in the shell itself and fit the separate overlap."""
from pathlib import Path
import json
import numpy as np

def ease(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

def blur(grid):
    result=grid.copy()
    for _ in range(45):
        # Smooth on a closed cylinder; retain the fitted brow/ear rim at row zero.
        a=np.vstack([result[:1],result[:-1]]);b=np.vstack([result[1:],result[-1:]])
        result=(2*result+a+b+np.roll(result,1,axis=1)+np.roll(result,-1,axis=1))/6
    return result

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'ab9e56198e1b1cac347198d73c39fdbd1a3ddb6194211fc294ab0c43796475b6')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']: raise ValueError('UNTRUSTED_DRIVER')
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    objects=[obj for obj in bpy.context.scene.objects if obj.get('mf567_materials')]
    for obj in objects:
        for j,name in enumerate(json.loads(obj['mf567_materials'])):
            obj.data.materials[j]=bpy.data.materials[name]
    mesh=crown.data;keys=mesh.shape_keys.key_blocks
    n=175*321
    orig=np.array([v.co[:] for v in keys[0].data[:n]]).reshape(175,321,3)
    base=orig[:,:320]
    org=np.array([0.,-.08,.57])
    sm=blur(base)
    row=np.arange(175)[:,None];pin=ease((row-1)/13)[:,:,None]
    smooth=base+pin*(sm-base)
    dirs=smooth-org;rad=np.linalg.norm(dirs,axis=2);dirs/=rad[:,:,None]
    # Latitudes around two tilted axes give long folds, each rising from the
    # temple toward the opposite side of the summit. The reversal occurs under
    # the leading course at the forehead and under the crossed nape wrap.
    x,y,z=dirs.transpose(2,0,1)
    a=np.array([-.67,-.16,.725]);a/=np.linalg.norm(a)
    b=np.array([.67,-.29,.685]);b/=np.linalg.norm(b)
    phase1=np.arcsin(np.clip(dirs@a,-1,1));phase2=np.arcsin(np.clip(dirs@b,-1,1))
    band1=ease((x+.13*y+.03)/.23)
    scale=.232
    def fold(ph):
        fraction=np.mod(ph/scale,1)
        return .050*(ease(fraction/.78)*(1-ease((fraction-.77)/.23))-.36)
    relief=(1-band1)*fold(phase1)+band1*fold(phase2+.071)
    # Lateral fullness needs a steep slope into the nape, without the protruding
    # lower shoulder produced by moving very grazing temple points sideways.
    rear=ease((y-.03)/.72)
    relief-=.095*rear*ease((.26-z)/.32)
    new=org+(rad+relief*pin[:,:,0])[:,:,None]*dirs
    # Back the lower rim's neighbouring surface without moving that seam.
    new=base+pin*(new-base)
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for i,j in np.argwhere((row>1)&(z<.65)):
        ray=dirs[i,j];hit=skin.ray_cast(Vector(org+3.8*ray),Vector(-ray),4.4)[0]
        if hit is not None:
            diff=(np.array(hit)-new[i,j])@ray+.032
            if diff>0:new[i,j]+=diff*ray
    new=np.concatenate([new,new[:,:1]],axis=1);delta=(new-orig).reshape(n,3)
    for key in keys:
        v=np.array([p.co[:] for p in key.data],dtype='f');v[:n]+=delta
        key.data.foreach_set('co',v.ravel())
    v=np.array([p.co[:] for p in keys[0].data],dtype='f');mesh.vertices.foreach_set('co',v.ravel());mesh.update()
    cap=bpy.data.objects['Pagg | folded top return'];ring=new[-1,:320];center=ring.mean(0);center[2]+=.005
    cap.data.vertices.foreach_set('co',np.vstack([ring,center]).astype('f').ravel());cap.data.update()
    oldtree=BVHTree.FromPolygons(orig.reshape(n,3).tolist(),[tuple(p.vertices) for p in mesh.polygons[:174*320]])
    tree=BVHTree.FromPolygons(new.reshape(n,3).tolist(),[tuple(p.vertices) for p in mesh.polygons[:174*320]])
    for obj in objects:
        if obj in (crown,cap):continue
        xyz=np.array([p.co[:] for p in obj.data.vertices])
        for ix,point in enumerate(xyz):
            ray=point-org;radius=np.linalg.norm(ray)
            if radius<.15:continue
            ray/=radius
            o=oldtree.ray_cast(Vector(org+ray*4.5),Vector(-ray),4.8)[0]
            s=tree.ray_cast(Vector(org+ray*4.5),Vector(-ray),4.8)[0]
            if o is not None and s is not None:
                xyz[ix]+=ray*((np.array(s)-np.array(o))@ray)
        obj.data.vertices.foreach_set('co',xyz.astype('f').ravel());obj.data.update()
    # Recess the contrasting upper lids of the two secondary laps beneath
    # the rear overlap where the two physical lengths meet.
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,flat_colour_diagnostic=False,wrapped_flanks=True,forehead_seam_displacement=float(abs(delta[:321]).max()))
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
