"""Fit the two cloth endpoints and trace fine sideburn growth on the native actor."""
import math
from pathlib import Path
from random import Random
BASE=".runtime/factory-native/sikh552-rider-face-turban-c12-reveal-dress/scene.blend"
SHA="cb61aa25e8ebe0534c009662b18bc449c38ec11b663aa6d9f3451c07fa180cb8"
def build(out,root,parent,control,h):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    if parent!=(root/BASE).resolve(strict=True):raise ValueError("RIDER_TUCK_SOURCE")
    h.checked(parent,SHA)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:raise ValueError("RIDER_TUCK_DRIVER")
    head=bpy.data.objects["Sikh rider head"];crown=bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"];beard=bpy.data.objects["Beard | cheek, jaw and moustache growth"]
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    hair=BVHTree.FromObject(beard,bpy.context.evaluated_depsgraph_get())
    first=175*321;rows=77;cols=11;anchor=int(321*.257)
    if len(crown.data.vertices)!=first+rows*cols:raise ValueError("RIDER_TUCK_TOPOLOGY")
    keys=crown.data.shape_keys.key_blocks;basis=keys[0];covered=keys["Cover tucked above left ear"]
    edges=[basis.data[anchor+i].co.copy() for i in range(cols)]
    center=sum(edges,Vector((0,0,0)))/cols
    def wrap_at(a,z,include_hair=False):
        d=Vector((math.sin(a),-math.cos(a),0));o=Vector((0,0,z))+d*3
        hit=skin.ray_cast(o,-d,4)[0]
        r=hit.dot(d) if hit is not None else .77
        if include_hair:
            hh=hair.ray_cast(o,-d,4)[0]
            if hh is not None:r=max(r,hh.dot(d))
        return d,r
    for j in range(rows):
        t=(j+1)/rows;seam=min(t/.135,1);seam=seam**2*(3-2*seam)
        for k,edge in enumerate(edges):
            u=k/(cols-1)-.5
            a=-1.66-.67*t+u*(.34+.41*t)+.055*math.sin(4.2*t)
            z=center.z-1.42*t+.07*u*t+.055*math.sin(3.7*u+1.8*t)*t
            d,r=wrap_at(a,z)
            dist=r+.046+.054*math.cos(2*math.pi*(1.38*u+.13*t))+.03*math.sin(math.pi*t)
            natural=edge.lerp(Vector((d.x*dist,d.y*dist,z)),seam)
            ind=first+j*cols+k;basis.data[ind].co=natural;crown.data.vertices[ind].co=natural
            ang=-1.66+3.33*t;span=max(0.,math.sin(math.pi*t))**.65
            top=.265-.121*span+.028*math.cos(3.3*t)-.087*math.sin(2*math.pi*t)*span
            width=.19+.63*span
            z=top-width*(.5-u)
            front,rr=wrap_at(ang,z,True)
            ridge=.044*(.55+.45*span)*math.cos(2*math.pi*(1.85*u+.57*t)) +.014*math.cos(2*math.pi*(3.25*u-.78*t))
            radius=rr+.054+ridge
            if t>.91:radius-=.13*((t-.91)/.09)**1.31
            crossed=edge.lerp(Vector((front.x*radius,front.y*radius,z)),seam)
            covered.data[ind].co=crossed
    covered.value=0;crown.data.update()
    mat=bpy.data.materials.new("Indigo | loose end of the same cotton");mat.use_nodes=True;tr=mat.node_tree;bs=tr.nodes["Principled BSDF"]
    bs.inputs["Roughness"].default_value=.86;bs.inputs["Specular IOR Level"].default_value=.16;bs.inputs["Sheen Weight"].default_value=.12
    n=tr.nodes.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=90;n.inputs["Detail"].default_value=2.4
    coord=tr.nodes.new("ShaderNodeTexCoord");tr.links.new(coord.outputs["Object"],n.inputs[0])
    ramp=tr.nodes.new("ShaderNodeValToRGB")
    for e,col in zip(ramp.color_ramp.elements,[(.015,.019,.049,1),(.036,.048,.094,1)]):e.color=col
    tr.links.new(n.outputs["Fac"],ramp.inputs[0]);tr.links.new(ramp.outputs[0],bs.inputs["Base Color"])
    bump=tr.nodes.new("ShaderNodeBump");bump.inputs["Strength"].default_value=.14;bump.inputs["Distance"].default_value=.003
    tr.links.new(n.outputs["Fac"],bump.inputs["Height"]);tr.links.new(bump.outputs[0],bs.inputs["Normal"])
    crown.data.materials.append(mat)
    for p in crown.data.polygons:
        if p.index>=174*320:p.material_index=len(crown.data.materials)-1
    # Taper cheek hairs from the actual skin into the bulk. Follicles start
    # at slightly different heights so the edge survives an oblique view.
    rng=Random(5530);g=bpy.data.objects["Beard | loose curl ends"].data
    for side in (-1,1):
        for _ in range(1650):
            ang=rng.uniform(.57,1.55);f=(ang-.57)/.98
            zroot=-.49+.5*f**1.55+rng.uniform(-.12,.035)
            length=rng.uniform(.12,.29);flow=rng.uniform(.032,.145);phase=rng.random()*2*math.pi
            sp=g.splines.new("POLY");sp.points.add(11);sp.material_index=rng.choices((0,1,2),(.57,.36,.07))[0]
            for i,pt in enumerate(sp.points):
                t=i/11;a=side*(ang-flow*t+.014*t*math.sin(4.9*t+phase));z=zroot-length*t
                d,rad=wrap_at(a,z);_,outer=wrap_at(a,z,True)
                rad=rad+.009+(.82*max(0,outer-rad)+.016)*t
                pt.co=(d.x*rad,d.y*rad,z,1);pt.radius=(.35+.6*min(1,t*6))*(1-.92*t)
    bpy.context.view_layer.update()
    h.report(out,"patch-evidence.json",dict(parent=SHA,joined_tail_vertices=rows*cols,keys=[basis.name,covered.name],neutral=covered.value,shared_anchor=cols,side_groom=3300))
    h.report(out,"snapshot.json",h.snapshot(bpy));h.report(out,"dependencies.json",control.dependencies(bpy,root));h.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
