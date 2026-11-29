"""Inspect the real selvage and whether the headwrap hides the actor's pinna."""
import math
import numpy as np

def framecoords(xyz):
    theta=np.deg2rad(-107);tilt=np.arctan(.05/3);scale=768/(2.15*1.15)
    x,y,z=np.asarray(xyz).T;dx=-np.abs(x)+.83;dy=y-.055
    return (384+scale*(dx*np.cos(theta)+dy*np.sin(theta)),
            384-scale*((z+.19)*np.cos(tilt)-(dx*np.sin(theta)-dy*np.cos(theta))*np.sin(tilt)))

def visibility(bpy,head,crown):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    mesh=head.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    xyz=np.array([p.center[:] for p in mesh.polygons]);u,v=framecoords(xyz)
    # Deliberately oversample the outer rim and lower lobule of both ears.
    selected=(np.abs(xyz[:,0])>.75)&(((u-384)/51)**2+((v-290)/96)**2<1)
    deps=bpy.context.evaluated_depsgraph_get();skin=BVHTree.FromObject(head,deps)
    points=[]
    for row in xyz[selected]:
        # Keep the lateral pinna skin, excluding temple or skull surfaces which
        # project inside the ear box from the opposite side of the head.
        side=1 if row[0]>0 else -1
        lateral=Vector((side*.955,.292,.0167)).normalized()
        pt=Vector(row);hit=skin.ray_cast(pt+4*lateral,-lateral,5)[0]
        if hit is not None and (hit-pt).length<.009:points.append(pt)
    mats=[]
    for obj in bpy.context.scene.objects:
        if obj==head or obj.hide_render or obj.type not in {'MESH','CURVE'}:continue
        if obj!=crown and not obj.name.startswith(('Beard |','Moustache |','Forehead undercloth','Crown lining')):continue
        target=obj.matrix_world.inverted_safe()@head.matrix_world
        mats.append((obj.name,BVHTree.FromObject(obj,deps),target))
    if len(points)<45:raise ValueError('PINNA_SELECTION_EMPTY')
    counts={};bare={};examples=[];crown_counts={}
    for el in (-10,1,12):
        for az in sorted(set(range(-180,180,12))|{-141,-107,-77,-34,0,32,87,143,180}):
            a,e=math.radians(az),math.radians(el)
            out=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
            k=f'{az}/{el}';hits=0;seen=0;crown_only=0
            for pt in points:
                origin=pt+4*out;hit=skin.ray_cast(origin,-out,5)[0]
                if hit is None or (hit-pt).length>.012:continue
                seen+=1;occluders=[]
                for label,surface,target in mats:
                    ori=target@origin;to=target@pt-ori;dist=to.length
                    p2=surface.ray_cast(ori,to.normalized(),dist-.006)[0]
                    if p2 is not None:occluders.append(label)
                if crown.name not in occluders:crown_only+=1
                if not occluders:
                    hits+=1
                    if len(examples)<25:examples.append([az,el,*pt])
            counts[k]=hits;bare[k]=seen;crown_counts[k]=crown_only
    return dict(samples=len(points),height_angles=[-10,1,12],worn_exposed=counts,crown_only=crown_counts,
                bare_visible=bare,examples=examples,occluding_objects=[name for name,_,_ in mats])

def cutaway(bpy,crown,head):
    # Leave the continuous crown fabric opaque along the joined seam.
    # Only the surface in front of the ear is removed. A thread-colour
    # diagnostic marks the *actual* polygons on each side of the shared edges.
    from mathutils import Vector
    mesh=crown.data
    # The aperture is an inspection device. Light the native skin beneath it
    # and suppress diagnostic shadowing from the removed outer layers.
    crown.visible_shadow=False
    for ob in bpy.context.scene.objects:
        if ob.name.startswith(('Beard |','Moustache |')):ob.visible_shadow=False
    lamp=bpy.data.lights.new('Inspection | reflected fill','POINT');light=bpy.data.objects.new('Inspection | reflected fill',lamp)
    bpy.context.scene.collection.objects.link(light);light.location=head.matrix_world@Vector((-1.41,.18,.13))
    lamp.energy=7;lamp.shadow_soft_size=.12
    ghost=bpy.data.materials.new('Inspection only | pinna aperture');ghost.use_nodes=True
    tree=ghost.node_tree;tree.nodes.clear()
    tree.links.new(tree.nodes.new('ShaderNodeBsdfTransparent').outputs[0],tree.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    mesh.materials.append(ghost);hidden=len(mesh.materials)-1
    thread=bpy.data.materials.new('Inspection only | shared selvage');thread.use_nodes=True
    sh=thread.node_tree.nodes.get('Principled BSDF');sh.inputs['Base Color'].default_value=(.56,.27,.052,1);sh.inputs['Roughness'].default_value=.95
    mesh.materials.append(thread);traced=len(mesh.materials)-1
    xyz=np.array([poly.center[:] for poly in mesh.polygons]);u,v=framecoords(xyz)
    aperture=(((u-384)/79)**2+((v-288)/119)**2<1)&(xyz[:,0]<-.42)
    positions=np.arange(len(xyz));cut=174*320;sel=int(crown['seam_start555']);j,k=np.divmod(positions,320)
    marked=(positions<cut)&(j<28)&(k>=sel+3)&(k<=sel+6)
    rr,cc=np.divmod(positions-cut,10)
    marked|=(positions>=cut)&(rr<12)&(cc>=3)&(cc<=6)
    values=np.empty(len(xyz),'i');mesh.polygons.foreach_get('material_index',values)
    values[(positions<cut)&aperture]=hidden;values[marked]=traced
    mesh.polygons.foreach_set('material_index',values);mesh.update()
    facing=bpy.data.objects.get('Crown lining | fitted lower selvage')
    if facing:
        lining=facing.data
        lining.materials.append(ghost)
        xyz=np.array([poly.center[:] for poly in lining.polygons]);u,v=framecoords(xyz)
        visible=(((u-384)/79)**2+((v-288)/119)**2<1)&(xyz[:,0]<-.42)
        materials=np.empty(len(xyz),'i')
        lining.polygons.foreach_get('material_index',materials)
        materials[visible]=len(lining.materials)-1
        lining.polygons.foreach_set('material_index',materials)
        facing.visible_shadow=False;lining.update()


def pinna_id(bpy,head):
    mesh=head.data;xyz=np.array([p.center[:] for p in mesh.polygons]);u,v=framecoords(xyz)
    sel=(np.abs(xyz[:,0])>.75)&(((u-384)/51)**2+((v-290)/96)**2<1)
    mat=bpy.data.materials.new('Inspection only | ear camera-ray ID');mat.use_nodes=True
    tree=mat.node_tree;tree.nodes.clear()
    out=tree.nodes.new('ShaderNodeOutputMaterial');mix=tree.nodes.new('ShaderNodeMixShader')
    diffuse=tree.nodes.new('ShaderNodeBsdfDiffuse');diffuse.inputs['Color'].default_value=(.28,.14,.079,1)
    em=tree.nodes.new('ShaderNodeEmission');em.inputs['Color'].default_value=(1,0,1,1)
    path=tree.nodes.new('ShaderNodeLightPath');tree.links.new(path.outputs['Is Camera Ray'],mix.inputs[0])
    tree.links.new(diffuse.outputs[0],mix.inputs[1]);tree.links.new(em.outputs[0],mix.inputs[2]);tree.links.new(mix.outputs[0],out.inputs[0])
    mesh.materials.append(mat);vals=np.empty(len(mesh.polygons),'i');mesh.polygons.foreach_get('material_index',vals)
    vals[sel]=len(mesh.materials)-1;mesh.polygons.foreach_set('material_index',vals);mesh.update()


def face_regions(bpy, head, crown):
    """Render unshaded material ownership in the worn camera, including the entire ear neighbourhood."""
    def label(name, rgb):
        mat=bpy.data.materials.new('Inspection | '+name);mat.use_nodes=True
        tree=mat.node_tree;tree.nodes.clear()
        out=tree.nodes.new('ShaderNodeOutputMaterial');colour=tree.nodes.new('ShaderNodeEmission')
        colour.inputs['Color'].default_value=(*rgb, 1);tree.links.new(colour.outputs[0],out.inputs[0])
        return mat
    skin=label('facial skin',(.02,.80,.66));ears=label('whole ear and surrounding skin',(.94,.012,.59))
    hair=label('visible hair',(.42,.15,.015));cloth=label('cloth',(.035,.12,.47))
    mesh=head.data;mesh.materials.clear();mesh.materials.append(skin);mesh.materials.append(ears)
    x,y,z=np.asarray([p.center[:] for p in mesh.polygons]).T
    # Conservative region encloses the whole pinna and adjacent scalp. The
    # bare positive view documents its actual boundary on this character.
    zone=(abs(x)>.45)&(y>-.39)&(y<.52)&(z>-.77)&(z<.74)
    mesh.polygons.foreach_set('material_index',zone.astype('i'));mesh.update()
    for ob in bpy.context.scene.objects:
        if ob==crown or ob.name.startswith(('Forehead undercloth','Crown lining')):material=cloth
        elif ob.name.startswith(('Beard |','Moustache |')):material=hair
        else:continue
        for slot in ob.material_slots:slot.material=material
