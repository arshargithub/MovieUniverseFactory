"""Give the jaw a translucent, layered perimeter with varied, wavy locks."""
from math import atan2,cos,hypot,pi,sin
from random import Random
from pathlib import Path
SOURCE='.runtime/factory-native/sikh552-rider-face-turban-c19-jaw-dress/scene.blend'
SHA='001865229f18ea796a869d866eb4ad4f3a2a057db4c71e3e51d7dcf1c481f586'
ATLAS='cc03bb9bb5e4cca6b0f15bafa891be24275fa4221a62746d796c0ca2e743c55d'


def build(out,root,parent,control,h):
    import bpy,numpy as np,json
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    if parent!=(root/SOURCE).resolve(strict=True):raise ValueError('RIDER_LOCKS_PARENT')
    h.checked(parent,SHA);p=root/'.runtime/art-direction/sikh552-head/guides/jaw-locks.png';h.checked(p,ATLAS)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('RIDER_LOCKS_DRIVER')
    head=bpy.data.objects['Sikh rider head'];beard=bpy.data.objects['Beard | cheek, jaw and moustache growth'];crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];grid=np.array([v.co[:] for v in beard.data.vertices]).reshape(175,321,3)
    def inset(x,y,z):
        t=np.clip((-1.05-z)/.64,0,1);return x*(1-.080*t),y+.052*t,z+.075*t
    for v in beard.data.vertices:v.co=inset(*v.co)
    beard.data.update()
    for name in ('Beard | loose curl ends','Beard | layered jaw locks'):
        for s in bpy.data.objects[name].data.splines:
            for pt in s.points:
                x,y,z,w=pt.co;pt.co=(*inset(x,y,z),w)
    rng=Random(55220);verts=[];faces=[];uvs=[]
    for layer,total in enumerate((167,106,122)):
        for a_index in range(total):
            a=-1.89+3.78*(a_index+rng.uniform(-.47,.47))/total;k=round(160+160*a/pi)
            j=rng.randrange(*((24,56),(48,90),(86,110))[layer]);rootpt=grid[j,k];xr,yr,zr=rootpt
            finish=(-1.79+.18*(abs(xr)/.76)**2+rng.uniform(-.19,.07)) if layer==0 else zr-rng.uniform(.29,.62)
            if finish>=zr-.10:finish=zr-rng.uniform(.15,.28)
            L=zr-finish;w=rng.uniform(.100,.231);swing=rng.uniform(.034,.098);phase=rng.uniform(0,2*pi);drift=rng.uniform(-.086,.086);spin=rng.uniform(-.49,.49);lift=rng.uniform(.035,.093);atlas=rng.randrange(8);start=len(verts)
            for j2 in range(19):
                t=j2/18;z=zr-L*t;table=grid[round(max(0,j*.40)):j+1,k,:];idx=int(abs(table[:,2]-z).argmin());base=table[idx].copy();low=table[:,2].min();x,y=base[:2]
                dx=drift*t+swing*t*(sin(phase+6.1*t)-sin(phase));d=np.array((sin(a),-cos(a)));tan=np.array((cos(a),sin(a)))
                # Root immediately beneath the mass. The outer lock breaks
                # away and falls under gravity below its last supported row.
                center=np.array((x,y))+d*(lift*sin(.78*pi*t)-.015*(1-t))+tan*dx
                below=max(0,low-z);center[0]*=(1-min(.16,below*.54));center[1]+=.10*below
                for u in (0,.5,1):
                    off=(u-.5)*w*(1-.18*t);curled=off*sin(spin+.46*sin(phase+5*t))+.030*sin(pi*u)*sin(pi*t)
                    loc=center+tan*off+d*curled;verts.append((loc[0],loc[1],z));uvs.append(((atlas+u)/8,1-t))
                if j2:
                    for n in range(2):
                        b=start+(j2-1)*3+n;faces.append((b,b+1,b+4,b+3))
    me=bpy.data.meshes.new('Jaw clumps with transparent edges');me.from_pydata(verts,[],faces);me.update();obj=bpy.data.objects.new('Beard | separated wavy locks',me);bpy.context.scene.collection.objects.link(obj);obj.parent=beard
    uv=me.uv_layers.new(name='Hair fibres');uv.data.foreach_set('uv',np.array([uvs[l.vertex_index] for l in me.loops],dtype=np.float32).ravel());me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    mat=bpy.data.materials.new('Jaw curls | strand coverage');mat.use_nodes=True;tree=mat.node_tree;sh=tree.nodes['Principled BSDF'];tex=tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(p));tex.image.pack();tree.links.new(tex.outputs['Alpha'],sh.inputs['Alpha']);tree.links.new(tex.outputs['Color'],sh.inputs['Base Color']);sh.inputs['Roughness'].default_value=.71;sh.inputs['Specular IOR Level'].default_value=.17;sh.inputs['Sheen Weight'].default_value=.085;me.materials.append(mat)
    bpy.context.view_layer.update();graph=bpy.context.evaluated_depsgraph_get();ribbons=BVHTree.FromObject(obj,graph);cover=crown.data.shape_keys.key_blocks['Cover tucked above left ear'];panel=np.array([v.co[:] for v in list(cover.data)[321*175:]]).reshape(77,11,3);clear=3.;hits=0
    for j in range(12,65):
        for k in range(10):
            for t,u in ((.25,.25),(.5,.5),(.75,.75),(.25,.75),(.75,.25)):
                x,y,z=(1-t)*((1-u)*panel[j,k]+u*panel[j,k+1])+t*((1-u)*panel[j+1,k]+u*panel[j+1,k+1]);r=hypot(x,y);d=Vector((x/r,y/r,0));hit=ribbons.ray_cast(Vector((0,0,z))+d*3,-d,5)[0]
                if hit is not None:clear=min(clear,r-hit.dot(d));hits+=1
    if clear<.012:raise ValueError('RIDER_CURL_OVER_CLOTH:'+str(clear))
    previous=json.loads((parent.parent/'patch-evidence.json').read_text());info=dict(parent=SHA,section=previous['section'],terminal=previous['terminal'],plane_y=previous['plane_y'],probe=previous['probe'],central_hair_clearance=min(clear,previous['central_hair_clearance']),registered_samples=2650,ribbon_hits=hits,lock_count=sum((167,106,122)))
    h.report(out,'patch-evidence.json',info);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy));bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
