"""Exact534wrist colour continuity. No geometry/pose edits or new skin palette."""
import hashlib,json
import numpy as np
REST='MF361 attached material rest';UV='505 continuous wrist UV';WEIGHT='505 wrist colour weight'
def weights(z):
 t=np.clip(1+np.asarray(z,float)/.025,0,1);return t*t*(3-2*t)
def run(bpy,out,loader):
 from mathutils import Vector
 from mathutils.bvhtree import BVHTree
 from mathutils.geometry import barycentric_transform
 base=loader('nihang_grip_surface505');fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
 if ctx['source']['sha256']!=base.SOURCE:raise ValueError('GRIP505_FINISH_SOURCE')
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='534static skin-sampling source',expected=base.SOURCE,actual=ctx['source']['sha256'],space='source')))
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body,hand,bridge=[bpy.data.objects[n] for n in base.OBJECTS];rig=bpy.data.objects['MF coherent Nihang rig'];w=np.asarray(rig.matrix_world@rig.pose.bones['wrist.L'].head);n=np.asarray(rig.matrix_world@rig.pose.bones[rig.data.bones['wrist.L'].parent.name].head)-w;n/=np.linalg.norm(n);before=base.geometry_digest(bpy);original_material=body.data.materials[0];roles={ob.name:dict(active=ob.data.uv_layers.active.name,render=[a.name for a in ob.data.uv_layers if a.active_render]) for ob in [body,hand,bridge]};uv_hashes={ob.name:{a.name:hashlib.sha256(np.asarray([x.uv[:] for x in a.data],float).tobytes()).hexdigest() for a in ob.data.uv_layers} for ob in [body,hand,bridge]}
 # Qualify the colour intervention: force a genuinely uniform material on the
 # final joined output, rather than assuming input-slot changes reach it.
 flat=bpy.data.materials.new('505 transient forced-flat control');flat.use_nodes=True;bs=flat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.42,.22,.12,1);bs.inputs['Roughness'].default_value=.62;g=bpy.data.node_groups.new('505 temporary final-output flat','GeometryNodeTree');g.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');a=g.nodes.new('NodeGroupInput');z=g.nodes.new('NodeGroupOutput');q=g.nodes.new('GeometryNodeSetMaterial');q.inputs['Material'].default_value=flat;g.links.new(a.outputs['Geometry'],q.inputs['Geometry']);g.links.new(q.outputs['Geometry'],z.inputs['Geometry']);temp=body.modifiers.new('505 transient forced-flat','NODES');temp.node_group=g;saved=(scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath);lights=set(o for o in bpy.data.objects if o.type=='LIGHT');camera=loader('nihang_control').diagnostic_camera(bpy,'grip481_axial');scene.camera=camera;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/'DIAGNOSTIC-forced-flat-axial.png');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(camera,do_unlink=True);body.modifiers.remove(temp);bpy.data.node_groups.remove(g);bpy.data.materials.remove(flat)
 for ob in list(bpy.data.objects):
  if ob.type=='LIGHT' and ob not in lights:bpy.data.objects.remove(ob,do_unlink=True)
 scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved
 disabled=[m for m in body.modifiers if m.name.startswith('504 static welded wrist')];assert len(disabled)==1,'GRIP505_BODY_SOURCE_OWNER';prior=[m.show_viewport for m in disabled]
 try:
  for m in disabled:m.show_viewport=False
  bpy.context.view_layer.update();ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:
   me.calc_loop_triangles();verts=[ev.matrix_world@v.co for v in me.vertices];triangles=[tuple(t.vertices) for t in me.loop_triangles];uvdata=me.uv_layers.active.data;triuv=[[Vector((*uvdata[i].uv,0)) for i in t.loops] for t in me.loop_triangles];attr=me.attributes.get(REST)
   if attr is None or attr.domain!='POINT':raise ValueError('GRIP505_REST_ROLE')
   rest=[Vector(v.vector) for v in attr.data];tree=BVHTree.FromPolygons(verts,triangles,all_triangles=True);results=[]
   for ob in [hand,bridge]:
    points=np.asarray([ob.matrix_world@v.co for v in ob.data.vertices]);ww=np.ones(len(points)) if ob==bridge else weights((points-w)@n);selected=np.flatnonzero(ww>0);mapped=np.zeros((len(points),2));r=np.zeros((len(points),3));distances=[]
    for i in selected:
     loc,no,j,d=tree.find_nearest(Vector(points[i]));
     if j is None or d>.12:raise ValueError('GRIP505_UV_SOURCE_DISTANCE')
     aa,bb,cc=triangles[j];mapped[i]=barycentric_transform(loc,verts[aa],verts[bb],verts[cc],*triuv[j])[:2];r[i]=barycentric_transform(loc,verts[aa],verts[bb],verts[cc],rest[aa],rest[bb],rest[cc]);distances.append(d)
    if not np.isfinite(mapped[selected]).all() or not np.isfinite(r[selected]).all():raise ValueError('GRIP505_FINISH_NONFINITE')
    results.append((ob,ww,mapped,r,distances))
  finally:ev.to_mesh_clear()
 finally:
  for m,v in zip(disabled,prior):m.show_viewport=v
  bpy.context.view_layer.update()
 summaries=[]
 for ob in [body,hand,bridge]:
  old=ob.data.uv_layers.get('UVMap') or ob.data.uv_layers.active;layer=ob.data.uv_layers.new(name=UV);data=np.asarray([a.uv[:] for a in old.data]);layer.data.foreach_set('uv',data.ravel());ob.data.uv_layers.active_index=list(ob.data.uv_layers.keys()).index(roles[ob.name]['active'])
  for a in ob.data.uv_layers:a.active_render=a.name in roles[ob.name]['render']
 for ob,ww,mapped,r,distances in results:
  a=ob.data.attributes.new(WEIGHT,'FLOAT','POINT');a.data.foreach_set('value',ww.astype(np.float32));old=ob.data.attributes.get(REST);old_values=np.asarray([x.vector[:] for x in old.data]) if old else np.zeros((len(ww),3));a=old or ob.data.attributes.new(REST,'FLOAT_VECTOR','POINT');a.data.foreach_set('vector',((1-ww[:,None])*old_values+ww[:,None]*r).ravel());layer=ob.data.uv_layers[UV]
  for loop in ob.data.loops:
   if ww[loop.vertex_index]>0:layer.data[loop.index].uv=mapped[loop.vertex_index]
  ob.data.update();summaries.append(dict(object=ob.name,weighted_vertices=int(np.count_nonzero(ww)),maximum_source_distance=float(max(distances)),palm_weight_zero=bool(np.all(ww[(np.asarray([ob.matrix_world@v.co for v in ob.data.vertices])-w)@n<=-.025]==0))))
 material=original_material.copy();material.name='505 continuous wrist original-pigment blend';nodes=material.node_tree.nodes;links=material.node_tree.links;image=nodes.get('Image Texture')
 if image is None or image.type!='TEX_IMAGE' or image.image is None or image.projection!='FLAT':raise ValueError('GRIP505_PIGMENT_ROLE')
 old_links=[l.to_socket for l in image.outputs['Color'].links];uv=nodes.new('ShaderNodeUVMap');uv.uv_map=UV;mul=nodes.new('ShaderNodeVectorMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=(.23,.23,0);links.new(uv.outputs['UV'],mul.inputs[0]);add=nodes.new('ShaderNodeVectorMath');add.operation='ADD';add.inputs[1].default_value=(.01,.75,0);links.new(mul.outputs[0],add.inputs[0]);new=nodes.new('ShaderNodeTexImage');new.image=image.image;new.interpolation=image.interpolation;new.extension=image.extension;links.new(add.outputs[0],new.inputs['Vector']);weight=nodes.new('ShaderNodeAttribute');weight.attribute_name=WEIGHT;mix=nodes.new('ShaderNodeMixRGB');mix.blend_type='MIX';links.new(weight.outputs['Fac'],mix.inputs[0]);links.new(image.outputs['Color'],mix.inputs[1]);links.new(new.outputs['Color'],mix.inputs[2])
 for socket in old_links:links.new(mix.outputs[0],socket)
 group=bpy.data.node_groups.new('505 local wrist pigment material','GeometryNodeTree');group.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');group.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');a=group.nodes.new('NodeGroupInput');z=group.nodes.new('NodeGroupOutput');attr=group.nodes.new('GeometryNodeInputNamedAttribute');attr.data_type='FLOAT';attr.inputs['Name'].default_value=WEIGHT;cmp=group.nodes.new('ShaderNodeMath');cmp.operation='GREATER_THAN';cmp.inputs[1].default_value=0;group.links.new(base.active_socket(attr,'outputs','Attribute','VALUE'),cmp.inputs[0]);q=group.nodes.new('GeometryNodeSetMaterial');q.inputs['Material'].default_value=material;group.links.new(a.outputs['Geometry'],q.inputs['Geometry']);group.links.new(cmp.outputs[0],q.inputs['Selection']);group.links.new(q.outputs['Geometry'],z.inputs['Geometry']);mod=body.modifiers.new('505 local wrist pigment only','NODES');mod.node_group=group;bpy.context.view_layer.update()
 errors=[]
 for ob in [body,hand,bridge]:
  for name,expected in uv_hashes[ob.name].items():
   actual=hashlib.sha256(np.asarray([x.uv[:] for x in ob.data.uv_layers[name].data],float).tobytes()).hexdigest()
   if actual!=expected:errors.append(ob.name+':'+name)
 if errors or base.geometry_digest(bpy)!=before:raise ValueError('GRIP505_FINISH_PROTECTION '+str(errors))
 report=dict(frame=276,source=ctx['source'],geometry_unchanged=True,original_uvs_unchanged=True,original_body_material_unchanged=body.data.materials[0]==original_material,unbound=True,artistic_acceptance=False,changes=summaries,method='Original skin image, separate native-forearm sample UV and colour blend; no interpolation across UV islands. Local MF361rest transfer; protected palm weight0.')
 (out/'surface505.json').write_text(json.dumps(report,indent=2)+'\n')
 for label,view in [('axial','grip481_axial'),('palmar','grip481_palmar'),('thumb','grip482_thumb_over'),('dorsal','grip481_dorsal')]:
  cam=loader('nihang_control').diagnostic_camera(bpy,view);scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/f'INTERNAL-{label}.png');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
  for ob in list(bpy.data.objects):
   if ob.type=='LIGHT' and ob not in lights:bpy.data.objects.remove(ob,do_unlink=True)
 scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved
 return report
