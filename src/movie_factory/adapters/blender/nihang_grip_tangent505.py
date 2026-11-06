"""Explicit endpoint-matched wrist normals; all positions and materials frozen."""
import hashlib,json
from pathlib import Path
import numpy as np
DATA='.runtime/factory-native/grip504-c534-gripTarget/weld504-inputs.npz'
DATA_SHA='afe7ac2711bf32eb5de23b65cfc183eb66b72ef27515ea310b71c2585052f535'
ATTR='505 premerge tangent reference'
def normalized(a):
 a=np.asarray(a,float);length=np.linalg.norm(a,axis=1)
 if not np.isfinite(a).all() or min(length)<1e-8:raise ValueError('GRIP505_TANGENT_DEGENERATE')
 return a/length[:,None]
def reference_field(z,angular):
 t=np.arange(128)/128;w=z['wrist'];axis=z['axis']
 def resample(p,v):
  a=angular(p,w,axis);p=np.r_[p,p[:1]];v=np.r_[v,v[:1]];return np.column_stack([np.interp(t,a,p[:,j]) for j in range(3)]),np.column_stack([np.interp(t,a,v[:,j]) for j in range(3)])
 p0,n0=resample(z['body'],z['body_normals']);p1,n1=resample(z['hand'],z['hand_normals']);p=[z['body']];norm=[normalized(z['body_normals'])]
 for q in [.25,.5,.75]:p.append((1-q)*p0+q*p1);norm.append(normalized((1-q)*n0+q*n1))
 p.append(z['hand']);norm.append(normalized(z['hand_normals']));return np.concatenate(p),np.concatenate(norm)
def run(bpy,out,loader,*,source=None,data=None):
 base=loader('nihang_grip_surface505');weld=loader('nihang_grip_weld504');fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
 if ctx['source']['sha256']!=(source or base.SOURCE):raise ValueError('GRIP505_TANGENT_SOURCE')
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='534static tangent source',expected=source or base.SOURCE,actual=ctx['source']['sha256'],space='source')))
 root=Path(__file__).resolve().parents[4];path=Path(data) if data is not None else root/DATA
 if data is None and hashlib.sha256(path.read_bytes()).hexdigest()!=DATA_SHA:raise ValueError('GRIP505_TANGENT_REFERENCE')
 z=np.load(path,allow_pickle=False);expected,target=reference_field(z,weld.angular_parameters);w=z['wrist'];axis=z['axis'];scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body,hand,bridge=[bpy.data.objects[n] for n in base.OBJECTS];before=base.geometry_digest(bpy);M=np.asarray(body.matrix_world);scale=float(np.linalg.norm(M[:3,0]));wl=(np.linalg.inv(M)@np.r_[w,1.])[:3];nl=M[:3,:3].T@axis;nl/=np.linalg.norm(nl)
 actual=np.asarray([bridge.matrix_world@v.co for v in bridge.data.vertices]);alignment=float(np.max(np.abs(actual-expected)))
 if alignment>1e-6:raise ValueError('GRIP505_TANGENT_VERTEX_ORDER')
 def sample():
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:return np.asarray([ev.matrix_world@v.co for v in me.vertices]),np.asarray([l.vertex_index for l in me.loops]),np.asarray([v.vector[:] for v in me.corner_normals])
  finally:ev.to_mesh_clear()
 p,loops,normals=sample()
 for ob,world_normals in [(hand,normalized(np.asarray([v.normal[:] for v in hand.data.vertices])@np.linalg.inv(np.asarray(hand.matrix_world)[:3,:3]))),(bridge,target)]:
  if ob.data.attributes.get(ATTR):raise ValueError('GRIP505_TANGENT_ATTRIBUTE_EXISTS')
  a=ob.data.attributes.new(ATTR,'FLOAT_VECTOR','POINT');a.data.foreach_set('vector',normalized(world_normals@M[:3,:3]).ravel());ob.data.update()
 def group(name):
  g=bpy.data.node_groups.new(name,'GeometryNodeTree');g.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');return g,g.nodes.new('NodeGroupInput'),g.nodes.new('NodeGroupOutput')
 capture,inp,output=group('505 body premerge normal reference');no=capture.nodes.new('GeometryNodeInputNormal');store=capture.nodes.new('GeometryNodeStoreNamedAttribute');store.data_type='FLOAT_VECTOR';store.domain='POINT';store.inputs['Name'].default_value=ATTR;capture.links.new(inp.outputs['Geometry'],store.inputs['Geometry']);capture.links.new(no.outputs['Normal'],base.active_socket(store,'inputs','Value','VECTOR'));capture.links.new(store.outputs['Geometry'],output.inputs['Geometry']);idx=next(i for i,m in enumerate(body.modifiers) if m.name.startswith('504 static welded wrist'));mod=body.modifiers.new('505 premerge reference capture','NODES');mod.node_group=capture
 with bpy.context.temp_override(object=body,active_object=body,selected_objects=[body],selected_editable_objects=[body]):bpy.ops.object.modifier_move_to_index(modifier=mod.name,index=idx)
 g,inp,output=group('505 endpoint matched tangent normals');nodes=g.nodes;links=g.links;pos=nodes.new('GeometryNodeInputPosition');sub=nodes.new('ShaderNodeVectorMath');sub.operation='SUBTRACT';sub.inputs[1].default_value=wl;links.new(pos.outputs['Position'],sub.inputs[0]);dot=nodes.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=nl;links.new(sub.outputs['Vector'],dot.inputs[0]);length=nodes.new('ShaderNodeVectorMath');length.operation='LENGTH';links.new(sub.outputs['Vector'],length.inputs[0]);inside=nodes.new('ShaderNodeMath');inside.operation='LESS_THAN';inside.inputs[1].default_value=.08/scale;links.new(length.outputs['Value'],inside.inputs[0]);factors=[inside.outputs[0]]
 for lo,hi,a,b in [(-.025,0.,0.,1.),(.02,.05,1.,0.)]:
  q=nodes.new('ShaderNodeMapRange');q.clamp=True;q.interpolation_type='SMOOTHERSTEP';q.inputs['From Min'].default_value=lo/scale;q.inputs['From Max'].default_value=hi/scale;q.inputs['To Min'].default_value=a;q.inputs['To Max'].default_value=b;links.new(dot.outputs['Value'],q.inputs['Value']);factors.append(q.outputs['Result'])
 weight=factors[0]
 for f in factors[1:]:
  q=nodes.new('ShaderNodeMath');q.operation='MULTIPLY';links.new(weight,q.inputs[0]);links.new(f,q.inputs[1]);weight=q.outputs[0]
 inv=nodes.new('ShaderNodeMath');inv.operation='SUBTRACT';inv.inputs[0].default_value=1.;links.new(weight,inv.inputs[1]);normal=nodes.new('GeometryNodeInputNormal');ref=nodes.new('GeometryNodeInputNamedAttribute');ref.data_type='FLOAT_VECTOR';ref.inputs['Name'].default_value=ATTR;parts=[]
 for vector,factor in [(normal.outputs['Normal'],inv.outputs[0]),(base.active_socket(ref,'outputs','Attribute','VECTOR'),weight)]:
  q=nodes.new('ShaderNodeVectorMath');q.operation='SCALE';links.new(vector,q.inputs[0]);links.new(factor,q.inputs[3]);parts.append(q.outputs[0])
 add=nodes.new('ShaderNodeVectorMath');add.operation='ADD';links.new(parts[0],add.inputs[0]);links.new(parts[1],add.inputs[1]);normalize=nodes.new('ShaderNodeVectorMath');normalize.operation='NORMALIZE';links.new(add.outputs[0],normalize.inputs[0]);setter=nodes.new('GeometryNodeSetMeshNormal');setter.mode='FREE';setter.domain='CORNER';links.new(inp.outputs['Geometry'],next(q for q in setter.inputs if q.type=='GEOMETRY'));links.new(normalize.outputs[0],next(q for q in setter.inputs if q.type=='VECTOR' and q.enabled and not q.hide));links.new(next(q for q in setter.outputs if q.type=='GEOMETRY'),output.inputs['Geometry']);mod=body.modifiers.new('505 explicit tangent continuity','NODES');mod.node_group=g;bpy.context.view_layer.update();after,aloops,anormals=sample()
 if p.shape!=after.shape or not np.array_equal(loops,aloops):raise ValueError('GRIP505_TANGENT_TOPOLOGY')
 d=p-w;outside=(np.linalg.norm(d,axis=1)>.1)|(d@axis<-.035)|(d@axis>.075);delta=np.linalg.norm(anormals-normals,axis=1);outside_error=float(np.max(delta[outside[loops]]));position_error=float(np.max(abs(after-p)));report=dict(frame=276,source=ctx['source'],geometry_unchanged=base.geometry_digest(bpy)==before,position_error=position_error,outside_normal_error=outside_error,maximum_normal_change=float(delta.max()),reference_vertex_alignment=alignment,material_unchanged=True,unbound=True,artistic_acceptance=False,method='Endpoint-matched source body/hand normals, angular bridge interpolation, no geometry/shader edits.')
 (out/'surface505.json').write_text(json.dumps(report,indent=2)+'\n')
 if position_error>1e-7 or outside_error>1e-5 or not report['geometry_unchanged'] or delta.max()<1e-6:raise ValueError('GRIP505_TANGENT_PROTECTION')
 saved=(scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath);lights=set(o for o in bpy.data.objects if o.type=='LIGHT')
 for label,view in [('axial','grip481_axial'),('palmar','grip481_palmar'),('thumb','grip482_thumb_over'),('dorsal','grip481_dorsal')]:
  cam=loader('nihang_control').diagnostic_camera(bpy,view);scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/f'INTERNAL-{label}.png');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
  for ob in list(bpy.data.objects):
   if ob.type=='LIGHT' and ob not in lights:bpy.data.objects.remove(ob,do_unlink=True)
 scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved;return report
