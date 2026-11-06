"""Static534surface controls. No mesh, pose or retained shader changes."""
import hashlib,json
from pathlib import Path
import numpy as np
SOURCE='d2af68bc28c6fc2ba9e6cac5eb8973762cc96eb61b7830bb24b0f1701cd03dd3'
OBJECTS=('MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input')
def geometry_digest(bpy):
 h=hashlib.sha256()
 for ob in sorted(bpy.data.objects,key=lambda x:x.name):
  if ob.type=='MESH':
   h.update(ob.name.encode());h.update(np.asarray([v.co[:] for v in ob.data.vertices],dtype=np.float64).tobytes());h.update(np.asarray(ob.matrix_world,dtype=np.float64).tobytes())
  elif ob.type=='ARMATURE':
   h.update(ob.name.encode())
   for bone in ob.pose.bones:h.update(bone.name.encode());h.update(np.asarray(bone.matrix,dtype=np.float64).tobytes())
 return h.hexdigest()
def run(bpy,out,loader):
 fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__);valid=ctx['source']['sha256']==SOURCE
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=276,entity='Exact534static wrist, not artistic qualification',expected=SOURCE,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('GRIP505_STATIC_SOURCE')
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();objects=[bpy.data.objects[n] for n in OBJECTS];original={ob.name:list(ob.data.materials) for ob in objects};material=objects[0].data.materials[0];before=geometry_digest(bpy)
 shader=dict(name=material.name,nodes=[dict(name=n.name,type=n.bl_idname,operation=getattr(n,'operation',None)) for n in material.node_tree.nodes],links=[dict(source=l.from_node.name,source_socket=l.from_socket.name,target=l.to_node.name,target_socket=l.to_socket.name) for l in material.node_tree.links]);(out/'shader505.json').write_text(json.dumps(shader,indent=2)+'\n')
 saved=(scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath);lights=set(o for o in bpy.data.objects if o.type=='LIGHT');images=[]
 try:
  for mode in ['flat','nobump']:
   mat=material.copy() if mode=='nobump' else bpy.data.materials.new('505 transient flat surface control');mat.name='505 TRANSIENT '+mode;mat.use_nodes=True;bs=next((n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
   if bs is None:raise ValueError('GRIP505_PRINCIPLED_MISSING')
   if mode=='flat':bs.inputs['Base Color'].default_value=(.42,.22,.12,1);bs.inputs['Roughness'].default_value=.62
   else:
    for link in list(bs.inputs['Normal'].links):mat.node_tree.links.remove(link)
   for ob in objects:
    for i in range(len(ob.data.materials)):ob.data.materials[i]=mat
   camera=loader('nihang_control').diagnostic_camera(bpy,'grip481_axial');scene.camera=camera;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;path=out/f'DIAGNOSTIC-{mode}-axial.png';scene.render.filepath=str(path);bpy.ops.render.render(write_still=True);images.append(dict(mode=mode,file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),scope='Diagnostic surface isolation only, no retained palette/style choice.'))
   bpy.data.objects.remove(camera,do_unlink=True)
   for ob in list(bpy.data.objects):
    if ob.type=='LIGHT' and ob not in lights:bpy.data.objects.remove(ob,do_unlink=True)
   for ob in objects:
    for i,m in enumerate(original[ob.name]):ob.data.materials[i]=m
   bpy.data.materials.remove(mat)
 finally:
  for ob in objects:
   for i,m in enumerate(original[ob.name]):ob.data.materials[i]=m
  scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved
 if geometry_digest(bpy)!=before or any(list(ob.data.materials)!=original[ob.name] for ob in objects):raise ValueError('GRIP505_DIAGNOSTIC_RESTORE')
 (out/'surface505.json').write_text(json.dumps(dict(frame=276,source=ctx['source'],diagnostic=True,geometry_unchanged=True,materials_restored=True,images=images,artistic_acceptance=False,unbound=True),indent=2)+'\n')
 return dict(source=ctx['source'],diagnostic=True,geometry_unchanged=True,materials_restored=True)
