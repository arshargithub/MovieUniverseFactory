"""Proof of one gathered material edge in both wearing states on a collar mock-up."""
import json
import numpy as np

PARENT = '5345d4ff2a6293568e91991b6099840a7097349afb10ca45b89163e378b69ad4'
PANEL = '4e11ca970356400207580ad663540980c8bcb4c2035708902d0ec9a056579f36'
FORM = '578e179ce1ed3222177422632b63710a1c20f79ef0e5a69a525a6518baf6262c'
CROWN = 175 * 321

def validated_panel(data):
    a,b=(np.asarray(data[k],dtype=np.float32) for k in ('released','covered'))
    if any(v.shape!=(78,11,3) or not np.isfinite(v).all() or np.max(np.abs(v))>5 for v in (a,b)):
        raise ValueError('SHAMLA574_PATTERN_DIMENSIONS')
    if not np.array_equal(a[0],b[0]):
        raise ValueError('SHAMLA574_DIFFERENT_ATTACHMENT')
    for cloth in (a,b):
        lengths=np.linalg.norm(np.diff(cloth,axis=1),axis=2).sum(axis=1)
        if np.max(np.abs(lengths-2.05))>.08:
            raise ValueError('SHAMLA574_BREADTH')
    return a,b

def dress_cotton(bpy,cloth,count):
    """Give the liberated end its own unbroken cotton surface; the original crown retains its UVs."""
    mat=bpy.data.materials.new('Shamla | blue-black washed cotton')
    mat.use_nodes=True
    tree=mat.node_tree;nodes=tree.nodes;link=tree.links.new;bs=nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=.94
    bs.inputs['Specular IOR Level'].default_value=.17
    bs.inputs['Sheen Weight'].default_value=.09
    tex=nodes.new('ShaderNodeTexCoord');mapping=nodes.new('ShaderNodeVectorMath');mapping.operation='MULTIPLY'
    mapping.inputs[1].default_value=(5.4,4.5,1.15);link(tex.outputs['Object'],mapping.inputs[0])
    dye=nodes.new('ShaderNodeTexNoise');dye.inputs['Scale'].default_value=4.6;dye.inputs['Detail'].default_value=3.3
    link(mapping.outputs[0],dye.inputs['Vector'])
    ramp=nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color=(.006,.009,.021,1)
    ramp.color_ramp.elements[1].color=(.025,.031,.066,1)
    link(dye.outputs['Fac'],ramp.inputs['Fac']);link(ramp.outputs[0],bs.inputs['Base Color'])
    grain=nodes.new('ShaderNodeTexNoise');grain.inputs['Scale'].default_value=200;grain.inputs['Detail'].default_value=1.8
    link(tex.outputs['Object'],grain.inputs['Vector'])
    relief=nodes.new('ShaderNodeBump');relief.inputs['Distance'].default_value=.004;relief.inputs['Strength'].default_value=.18
    link(grain.outputs[0],relief.inputs['Height']);link(relief.outputs[0],bs.inputs['Normal'])
    cloth.materials.append(mat)
    for poly in cloth.polygons:
        if any(v>=count for v in poly.vertices):poly.material_index=len(cloth.materials)-1


def garment(bpy, head, source):
    vertices=np.asarray(source['vertices']).reshape(11,80,3)
    def mesh(name,points,faces,color,roughness):
        data=bpy.data.meshes.new(name)
        data.from_pydata(points.reshape(-1,3).tolist(),[],faces)
        data.update()
        obj=bpy.data.objects.new(name,data)
        bpy.context.scene.collection.objects.link(obj)
        obj.parent=head
        mat=bpy.data.materials.new(name+' material');mat.use_nodes=True
        shader=mat.node_tree.nodes.get('Principled BSDF')
        shader.inputs['Base Color'].default_value=(*color,1);shader.inputs['Roughness'].default_value=roughness
        dye=mat.node_tree.nodes.new('ShaderNodeTexNoise');dye.inputs['Scale'].default_value=13;dye.inputs['Detail'].default_value=4
        ramp=mat.node_tree.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].color=tuple(.45*c for c in color)+(1,)
        ramp.color_ramp.elements[1].color=tuple(1.6*c for c in color)+(1,)
        mat.node_tree.links.new(dye.outputs['Fac'],ramp.inputs['Fac']);mat.node_tree.links.new(ramp.outputs['Color'],shader.inputs['Base Color'])
        tex=mat.node_tree.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=180
        bump=mat.node_tree.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.16;bump.inputs['Distance'].default_value=.006
        mat.node_tree.links.new(tex.outputs['Fac'],bump.inputs['Height']);mat.node_tree.links.new(bump.outputs['Normal'],shader.inputs['Normal'])
        data.materials.append(mat)
        for face in data.polygons:face.use_smooth=True
        return obj
    mesh('Fitting garment | crossed upper coat',vertices,source['faces'],(.029,.021,.017),.94)
    for label,a,b,width,depth,color in [
        ('inner collar',-1.9,-1.0,.18,.018,(.035,.029,.026)),
        ('overlapping collar',-.98,-2.09,.22,.026,(.072,.053,.042)),
        ('shoulder belt',-2.77,-.89,.122,.03,(.065,.033,.015))]:
        strips=[]
        for i in range(51):
            t=i/50;level=min(9,int(t*10));blend=t*10-level
            ring=(1-blend)*vertices[level]+blend*vertices[level+1]
            drop=(vertices[0,:,2].mean()-ring[:,2].mean())/(vertices[0,:,2].mean()-vertices[-1,:,2].mean())
            angle=a+(b-a)*drop
            width_at=width*(1. if label=='shoulder belt' else 1.15-.3*t)
            spots=[]
            for j in range(7):
                f=j/6;theta=angle+(2*f-1)*width_at
                index=(theta%(2*np.pi))*80/(2*np.pi);k=int(index);v=index-k
                pt=ring[k]*(1-v)+ring[(k+1)%80]*v
                pt=pt+(depth+.012*np.sin(np.pi*f))*np.array([np.cos(theta),np.sin(theta),.18])
                spots.append(pt)
            strips.append(spots)
        faces=[(i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1) for i in range(50) for j in range(6)]
        mesh('Fitting garment | '+label,np.asarray(strips),faces,color,.78 if label=='shoulder belt' else .92)

def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,PARENT)
    data=root/'results/sikh575-body/shoulder-pattern.json';h.checked(data,PANEL)
    source=root/'results/sikh573-shamla/tailoring-form.json';h.checked(source,FORM)
    released,covered=validated_panel(json.loads(data.read_text()))
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];cloth=crown.data
    keys=cloth.shape_keys.key_blocks
    links={}
    for edge in cloth.edges:
        a,b=sorted(edge.vertices)
        if a<CROWN<=b:links[b]=a
    if sorted(links)!=list(range(CROWN,CROWN+11)):raise ValueError('SHAMLA574_NATIVE_SEAM')
    seam=np.array([links[i] for i in sorted(links)])
    if len(set(seam))!=11:raise ValueError('SHAMLA574_ATTACHMENT_TOPOLOGY')
    original=np.array([v.co[:] for v in keys[0].data],dtype='f')
    # Every material point of the gathered edge is fixed to the crown in both states.
    # Only these eleven crown vertices change; a revealing render checks their neighbours.
    states={}
    for key in keys:
        xyz=np.array([v.co[:] for v in key.data],dtype='f')
        if key.name=='Cover tucked above left ear':panel=covered
        elif np.max(np.abs(xyz[CROWN:]-original[CROWN:]))<1e-5:panel=released
        else:raise ValueError('SHAMLA574_UNKNOWN_CLOTH_STATE:'+key.name)
        xyz[seam]=panel[0];xyz[CROWN:]=panel[1:].reshape(-1,3)
        key.data.foreach_set('co',xyz.ravel());states[key.name]=panel is covered
        if key==keys[0]:cloth.vertices.foreach_set('co',xyz.ravel())
    dress_cotton(bpy,cloth,CROWN)
    cloth.update();crown['shamla573_fitting']=True;crown['released_shoulder555']=True
    form=bpy.data.objects.get('Fitting only | shoulder stand')
    if form:form.hide_render=True
    import importlib.util
    from pathlib import Path
    spec=importlib.util.spec_from_file_location('rider_donor575',Path(__file__).with_name('sikh_rider_donor575.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    support=module.fitted_jacket(bpy,root,h)
    settled=np.asarray(support.pop('adjusted_release'),dtype='f')
    if not np.array_equal(settled[0],np.asarray(released[0],dtype='f')):
        raise ValueError('RIDER575_GATHERED_EDGE')
    for key in keys:
        if states[key.name]:continue
        xyz=np.array([v.co[:] for v in key.data],dtype='f')
        xyz[CROWN:]=settled[1:].reshape(-1,3)
        key.data.foreach_set('co',xyz.ravel())
        if key==keys[0]:cloth.vertices.foreach_set('co',xyz.ravel())
    released=settled
    cloth.update()
    bpy.context.view_layer.update()
    report=dict(panel_source=PANEL,shape_keys=states,seam_vertices=seam.tolist(),original_seam=original[seam].tolist(),
                native_paths=dict(covered=covered.tolist(),released=released.tolist()),
                collar='Seated MPFB body, coat section, crossed collar and bandolier.',donor=support)
    for name,item in [('patch-evidence',report),('snapshot',h.snapshot(bpy)),('dependencies',control.dependencies(bpy,root)),('script-diagnostics',control.script_diagnostics(bpy))]:
        h.report(out,name+'.json',item)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
