"""Shape the side courses over the real pinnae and turn the free lower edge inward."""
from math import pi
import numpy as np


def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'4551f72f6ee00ac0bee758da3c7f196ddd5ee83953e0e1226f1ee8d61d350e5f')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    head=bpy.data.objects['Sikh rider head']
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    keys=crown.data.shape_keys.key_blocks
    base=np.array([p.co[:] for p in keys[0].data],dtype='f')
    grid=base[:175*321].reshape(175,321,3)
    offsets=np.zeros_like(base)
    twist=offsets[:175*321].reshape(grid.shape)
    def smooth(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    def surface(x,y,z):
        d=Vector((float(x),float(y),0)).normalized()
        hit=skin.ray_cast(Vector((0,0,float(z)))+3*d,-d,4)[0]
        gap=None if hit is None else float(np.hypot(x,y)-hit.dot(d))
        return np.array(d),gap
    seam=int(crown.get('seam_start555',82))
    before=[];after=[]
    for k,edge in enumerate(grid[0]):
        angle=abs(np.arctan2(edge[0],-edge[1]))
        w=smooth((angle-.68)/.43)*smooth((2.52-angle)/.48)
        for j,point in enumerate(grid[:,k]):
            weight=w*smooth((.82-(point[2]-edge[2]))/.68)
            if weight==0:continue
            d,gap=surface(*point)
            if gap is None:continue
            inward=weight*min(.215,max(0,gap-.036))
            twist[j,k]=-inward*d
            if j==0 and w>.9:before.append(gap);after.append(gap-inward)
    # The first strip shares vertices with the wrap. Move the following rows
    # by the same displacement, easing to the unchanged end of the panel.
    anchor=twist[0,seam:seam+11]
    for j in range(77):
        offsets[175*321+11*j:175*321+11*(j+1)]=anchor*(1-smooth((j+1)/25))
    for key in keys:
        q=np.array([p.co[:] for p in key.data],dtype='f')
        key.data.foreach_set('co',(q+offsets).ravel())
    crown.data.vertices.foreach_set('co',(base+offsets).ravel());crown.data.update()
    # Give the exposed selvage a fabric underside. The return is tapered to
    # zero where the frontal ochre band already sits directly against skin.
    ring=grid[0,:320]+twist[0,:320];verts=[];faces=[];width=320
    for j in range(9):
        t=j/8
        for k,(x,y,z) in enumerate(ring):
            d,gap=surface(x,y,z)
            angle=abs(np.arctan2(x,-y))
            w=smooth((angle-.75)/.36)*smooth((2.65-angle)/.4)
            p=np.array((x,y,z)) - d*t*max(0,(gap or 0)-.003)*w
            p[2]+=(.035*t-.009*np.sin(pi*t))*w
            verts.append(p)
            if j and w>.002:
                a=(j-1)*width+k;b=(j-1)*width+(k+1)%width
                faces.append((a,b,b+width,a+width))
    m=bpy.data.meshes.new('Indigo selvage return');m.from_pydata(verts,[],faces);m.update()
    inner=bpy.data.objects.new('Pagg | turned temple selvage',m);bpy.context.scene.collection.objects.link(inner)
    inner.parent=crown
    mat=bpy.data.materials.new('Inner face of indigo cotton');mat.use_nodes=True
    shader=mat.node_tree.nodes.get('Principled BSDF');shader.inputs['Base Color'].default_value=(.035,.035,.082,1)
    shader.inputs['Roughness'].default_value=.94;shader.inputs['Specular IOR Level'].default_value=.08
    m.materials.append(mat)
    for poly in m.polygons:poly.use_smooth=True
    bpy.context.view_layer.update()
    proof=dict(temple_gap_medians=[float(np.median(before)),float(np.median(after))],source_count=len(before),
               seam_start=seam,root_first_row_distortion=float(abs(offsets[175*321:175*321+11]-anchor).max()),terminal_delta=float(abs(offsets[-11:]).max()))
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
