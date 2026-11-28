"""Fit loose indigo cotton around the whole dressed face and a cropped shoulder."""
from pathlib import Path
from math import sin,cos,pi,atan2,hypot
BASE=".runtime/factory-native/sikh552-rider-face-turban-c13-tuck-dress/scene.blend"
SHA="8015b34c9e217d47b50d04deced528594dbfc3d04014f58a32a222ad02802674"
def build(out,root,parent,control,h):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    if parent!=(root/BASE).resolve(strict=True):raise ValueError("RIDER_CLOTH_CLEAR_SOURCE")
    h.checked(parent,SHA)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_CLOTH_CLEAR_DRIVER")
    head=bpy.data.objects["Sikh rider head"];crown=bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"]
    dg=bpy.context.evaluated_depsgraph_get()
    trees=[BVHTree.FromObject(bpy.data.objects[name],dg) for name in ("Sikh rider head","Beard | cheek, jaw and moustache growth","Moustache | upper lip and cheek curls","Beard | loose curl ends")]
    def radius(a,z):
        d=Vector((sin(a),-cos(a),0));o=Vector((0,0,z))+d*3
        return max([.52]+[v.dot(d) for tree in trees if (v:=tree.ray_cast(o,-d,4)[0]) is not None])
    keys=crown.data.shape_keys.key_blocks;base=keys[0];wrapped=keys["Cover tucked above left ear"]
    rows,cols=77,11;start=175*321;edge=[base.data[int(321*.257)+k].co.copy() for k in range(cols)]
    center=sum(edge,Vector((0,0,0)))/cols
    panel=np.empty((rows,cols,3))
    for j in range(rows):
        t=(j+1)/rows;mix=min(1,t/.14);mix=mix**2*(3-2*mix)
        for k,p in enumerate(edge):
            u=k/(cols-1)-.5
            a=-1.62-.78*t+u*(.29+.27*t)+.024*sin(5*t+u)
            z=center.z-.99*t+.095*t*u+.038*t*sin(5.2*u+2*t)
            r=.80+.077*(1-t)**2+.045*t+.040*cos(2*pi*(1.2*u+.27*t))
            natural=p.lerp(Vector((r*sin(a),-r*cos(a),z)),mix)
            index=start+j*cols+k;base.data[index].co=natural;crown.data.vertices[index].co=natural
            a=-1.66+3.35*t;span=max(0.,sin(pi*t))**.69
            top=.27-.126*span-.088*sin(pi*2*t)*span
            z=top-(.175+.65*span)*(.5-u)
            rr=max(radius(a+da,z+dz) for da in (-.034,0,.034) for dz in (-.079,0,.079))
            r=rr+.061+.047*(1+cos(2*pi*(1.74*u+.61*t+.088*sin(4*t+u))))+.014*sin(pi*(6*u+1.6*t))
            if t>.91:r-=.16*((t-.91)/.09)**1.35
            panel[j,k]=p.lerp(Vector((r*sin(a),-r*cos(a),z)),mix)
    # Test points between the grid vertices too. Only the intentional tucked
    # end is allowed under the crown. Any central penetration must be repaired
    # before saving the native proof.
    def sampled_clearance():
        low=3.
        for j in range(12,65):
            for k in range(cols-1):
                for v,u in ((.25,.25),(.50,.50),(.75,.75),(.25,.75),(.75,.25)):
                    p=(1-v)*((1-u)*panel[j,k]+u*panel[j,k+1])+v*((1-u)*panel[j+1,k]+u*panel[j+1,k+1])
                    a=atan2(p[0],-p[1]);low=min(low,hypot(p[0],p[1])-radius(a,p[2]))
        return low
    clearance=sampled_clearance()
    if clearance<.018:
        grow=.023-clearance
        if grow>.16:raise ValueError("RIDER_COVER_REQUIRES_REPLAN")
        for j in range(10,68):
            for k in range(cols):
                p=panel[j,k];a=atan2(p[0],-p[1]);p[0]+=grow*sin(a);p[1]-=grow*cos(a)
        clearance=sampled_clearance()
    if clearance<.017:raise ValueError("RIDER_COVER_PENETRATION:"+str(clearance))
    for j in range(rows):
        for k in range(cols):wrapped.data[start+j*cols+k].co=panel[j,k]
    wrapped.value=0;crown.data.update();bpy.context.view_layer.update()
    h.report(out,"patch-evidence.json",dict(parent=SHA,minimum_sampled_central_clearance=float(clearance),central_samples=53*10*5,uncovered_end=list(base.data[-1].co),surface_test="Against fitted skin, moustache, beard mass and rendered flyaways; purpose is geometric clearance only."))
    h.report(out,"snapshot.json",h.snapshot(bpy));h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
