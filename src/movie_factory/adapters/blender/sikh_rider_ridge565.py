"""Fit both camera silhouettes and turn the actual lap edges over the crown."""
from pathlib import Path
import json
import numpy as np


def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)


def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'9a0dd8849abe2f373ddc4ffdfc60ce8aee1c7a59baecd12abf6ae4af2f791324')
    guide=root/'results/sikh565-crown/ridge-guide.npz'
    h.checked(guide,'2e2b02a5a814be62ef47dc0a578e8095324ca9cd2636dda835c60704932f614d')
    curves=np.load(guide,allow_pickle=False)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    mesh=obj.data
    keys=mesh.shape_keys.key_blocks
    poses=[]
    for key in keys:
        coords=np.empty((len(key.data),3),dtype='f')
        key.data.foreach_get('co',coords.ravel())
        poses.append(coords)
    count=175*321
    x,y,z=poses[0][:count].astype(float).T
    rows=np.repeat(np.arange(175),321)
    cols=np.tile(np.arange(321),175)
    axis=np.arange(768)
    top_changes=[];top_weights=[];flank_changes=[]
    ridges=np.zeros_like(x)
    course_edge=np.zeros_like(x)
    for name,angle,side in [('left',32,1),('right',36,-1)]:
        co,si=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
        px=384+174.82*(side*co*(x+.000445)-si*(y+.1712))
        py=384-174.82*(side*si*.01666*(x+.000445)+co*.01666*(y+.1712)+.999861*(z-.06))
        hi=np.interp(px,axis,curves[name])
        ref=np.interp(px,axis,curves['top'])
        dist=py-hi
        near=smooth((px-160)/24)*smooth((549-px)/25)*(1-smooth((dist-3)/57))
        # Choose the actual contour at each camera. Summing the corrections would
        # double the ridge height where the two projections see the same summit.
        top_changes.append(near*np.clip(hi-ref,-10,20))
        top_weights.append(near)
        low=np.interp(py,axis,curves[name+'_rear'])
        reference=np.interp(py,axis,curves['rear'])
        rim=smooth((py-270)/30)*smooth((485-py)/17)*(1-smooth(abs(px-low)/38))
        flank_changes.append(np.clip(reference-low,-12,12)*rim)
        exposed=smooth((-(side*si*x+co*(y+.1))+.04)/.38)
        # A folded lap has one narrow lip and a broad plane underneath. Resolve
        # its taper all the way into the hairline without displacing the hem.
        for yo,xo in [
            ([98,130,180,238,298,365,426,468],[453,404,345,279,218,176,159,186]),
            ([104,135,175,223,277,328,387,440,471],[488,472,441,393,344,295,249,221,225]),
        ]:
            gap=px-np.interp(py,yo,xo)
            env=smooth((py-yo[0]+9)/17)*smooth((yo[-1]+5-py)/20)
            ridge=(.029*np.exp(-((gap+3)/5.8)**2)-.018*np.exp(-((gap-3)/3.4)**2))
            ridges+=ridge*env*exposed
            course_edge+=np.exp(-((gap+3)/5.7)**2)*env*exposed
    weights=top_weights[0]+top_weights[1]
    dz=(top_changes[0]+top_changes[1])/np.maximum(1,weights)
    # The distinct folded summit and edge breaks remain visible under studio light.
    crest=smooth((z-1.41)/.25)
    dz+=crest*(2.2+3.7*np.clip(course_edge,0,1))
    delta=np.zeros((count,3),dtype='f')
    delta[:,2]=dz/174.82
    for move,angle,side in zip(flank_changes,[32,36],[1,-1]):
        delta[:,0]+=move*side*np.cos(np.deg2rad(angle))/174.82
        delta[:,1]-=move*np.sin(np.deg2rad(angle))/174.82
    radius=np.maximum(.25,np.hypot(x,y+.08))
    delta[:,0]+=ridges*x/radius
    delta[:,1]+=ridges*(y+.08)/radius
    # Pin both the forehead and the stitched root across its complete width.
    pins=np.maximum((1-smooth(rows/16))*(1-smooth(abs(cols-160)/65)),
                    (1-smooth(rows/13))*(1-smooth(abs(cols-87)/21)))
    delta*=1-pins[:,None]
    delta[rows==0]=0
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for i in np.flatnonzero((np.linalg.norm(delta,axis=1)>.001)&(z<1.82)):
        xx,yy,zz=poses[0][i]+delta[i];ray=Vector((float(xx),float(yy),0))
        if ray.length<.2:continue
        ray.normalize()
        hit=skin.ray_cast(Vector((0,0,float(zz)))+3*ray,-ray,4)[0]
        if hit is not None:
            gap=hit.dot(ray)+.018-xx*ray.x-yy*ray.y
            if gap>0:delta[i]+=gap*np.asarray(ray)
    for key,pose in zip(keys,poses):
        pose[:count]+=delta
        key.data.foreach_set('co',pose.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel())
    mesh.update();bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(surface_only=False,parent=parent.parent.name,max_new_crown_shift=float(abs(delta).max()),pinned_row_error=float(abs(delta[:321]).max()))
    assert proof['pinned_row_error']==0
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
