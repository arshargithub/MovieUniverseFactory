"""Seat the diagonal temple hem against the governing portrait's cloth/skin boundary."""
import json
import numpy as np


def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)


def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'c25f00ca07e3bb600bf6240d370f6c90d441ef67b1f03fc0ee1be381f979ff14')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    mesh=obj.data;keys=mesh.shape_keys.key_blocks
    poses=[]
    for key in keys:
        p=np.empty((len(key.data),3),dtype='f')
        key.data.foreach_get('co',p.ravel());poses.append(p)
    crown=poses[0][:175*321].reshape(175,321,3).astype(float)
    a=np.arange(321);near=np.where(a<=160,a,320-a)
    sgn=np.where(a<=160,1,-1)
    x,y,z=crown[0].T
    # Physical hem correspondence uses the actual lower mesh row. Colour selection
    # in the render would also contain beard shadow and the lining around the ear.
    px=384+174.82*(sgn*.848048*(x+.000445)-.529919*(y+.1712))
    py=384-174.82*(sgn*.008831*(x+.000445)+.014132*(y+.1712)+.999861*(z-.06))
    guide_x=[241,247,254,276,301,320,338,358,374,390,409,427,440,465]
    guide_y=[474,461,448,420,390,371,351,331,315,299,282,265,250,222]
    ty=np.interp(px,guide_x,guide_y)
    move=np.clip(py-ty+2,0,35)
    move*=ease((near-92)/10)*ease((151-near)/13)
    # Keep the forehead seam and sewn root fixed. Taper into the next folds to
    # avoid creating a lip, and let the newly raised skin-contact edge follow the head.
    row=np.arange(175)[:,None]
    delta=np.zeros_like(crown)
    delta[:,:,2]=(1-ease(row/45))*move[None,:]/174.82
    shifted=crown+delta
    skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    for rr,cc in np.argwhere(delta[:,:,2]>.0002):
        xx,yy,zz=shifted[rr,cc];ray=Vector((float(xx),float(yy),0))
        if ray.length<.2:continue
        ray.normalize();hit=skin.ray_cast(Vector((0,0,float(zz)))+3*ray,-ray,4)[0]
        if hit is None:continue
        gap=xx*ray.x+yy*ray.y-hit.dot(ray)
        # Seat the lower layers back toward the ear while keeping a cloth thickness.
        amount=max(.020-gap,-.033*(1-ease(rr/19))*ease(delta[rr,cc,2]/.06))
        delta[rr,cc]+=np.asarray(ray)*amount
    d=delta.reshape(-1,3).astype('f')
    assert not np.any(delta[:,82:93]) and not np.any(delta[:,151:170])
    for key,p in zip(keys,poses):
        p[:len(d)]+=d;key.data.foreach_set('co',p.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel());mesh.update();bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,hem_change=float(np.max(np.linalg.norm(d,axis=1))),temple_hem_lift_px=float(move.max()),
                 pinned_forehead_and_root=True)
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
