"""Static534surface controls. No mesh, pose or retained shader changes."""
import hashlib,json
from pathlib import Path
import numpy as np
SOURCE='d2af68bc28c6fc2ba9e6cac5eb8973762cc96eb61b7830bb24b0f1701cd03dd3'
OBJECTS=('MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input')
def active_socket(node,direction,name,kind):
    sockets=getattr(node,direction)
    found=[q for q in sockets if q.name==name and q.type==kind and q.enabled and not q.hide]
    if len(found)!=1:raise ValueError('GRIP505_SOCKET_ROLE '+str((node.bl_idname,direction,name,kind,[(q.name,q.type,q.enabled,q.hide) for q in sockets])))
    return found[0]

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

def smooth(bpy,out,loader,*,blur=False):
 """Local shade flags only. Exact positions, materials, outside normals frozen."""
 fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
 if ctx['source']['sha256']!=SOURCE:raise ValueError('GRIP505_STATIC_SOURCE')
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='Exact534static surface source',expected=SOURCE,actual=ctx['source']['sha256'],space='source')))
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body=bpy.data.objects[OBJECTS[0]];rig=bpy.data.objects['MF coherent Nihang rig'];w=np.asarray(rig.matrix_world@rig.pose.bones['wrist.L'].head);n=np.asarray(rig.matrix_world@rig.pose.bones[rig.data.bones['wrist.L'].parent.name].head)-w;n/=np.linalg.norm(n);before=geometry_digest(bpy)
 def sample():
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:
   points=np.asarray([ev.matrix_world@v.co for v in me.vertices]);loops=np.asarray([l.vertex_index for l in me.loops]);normals=np.asarray([v.vector[:] for v in me.corner_normals]);centres=np.asarray([ev.matrix_world@f.center for f in me.polygons]);d=centres-w;local=(d@n>-.015)&(d@n<.06)&(np.linalg.norm(d,axis=1)<.085);smooth=np.asarray([f.use_smooth for f in me.polygons]);return points,loops,normals,dict(local_faces=int(local.sum()),local_flat=int((local&~smooth).sum()),custom_normals=me.has_custom_normals)
  finally:ev.to_mesh_clear()
 points,loops,normals,flags=sample();M=np.asarray(body.matrix_world);wl=(np.linalg.inv(M)@np.r_[w,1.])[:3];nl=M[:3,:3].T@n;nl/=np.linalg.norm(nl)
 group=bpy.data.node_groups.new('505 local wrist shade continuity','GeometryNodeTree');group.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');group.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');nodes=group.nodes;links=group.links;inp=nodes.new('NodeGroupInput');output=nodes.new('NodeGroupOutput');pos=nodes.new('GeometryNodeInputPosition');sub=nodes.new('ShaderNodeVectorMath');sub.operation='SUBTRACT';sub.inputs[1].default_value=wl;links.new(pos.outputs['Position'],sub.inputs[0]);dot=nodes.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=nl;links.new(sub.outputs['Vector'],dot.inputs[0]);dist=nodes.new('ShaderNodeVectorMath');dist.operation='LENGTH';links.new(sub.outputs['Vector'],dist.inputs[0]);limits=[]
 scale=float(np.linalg.norm(M[:3,0]))
 for socket,op,value in [(dot.outputs['Value'],'GREATER_THAN',-.008/scale),(dot.outputs['Value'],'LESS_THAN',.05/scale),(dist.outputs['Value'],'LESS_THAN',.08/scale)]:
  q=nodes.new('ShaderNodeMath');q.operation=op;q.inputs[1].default_value=value;links.new(socket,q.inputs[0]);limits.append(q.outputs[0])
 selection=limits[0]
 for other in limits[1:]:
  q=nodes.new('FunctionNodeBooleanMath');q.operation='AND';links.new(selection,q.inputs[0]);links.new(other,q.inputs[1]);selection=q.outputs[0]
 geo=inp.outputs['Geometry']
 for domain in ['FACE','EDGE']:
  q=nodes.new('GeometryNodeSetShadeSmooth');q.domain=domain;q.inputs['Shade Smooth'].default_value=True;links.new(geo,next(x for x in q.inputs if x.type=='GEOMETRY'));links.new(selection,q.inputs['Selection']);geo=next(x for x in q.outputs if x.type=='GEOMETRY')
 if blur:
  # Free corner normals are static here. Smooth only inside the bounded wrist;
  # use original corner normals everywhere else and verify outside equality.
  normal=nodes.new('GeometryNodeInputNormal');average=nodes.new('GeometryNodeBlurAttribute');average.data_type='FLOAT_VECTOR';average.inputs['Iterations'].default_value=6;links.new(normal.outputs['Normal'],active_socket(average,'inputs','Value','VECTOR'));links.new(selection,average.inputs['Weight'])
  point_domain=nodes.new('GeometryNodeFieldOnDomain');point_domain.data_type='FLOAT_VECTOR';point_domain.domain='POINT';links.new(active_socket(average,'outputs','Value','VECTOR'),active_socket(point_domain,'inputs','Value','VECTOR'))
  shifted=nodes.new('ShaderNodeMath');shifted.operation='SUBTRACT';shifted.inputs[1].default_value=.018/scale;links.new(dot.outputs['Value'],shifted.inputs[0]);absolute=nodes.new('ShaderNodeMath');absolute.operation='ABSOLUTE';links.new(shifted.outputs[0],absolute.inputs[0]);weight=nodes.new('ShaderNodeMapRange');weight.clamp=True;weight.interpolation_type='SMOOTHERSTEP';weight.inputs['From Min'].default_value=0.;weight.inputs['From Max'].default_value=.026/scale;weight.inputs['To Min'].default_value=1.;weight.inputs['To Max'].default_value=0.;links.new(absolute.outputs[0],weight.inputs['Value']);limited=nodes.new('ShaderNodeMath');limited.operation='MULTIPLY';links.new(weight.outputs['Result'],limited.inputs[0]);links.new(selection,limited.inputs[1]);inv=nodes.new('ShaderNodeMath');inv.operation='SUBTRACT';inv.inputs[0].default_value=1.;links.new(limited.outputs[0],inv.inputs[1]);parts=[]
  for vector,factor in [(normal.outputs['Normal'],inv.outputs[0]),(active_socket(point_domain,'outputs','Value','VECTOR'),limited.outputs[0])]:
   q=nodes.new('ShaderNodeVectorMath');q.operation='SCALE';links.new(vector,q.inputs[0]);links.new(factor,q.inputs[3]);parts.append(q.outputs['Vector'])
  add=nodes.new('ShaderNodeVectorMath');add.operation='ADD';links.new(parts[0],add.inputs[0]);links.new(parts[1],add.inputs[1]);normalize=nodes.new('ShaderNodeVectorMath');normalize.operation='NORMALIZE';links.new(add.outputs['Vector'],normalize.inputs[0]);setter=nodes.new('GeometryNodeSetMeshNormal');setter.mode='FREE';setter.domain='CORNER';links.new(geo,next(x for x in setter.inputs if x.type=='GEOMETRY'));vectors=[x for x in setter.inputs if x.type=='VECTOR' and not x.hide];assert len(vectors)==1,'GRIP505_NORMAL_SOCKET';links.new(normalize.outputs['Vector'],vectors[0]);geo=next(x for x in setter.outputs if x.type=='GEOMETRY')
 proof=nodes.new('GeometryNodeStoreNamedAttribute');proof.data_type='FLOAT';proof.domain='POINT';proof.inputs['Name'].default_value='505 support proof';links.new(geo,proof.inputs['Geometry']);links.new(selection,active_socket(proof,'inputs','Value','VALUE'));links.new(proof.outputs['Geometry'],output.inputs['Geometry']);mod=body.modifiers.new('505 local wrist shading only','NODES');mod.node_group=group;bpy.context.view_layer.update()
 ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
 try:
  mask=np.asarray([v.value for v in me.attributes['505 support proof'].data]);dp=points-w;expected=(dp@n>-.008)&(dp@n<.05)&(np.linalg.norm(dp,axis=1)<.08);mismatch=int(np.count_nonzero((mask>.5)!=expected));coverage=dict(points=int(len(mask)),selected=int(np.count_nonzero(mask>.5)),python_expected=int(expected.sum()),mismatch=mismatch,mask_min=float(mask.min()),mask_max=float(mask.max()),active_socket=dict(name=active_socket(proof,'inputs','Value','VALUE').name,type=active_socket(proof,'inputs','Value','VALUE').type))
  (out/'coverage505.json').write_text(json.dumps(coverage,indent=2)+'\n')
 finally:ev.to_mesh_clear()
 if coverage['selected']==0 or mismatch:raise ValueError('GRIP505_SUPPORT_FIELD '+str(coverage))
 nodes.remove(proof);links.new(geo,output.inputs['Geometry']);bpy.context.view_layer.update();after,aloops,anormals,aflags=sample()
 if points.shape!=after.shape or not np.array_equal(loops,aloops):raise ValueError('GRIP505_TOPOLOGY_CHANGED')
 d=points-w;outside=(np.linalg.norm(d,axis=1)>.10)|(d@n<-.035)|(d@n>.075);outside_error=float(np.max(np.linalg.norm(anormals-normals,axis=1)[outside[loops]]));position_error=float(np.max(np.abs(after-points)))
 normal_delta=float(np.max(np.linalg.norm(anormals-normals,axis=1)));report=dict(frame=276,source=ctx['source'],normal_domain='POINT' if blur else None,maximum_normal_change=normal_delta,before_flags=flags,after_flags=aflags,position_error=position_error,outside_normal_error=outside_error,geometry_unchanged=geometry_digest(bpy)==before,material_unchanged=True,unbound=True,artistic_acceptance=False,coverage=coverage,method='Local six-iteration blended free corner normals with active typed sockets and evaluated mask verification, exact positions/materials retained.' if blur else 'Local FACE/EDGE shade-smooth flags, no custom normal vectors or geometry editing.')
 (out/'surface505.json').write_text(json.dumps(report,indent=2)+'\n')
 if (blur and normal_delta<1e-6) or position_error>1e-7 or outside_error>1e-5 or not report['geometry_unchanged']:raise ValueError('GRIP505_SMOOTH_PROTECTION')
 saved=(scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath);lights=set(o for o in bpy.data.objects if o.type=='LIGHT')
 for label,view in [('axial','grip481_axial'),('palmar','grip481_palmar'),('thumb','grip482_thumb_over'),('dorsal','grip481_dorsal')]:
  cam=loader('nihang_control').diagnostic_camera(bpy,view);scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/f'INTERNAL-{label}.png');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
  for ob in list(bpy.data.objects):
   if ob.type=='LIGHT' and ob not in lights:bpy.data.objects.remove(ob,do_unlink=True)
 scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved
 return report

def ownership(bpy,out,loader):
 """Force emitted ownership/support colours on exact534; restore every edit."""
 from mathutils import Vector
 fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
 if ctx['source']['sha256']!=SOURCE:raise ValueError('GRIP505_STATIC_SOURCE')
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='534ownership diagnostic',expected=SOURCE,actual=ctx['source']['sha256'],space='source')))
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();objects=[bpy.data.objects[n] for n in OBJECTS];body=objects[0];rig=bpy.data.objects['MF coherent Nihang rig'];w=np.asarray(rig.matrix_world@rig.pose.bones['wrist.L'].head);n=np.asarray(rig.matrix_world@rig.pose.bones[rig.data.bones['wrist.L'].parent.name].head)-w;n/=np.linalg.norm(n);before=geometry_digest(bpy);near=[]
 for ob in bpy.data.objects:
  if ob.type!='MESH':continue
  corners=np.asarray([ob.matrix_world@Vector(c) for c in ob.bound_box]);gap=np.maximum(0,np.maximum(corners.min(0)-w,w-corners.max(0)))
  if np.linalg.norm(gap)<.1:near.append(dict(name=ob.name,hide_render=ob.hide_render,visible=ob.visible_get(),materials=[m.name if m else None for m in ob.data.materials]))
 M=np.asarray(body.matrix_world);wl=(np.linalg.inv(M)@np.r_[w,1.])[:3];nl=M[:3,:3].T@n;nl/=np.linalg.norm(nl);scale=float(np.linalg.norm(M[:3,0]));saved=(scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath);lights=set(o for o in bpy.data.objects if o.type=='LIGHT');owner='505 diagnostic owner';support='505 diagnostic support';added=[];images=[]
 group=bpy.data.node_groups.new('505 diagnostic rendered ownership','GeometryNodeTree');group.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');group.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');nodes=group.nodes;links=group.links;inp=nodes.new('NodeGroupInput');outnode=nodes.new('NodeGroupOutput');pos=nodes.new('GeometryNodeInputPosition');sub=nodes.new('ShaderNodeVectorMath');sub.operation='SUBTRACT';sub.inputs[1].default_value=wl;links.new(pos.outputs['Position'],sub.inputs[0]);dot=nodes.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=nl;links.new(sub.outputs['Vector'],dot.inputs[0]);dist=nodes.new('ShaderNodeVectorMath');dist.operation='LENGTH';links.new(sub.outputs['Vector'],dist.inputs[0]);checks=[]
 for socket,op,value in [(dot.outputs['Value'],'GREATER_THAN',-.008/scale),(dot.outputs['Value'],'LESS_THAN',.05/scale),(dist.outputs['Value'],'LESS_THAN',.08/scale)]:
  q=nodes.new('ShaderNodeMath');q.operation=op;q.inputs[1].default_value=value;links.new(socket,q.inputs[0]);checks.append(q.outputs[0])
 selected=checks[0]
 for q in checks[1:]:
  a=nodes.new('FunctionNodeBooleanMath');a.operation='AND';links.new(selected,a.inputs[0]);links.new(q,a.inputs[1]);selected=a.outputs[0]
 store=nodes.new('GeometryNodeStoreNamedAttribute');store.data_type='FLOAT';store.domain='POINT';store.inputs['Name'].default_value=support;links.new(inp.outputs['Geometry'],store.inputs['Geometry']);links.new(selected,active_socket(store,'inputs','Value','VALUE'));setmat=nodes.new('GeometryNodeSetMaterial');links.new(store.outputs['Geometry'],setmat.inputs['Geometry']);links.new(setmat.outputs['Geometry'],outnode.inputs['Geometry']);mod=body.modifiers.new('505 transient ownership override','NODES');mod.node_group=group;materials=[]
 try:
  for i,ob in enumerate(objects):
   if ob.data.attributes.get(owner):raise ValueError('GRIP505_DIAGNOSTIC_ATTRIBUTE_EXISTS')
   a=ob.data.attributes.new(owner,'FLOAT','POINT');a.data.foreach_set('value',np.full(len(ob.data.vertices),i,dtype=np.float32));added.append((ob,a));ob.data.update()
  for mode,name in [('owner',owner),('support',support)]:
   mat=bpy.data.materials.new('505 TRANSIENT '+mode);materials.append(mat);mat.use_nodes=True;mn=mat.node_tree.nodes;ml=mat.node_tree.links;mn.clear();attr=mn.new('ShaderNodeAttribute');attr.attribute_name=name;divide=mn.new('ShaderNodeMath');divide.operation='DIVIDE';divide.inputs[1].default_value=2. if mode=='owner' else 1.;ml.new(attr.outputs['Fac'],divide.inputs[0]);ramp=mn.new('ShaderNodeValToRGB');ramp.color_ramp.interpolation='CONSTANT';ramp.color_ramp.elements[0].color=(1.,0.,0.,1.);ramp.color_ramp.elements[1].color=(0.,0.,1.,1.) if mode=='owner' else (0.,1.,0.,1.);ramp.color_ramp.elements[1].position=1. if mode=='owner' else .5
   if mode=='owner':ramp.color_ramp.elements.new(.5).color=(0.,1.,0.,1.)
   ml.new(divide.outputs[0],ramp.inputs['Fac']);em=mn.new('ShaderNodeEmission');em.inputs['Strength'].default_value=.7;ml.new(ramp.outputs['Color'],em.inputs['Color']);output=mn.new('ShaderNodeOutputMaterial');ml.new(em.outputs[0],output.inputs['Surface']);setmat.inputs['Material'].default_value=mat;bpy.context.view_layer.update();camera=loader('nihang_control').diagnostic_camera(bpy,'grip481_axial');scene.camera=camera;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;path=out/f'DIAGNOSTIC-{mode}-axial.png';scene.render.filepath=str(path);bpy.ops.render.render(write_still=True);images.append(dict(mode=mode,file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest()));bpy.data.objects.remove(camera,do_unlink=True)
   for ob in list(bpy.data.objects):
    if ob.type=='LIGHT' and ob not in lights:bpy.data.objects.remove(ob,do_unlink=True)
 finally:
  body.modifiers.remove(mod)
  for ob,a in added:ob.data.attributes.remove(a)
  for mat in materials:bpy.data.materials.remove(mat)
  bpy.data.node_groups.remove(group);scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved
 unchanged=geometry_digest(bpy)==before
 if not unchanged:raise ValueError('GRIP505_OWNER_RESTORE')
 (out/'surface505.json').write_text(json.dumps(dict(frame=276,source=ctx['source'],diagnostic=True,geometry_unchanged=unchanged,materials_restored=True,images=images,near_objects=near,legend=dict(owner='red native body, green source fist, blue wrist bridge; other skin means another object/override',support='green prior correction support, red outside support'),artistic_acceptance=False,unbound=True),indent=2)+'\n');return dict(geometry_unchanged=unchanged,diagnostic=True)
