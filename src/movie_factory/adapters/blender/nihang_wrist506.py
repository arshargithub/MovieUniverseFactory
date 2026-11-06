"""Closed exact542static wrist diagnostic; no runtime code or pose alterations."""
import hashlib,json
from pathlib import Path
import numpy as np
SOURCE='85839540cba8f2a38cbe3748f0b9725f46321daa9ad7f2e20b2322244728df70'
DATA='.runtime/factory-native/grip504-c534-gripTarget/weld504-inputs.npz'
DATA_SHA='afe7ac2711bf32eb5de23b65cfc183eb66b72ef27515ea310b71c2585052f535'

def export_mesh(ob):
 p=np.asarray([ob.matrix_world@v.co for v in ob.data.vertices],float)
 edges=np.asarray([e.vertices[:] for e in ob.data.edges],int)
 return p,edges

def render_views(bpy,out,loader,prefix,views=('palmar','dorsal','axial')):
 scene=bpy.context.scene;saved=(scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath,scene.eevee.taa_render_samples);lights={o for o in bpy.data.objects if o.type=='LIGHT'}
 names=dict(palmar='grip481_palmar',dorsal='grip481_dorsal',axial='grip481_axial',thumb='grip482_thumb_over')
 try:
  for label in views:
   cam=loader('nihang_control').diagnostic_camera(bpy,names[label]);scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.eevee.taa_render_samples=32;scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/f'{prefix}-{label}.png');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
   for o in list(bpy.data.objects):
    if o.type=='LIGHT' and o not in lights:bpy.data.objects.remove(o,do_unlink=True)
 finally:scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath,scene.eevee.taa_render_samples=saved

def flat_override(bpy,body):
 mat=bpy.data.materials.new('506 TRANSIENT untextured clay');mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.4,.4,.4,1);bs.inputs['Roughness'].default_value=.8
 g=bpy.data.node_groups.new('506 TRANSIENT final material control','GeometryNodeTree');g.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');a=g.nodes.new('NodeGroupInput');z=g.nodes.new('NodeGroupOutput');q=g.nodes.new('GeometryNodeSetMaterial');q.inputs['Material'].default_value=mat;g.links.new(a.outputs['Geometry'],q.inputs['Geometry']);g.links.new(q.outputs['Geometry'],z.inputs['Geometry']);mod=body.modifiers.new('506 TRANSIENT final material','NODES');mod.node_group=g;return mod,g,mat

def diagnostic(bpy,out,loader):
 base=loader('nihang_grip_surface505');fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
 if ctx['source']['sha256']!=SOURCE:raise ValueError('WRIST506_EXACT_SOURCE')
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='542static wrist diagnostic',expected=SOURCE,actual=ctx['source']['sha256'],space='source')))
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();before=base.geometry_digest(bpy);body,hand,bridge=[bpy.data.objects[n] for n in base.OBJECTS];root=Path(__file__).resolve().parents[4];path=root/DATA
 if hashlib.sha256(path.read_bytes()).hexdigest()!=DATA_SHA:raise ValueError('WRIST506_REFERENCE_HASH')
 z=np.load(path,allow_pickle=False);w=z['wrist'];axis=z['axis'];p,edges=export_mesh(hand);bp,be=export_mesh(bridge);np.savez(out/'wrist506-source.npz',points=p,edges=edges,bridge=bp,bridge_edges=be,wrist=w,axis=axis,matrix=np.asarray(hand.matrix_world))
 a=(p-w)@axis;rad=np.linalg.norm(p-w-np.outer(a,axis),axis=1);sections=[]
 for lo,hi in [(-.14,-.10),(-.10,-.07),(-.07,-.04),(-.04,-.02),(-.02,0),(0,.02)]:
  selected=(a>=lo)&(a<hi);sections.append(dict(axial_m=[lo,hi],count=int(selected.sum()),radial_quantiles_m=np.quantile(rad[selected],[0,.1,.5,.9,1]).tolist() if selected.any() else []))
 originals=[(m,m.show_viewport,m.show_render) for m in body.modifiers if m.name=='505 explicit tangent continuity'];assert len(originals)==1
 temp=flat_override(bpy,body)
 try:
  render_views(bpy,out,loader,'DIAGNOSTIC-flat')
  for m,_,_ in originals:m.show_viewport=False;m.show_render=False
  bpy.context.view_layer.update();render_views(bpy,out,loader,'DIAGNOSTIC-computed')
 finally:
  for m,v,r in originals:m.show_viewport=v;m.show_render=r
  body.modifiers.remove(temp[0]);bpy.data.node_groups.remove(temp[1]);bpy.data.materials.remove(temp[2]);bpy.context.view_layer.update()
 if before!=base.geometry_digest(bpy):raise ValueError('WRIST506_DIAGNOSTIC_GEOMETRY_DRIFT')
 report=dict(frame=276,source=ctx['source'],diagnostic=True,geometry_unchanged=True,materials_restored=True,normal_modifier_restored=all(m.show_viewport==v and m.show_render==r for m,v,r in originals),sections=sections,hand_bounds=(p.max(0)-p.min(0)).tolist(),axial_range_m=[float(a.min()),float(a.max())],unbound=True,artistic_acceptance=False,images='Flat removes original colour/bump; computed additionally disables542explicit normal field. Same camera/light. Six actual transient controls; original native state restored.')
 (out/'wrist506.json').write_text(json.dumps(report,indent=2)+'\n');return report
