"""Closed, CC0 scan-derived static fist target. No animation binding or scripts."""
import hashlib,math
from pathlib import Path
import numpy as np
SOURCE='e66b9767e61132291e37fa83f8052ca840caf23565262217af837033f342dea0'
ASSET='.runtime/assets/grip502-smithsonian/right-hand.obj'
ASSET_SHA='28675dcd6b20bbb5ddf1c950078e2d7497422505e176289f79747c5a52959c91'
def parse_obj(text):
 vertices=[];faces=[]
 for l in text.splitlines():
  if l.startswith('v '):vertices.append(tuple(float(x) for x in l.split()[1:4]))
  elif l.startswith('f '):faces.append(tuple(int(x.split('/')[0])-1 for x in l.split()[1:]))
 p=np.asarray(vertices,float)
 if p.ndim!=2 or p.shape[1]!=3 or len(p)>100000 or not np.isfinite(p).all() or any(len(f)!=3 or min(f)<0 or max(f)>=len(p) for f in faces):raise ValueError('GRIP502_OBJ_DATA')
 return p,faces

def frame(source_axis,source_wrist,source_point,target_wrist,target_point):
 a=np.asarray(source_axis,float);a/=np.linalg.norm(a);ws=np.asarray(source_wrist,float);cs=np.asarray(source_point,float).copy();cs+=a*((ws-cs)@a);rs=ws-cs;ls=np.linalg.norm(rs);rs/=ls
 wt=np.asarray(target_wrist,float);ct=np.asarray(target_point,float).copy();ct[2]=wt[2];rt=wt-ct;lt=np.linalg.norm(rt);rt/=lt;az=np.array([0.,0.,1.]);A=np.column_stack([rt,-np.cross(az,rt),az])@np.column_stack([rs,np.cross(a,rs),a]).T
 if abs(np.linalg.det(A)+1)>1e-5 or not 40<ls<200 or not .03<lt<.2:raise ValueError('GRIP502_DONOR_FRAME')
 return A,lt/ls,cs,ct

def run(bpy,out,loader,*,calibrated=False,wristmask=False,wristfit=False,cleanmask=False,posedcut=False,filmfinish=False,nativeuv=False,radial=False,interface_id=False,probe_only=False,exacttrim=False,render_operand=False,join_wrist=False,weld_wrist=False):
 from mathutils import Vector
 h=loader('nihang_grip_fk482');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,h.__file__)
 if ctx['source']['sha256']!=SOURCE:raise ValueError('GRIP502_DONOR_NATIVE_SOURCE')
 root=Path(__file__).resolve().parents[4];asset=root/ASSET
 if hashlib.sha256(asset.read_bytes()).hexdigest()!=ASSET_SHA:raise ValueError('GRIP502_DONOR_ASSET')
 P,F=parse_obj(asset.read_text());
 if len(P)!=75002 or len(F)!=150000:raise ValueError('GRIP502_DONOR_COUNTS')
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();rig=bpy.data.objects['MF coherent Nihang rig'];body=bpy.data.objects['MF coherent Nihang body'];bones={n:np.array(b.matrix) for n,b in rig.pose.bones.items()};w=np.array(rig.matrix_world@rig.pose.bones['wrist.L'].head)
 shaft=bpy.data.objects['leader spear shaft'];ob=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh()
 try:points=np.array([list(ob.matrix_world@v.co) for v in me.vertices])
 finally:ob.to_mesh_clear()
 centre=points.mean(0);a=np.array([-.40244935787,.83947924645,.36511519981]);source_point=np.array([81.95153826465,146.15233453589,-717.40457361575]);source_wrist=np.mean(P[P[:,0]<np.quantile(P[:,0],.045)],axis=0)
 if calibrated:
  # Actual visible caps from509, not a global primitive/hand-surface guess.
  a=np.array([.804087230067318,.5364626163838423,-.2562256577028746]);source_point=np.array([41.00498563855826,141.8303876717509,-723.4681637672743])
 A,scale,cs,ct=frame(a,source_wrist,source_point,w,centre)
 if calibrated:
  scale=.0009;ct=centre.copy();ct[2]=float(np.mean([(rig.matrix_world@rig.pose.bones[f'finger{i}-1.L'].head).z for i in range(2,6)]))
 V=(P-cs)@A.T*scale+ct
 wrist_report=None
 if wristfit:
  # Separate orientation landmark from anatomical cut-cap attachment.
  cap=(np.array([-47.79553956198,178.89802184820,-746.47466731928])-cs)@A.T*scale+ct
  normal=A@np.array([-.77204864698,.07018624063,-.63167616571])
  parent=rig.pose.bones[rig.data.bones['wrist.L'].parent.name];prox=np.array(rig.matrix_world@parent.head);forearm_direction=prox-w;forearm_direction/=np.linalg.norm(forearm_direction);target=w+forearm_direction*.010
  dg=bpy.context.evaluated_depsgraph_get();evaluated=body.evaluated_get(dg);skin=evaluated.to_mesh()
  try:skin_points=np.array([list(evaluated.matrix_world@v.co) for v in skin.vertices])
  finally:evaluated.to_mesh_clear()
  dist=skin_points-target;ring=skin_points[(abs(dist@forearm_direction)<.005)&(np.linalg.norm(dist,axis=1)<.045)]
  V,wrist_report=loader('nihang_grip_wrist502').register(V,cap,normal,target,forearm_direction,ring,centre,radial=radial)
 if np.max(np.linalg.norm(V-w,axis=1))>.26:raise ValueError('GRIP502_DONOR_EXTENT')
 mesh=bpy.data.meshes.new('502 scan-derived static fist geometry');mesh.from_pydata(V.tolist(),[],[f[::-1] for f in F]);mesh.update();hand=bpy.data.objects.new('502 UNBOUND static fist target',mesh);scene.collection.objects.link(hand)
 for p in mesh.polygons:p.use_smooth=True
 mat=bpy.data.materials.new('502 target skin — original film palette trial');mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.42,.22,.12,1);bs.inputs['Roughness'].default_value=.62
 if 'Subsurface Weight' in bs.inputs:bs.inputs['Subsurface Weight'].default_value=.035
 mesh.materials.append(mat)
 surface_report=loader('nihang_grip_surface502').apply_skin(mesh,body,P,bpy=bpy,native_uv=nativeuv) if filmfinish else None
 # Source includes the cast broom. Bore its measured cylinder out and replace it
 # with a bounded local grip collar; do not alter spear pose/tip/flag/length.
 gripr=(13.18465516361 if calibrated else 17.1671979208)*scale;z=float(V[:,2].mean());bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=gripr+.0008,depth=.6,location=(centre[0],centre[1],z));cut=bpy.context.object;cut.name='502 temporary cast-handle bore';bpy.context.view_layer.objects.active=hand;mod=hand.modifiers.new('Remove cast handle channel','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.object=cut;bpy.ops.object.modifier_apply(modifier=mod.name);bpy.data.objects.remove(cut,do_unlink=True)
 if filmfinish:
  core_radius=float(np.median(np.linalg.norm(points[:,:2]-centre[:2],axis=1)));collar,collar_report=loader('nihang_grip_surface502').collar(bpy,scene,centre,z,gripr,core_radius,shaft.data.materials[0])
 else:
  bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=gripr,depth=.14,location=(centre[0],centre[1],z));collar=bpy.context.object;collar.name='502 static local wood grip collar';collar.data.materials.append(shaft.data.materials[0] if shaft.data.materials else mat);collar_report=None
 # In-situ static target only: no rig parenting, skin binding or motion use.
 # Preserve original body geometry and hide only its distal hand for this proof.
 dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);me=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
 try:world={v.index:np.array(ob.matrix_world@v.co) for v in me.vertices}
 finally:ob.to_mesh_clear()
 long=np.mean([np.array(rig.matrix_world@rig.pose.bones[f'finger{i}-1.L'].head) for i in range(2,6)],axis=0)-w;long/=np.linalg.norm(long);groups={g.index:g.name for g in body.vertex_groups};vg=body.vertex_groups.new(name='502 static original hand exclusion');ids=[]
 for v in body.data.vertices:
  weight=sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups.get(g.group,'').startswith(('finger','metacarpal','wrist')))
  # Base-vertex world positions can be evaluated directly through armature copy
  # only when topology matches; use a temporary no-subdivision evaluation below.
  if weight>.25:ids.append(v.index)
 # Bone-weight mask is diagnostic only; actual wrist/cuff boundary veto remains.
 mask_report=dict(mode='legacy diagnostic all-wrist-weight removal',removed=len(ids))
 if wristmask:
  rest_w=np.array(rig.matrix_world@rig.data.bones['wrist.L'].head_local);rest_m=np.mean([np.array(rig.matrix_world@rig.data.bones[f'finger{i}-1.L'].head_local) for i in range(2,6)],axis=0);rest_direction=rest_m-rest_w;rest_direction/=np.linalg.norm(rest_direction)
  rest_points=np.array([list(body.matrix_world@v.co) for v in body.data.vertices]);projection=(rest_points-rest_w)@rest_direction;legacy=np.array(ids,int);original=len(ids);ids=[i for i in ids if projection[i]>=0.]
  middle=[v.index for v in body.data.vertices if any(groups.get(g.group)=='finger3-1.L' and g.weight>.5 for g in v.groups)]
  if not middle or float(np.median(projection[middle]))<.015 or not ids or len(ids)>=original:raise ValueError('GRIP502_WRIST_PLANE_CALIBRATION')
  mask_report=dict(mode='Actual anatomical REST wrist plane, hand-weighted vertices distal only',removed=len(ids),legacy_removed=original,restored_proximal_vertices=original-len(ids),minimum_removed_projection=float(projection[ids].min()),middle_finger_projection_median=float(np.median(projection[middle])),rest_wrist=rest_w.tolist(),rest_direction=rest_direction.tolist(),scope='Original forearm visibility retained. Plane from actual bind-space body/rig; no pose/bone edit or wrist stretch.')
 if posedcut:
  check_parent=rig.pose.bones[rig.data.bones['wrist.L'].parent.name];expected_forearm_axis=np.array(rig.matrix_world@check_parent.head)-w;expected_forearm_axis/=np.linalg.norm(expected_forearm_axis)
  if np.linalg.norm(forearm_direction-expected_forearm_axis)>1e-6:raise ValueError('GRIP502_POSED_AXIS_ROLE')
  modifiers=[(m,m.show_viewport) for m in body.modifiers if m.type in {'MASK','SUBSURF'}]
  try:
   for m,_ in modifiers:m.show_viewport=False
   bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();evaluated=body.evaluated_get(dg);base=evaluated.to_mesh()
   try:
    if len(base.vertices)!=len(body.data.vertices):raise ValueError('GRIP502_BASE_CORRESPONDENCE')
    posed_points=np.array([list(evaluated.matrix_world@v.co) for v in base.vertices])
   finally:evaluated.to_mesh_clear()
  finally:
   for m,visible in modifiers:m.show_viewport=visible
   bpy.context.view_layer.update()
  supported=np.array([sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups.get(g.group,'').startswith(('finger','metacarpal','wrist','lowerarm')))>.01 for v in body.data.vertices])
  d=posed_points-w;distal=(d@forearm_direction)<.003;local=np.linalg.norm(d,axis=1)<.22;prior_ids=set(ids);mandatory=np.array([sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups.get(g.group,'').startswith(('finger','metacarpal')))>.25 for v in body.data.vertices]);ids=np.flatnonzero((supported&distal&local)|mandatory).tolist()
  digit_coverage={str(i):sum(any(groups.get(g.group,'').startswith(f'finger{i}-') and groups.get(g.group,'').endswith('.L') and g.weight>.5 for g in body.data.vertices[j].groups) for j in ids) for i in range(1,6)}
  if not 50<len(ids)<5000 or min(digit_coverage.values())<3:raise ValueError('GRIP502_POSED_MASK_COVERAGE '+str((len(ids),digit_coverage)))
  mask_report['digit_coverage']=digit_coverage
  mask_report.update(mode='Actual posed base-index forearm cross-section',removed=len(ids),added_to_rest_cut=len(set(ids)-prior_ids),restored_from_rest_cut=len(prior_ids-set(ids)),cut_proximal_m=.003,cap_overlap_m=.007,base_index_correspondence=True,scope='Only original distal hand exclusion; original body data/bones and outside local left forearm support unchanged. Existing modifiers restored before new mask.')
 vg.add(ids,1.,'REPLACE');mask=body.modifiers.new('502 static target original-hand mask','MASK');mask.vertex_group=vg.name;mask.invert_vertex_group=True
 if cleanmask:
  with bpy.context.temp_override(object=body,active_object=body,selected_objects=[body],selected_editable_objects=[body]):bpy.ops.object.modifier_move_to_index(modifier=mask.name,index=0)
  mask_report['modifier_order']=[dict(name=m.name,type=m.type) for m in body.modifiers]
 join_report=(loader('nihang_grip_weld504').join(bpy,body,hand,w,forearm_direction,centre,out) if weld_wrist else loader('nihang_grip_join503').join(bpy,body,hand,w,forearm_direction,posed_points,ids,out)) if join_wrist else None
 trim_report=loader('nihang_grip_trim502').trim(bpy,body,w,forearm_direction,out,render_operand=render_operand) if exacttrim else None
 bpy.context.view_layer.update();frozen=max(float(np.max(np.abs(np.array(b.matrix)-bones[n]))) for n,b in rig.pose.bones.items())
 if frozen>1e-5:raise ValueError('GRIP502_DONOR_FROZEN_BONES')
 fail.atomic_json(out/'donor502.json',dict(context=ctx,frame=276,asset=dict(path=ASSET,sha256=ASSET_SHA,vertices=len(P),faces=len(F),license='CC0'),source_wrist=source_wrist.tolist(),source_axis=a.tolist(),source_centre=cs.tolist(),calibrated_caps=calibrated,pose_forearm_axis=forearm_direction.tolist() if wristfit else None,mask502=mask_report,wrist502=wrist_report,surface502=surface_report,collar502=collar_report,join503=join_report,trim502=trim_report,wrist_target_delta=(w-((source_wrist-cs)@A.T*scale+ct)).tolist(),target_centre=ct.tolist(),matrix=A.tolist(),scale=scale,grip_radius=gripr,frozen_bone_error=frozen,unbound=True,artistic_acceptance=False,scope='Scan-derived in-situ static target geometry only, not animated fitting/skinning or source-art qualification. Exact original native/body data and masters retained; modifier-only hand exclusion for proof. Wrist, mirror, channel, material, whole fist and thumb/index require actual image review.'))
 if probe_only:interface_probe(bpy,out,loader,body,fail)
 if calibrated and not probe_only:
  material_backup=None
  if interface_id:
   material_backup={ob.name:list(ob.data.materials) for ob in [body,hand]};temporary=[]
   for ob,colour in [(body,(0.,.8,1.,1.)),(hand,(1.,0.,.8,1.))]:
    material=bpy.data.materials.new('502 transient ownership '+ob.name);material.use_nodes=True;nodes=material.node_tree.nodes;nodes.clear();em=nodes.new('ShaderNodeEmission');em.inputs['Color'].default_value=colour;em.inputs['Strength'].default_value=.7;output=nodes.new('ShaderNodeOutputMaterial');material.node_tree.links.new(em.outputs[0],output.inputs['Surface']);temporary.append(material)
    for i in range(len(ob.data.materials)):ob.data.materials[i]=material
  images=[];saved=scene.camera;saved_render=(scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath);old_lights=set(o for o in bpy.data.objects if o.type=='LIGHT');baseline={n:np.array(b.matrix) for n,b in rig.pose.bones.items()};geom=np.array([list(v.co) for v in hand.data.vertices]);geomhash=hashlib.sha256(geom.tobytes()).hexdigest()
  views=[('dorsal','grip481_dorsal'),('palmar','grip481_palmar'),('thumb','grip482_thumb_over'),('axial','grip481_axial'),('shotClose','grip495_shot_close'),('shotMedium','grip495_shot_medium')]
  if interface_id:views=views[:2]
  if weld_wrist:views=[q for q in views if q[0] in {'thumb','palmar','axial','dorsal'}]
  for label,view in views:
   cam=loader('nihang_control').diagnostic_camera(bpy,view);scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;path=out/(('OWNERSHIP-' if interface_id else 'INTERNAL-')+label+'.png');scene.render.filepath=str(path);bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
   for ob in list(bpy.data.objects):
    if ob.type=='LIGHT' and ob not in old_lights:bpy.data.objects.remove(ob,do_unlink=True)
   bpy.context.view_layer.update();drift=max(float(np.max(np.abs(np.array(b.matrix)-baseline[n]))) for n,b in rig.pose.bones.items());current=np.array([list(v.co) for v in hand.data.vertices]);digest=hashlib.sha256(current.tobytes()).hexdigest()
   if drift>1e-5 or digest!=geomhash:raise ValueError('GRIP502_DONOR_RENDER_DRIFT')
   images.append(dict(view=label,path=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),frame=276,geometry_sha256=digest,pose_drift=drift))
  if material_backup:
   for ob in [body,hand]:
    for i,material in enumerate(material_backup[ob.name]):ob.data.materials[i]=material
    if list(ob.data.materials)!=material_backup[ob.name]:raise ValueError('GRIP502_OWNERSHIP_MATERIAL_RESTORE')
   for material in temporary:bpy.data.materials.remove(material)
  scene.camera=saved;scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved_render;fail.atomic_json(out/'donor-images502.json',dict(images=images,ownership_diagnostic=interface_id,ownership_legend=dict(native_body='cyan',replacement='magenta') if interface_id else None,materials_restored=True,artistic_acceptance=False,scope='Actual same-geometry static target images only. Channel/mirror first; wrist/material may still fail. No rig binding or motion use.'))
 return dict(report='donor502.json')

def source_views(bpy,out,loader):
 """Transient source-axis plates; remove all added objects and restore render state."""
 from mathutils import Vector
 h=loader('nihang_grip_fk482');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,h.__file__)
 if ctx['source']['sha256']!=SOURCE:raise ValueError('GRIP502_SOURCE_PLATE_PARENT')
 root=Path(__file__).resolve().parents[4];asset=root/ASSET
 if hashlib.sha256(asset.read_bytes()).hexdigest()!=ASSET_SHA:raise ValueError('GRIP502_DONOR_ASSET')
 P,F=parse_obj(asset.read_text());scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();old_objects=set(bpy.data.objects);rig=bpy.data.objects['MF coherent Nihang rig'];bones={n:np.array(b.matrix) for n,b in rig.pose.bones.items()};saved=(scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath);origin=Vector((0,0,10));mean=P.mean(0);Q=(P-mean)*.001
 results=[]
 try:
  mesh=bpy.data.meshes.new('502 source plate hand');mesh.from_pydata(Q.tolist(),[],F);mesh.update();hand=bpy.data.objects.new('502 unmodified source geometry',mesh);scene.collection.objects.link(hand);hand.location=origin
  for p in mesh.polygons:p.use_smooth=True
  mat=bpy.data.materials.new('502 source clay inspection');mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.32,.38,.43,1);bs.inputs['Roughness'].default_value=.7;mesh.materials.append(mat)
  for j,(loc,power) in enumerate([((.3,-.3,.3),15),((-.3,.3,.1),8),((.1,.2,-.3),8)]):
   d=bpy.data.lights.new('502 source fill'+str(j),'AREA');d.energy=power;d.shape='DISK';d.size=.3;o=bpy.data.objects.new(d.name,d);scene.collection.objects.link(o);o.location=origin+Vector(loc);o.rotation_euler=(origin-o.location).to_track_quat('-Z','Y').to_euler()
  # Explicitly overlay the rejected cylinder hypothesis, not a presumed true axis.
  a=Vector((-.40244935787,.83947924645,.36511519981));c=origin+Vector((np.array([81.95153826465,146.15233453589,-717.40457361575])-mean)*.001);bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=.001,depth=.23,location=c);line=bpy.context.object;line.name='502 REJECTED guessed cylinder axis';line.rotation_euler=a.to_track_quat('Z','Y').to_euler();yellow=bpy.data.materials.new('502 rejected axis orange');yellow.diffuse_color=(1,.23,.01,1);line.data.materials.append(yellow)
  for label,v in [('plusX',(1,0,0)),('minusX',(-1,0,0)),('plusY',(0,1,0)),('minusY',(0,-1,0)),('plusZ',(0,0,1)),('minusZ',(0,0,-1))]:
   data=bpy.data.cameras.new('502 source '+label);data.type='ORTHO';data.ortho_scale=.24;camera=bpy.data.objects.new(data.name,data);scene.collection.objects.link(camera);camera.location=origin+Vector(v)*.4;camera.rotation_euler=(origin-camera.location).to_track_quat('-Z','Y').to_euler();scene.camera=camera;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;path=out/('SOURCE-'+label+'.png');scene.render.filepath=str(path);bpy.ops.render.render(write_still=True);results.append(dict(view=label,file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),camera_direction=v,role='Unmodified source inspection; orange line is REJECTED cylinder hypothesis, not geometry authority.'))
 finally:
  for ob in list(bpy.data.objects):
   if ob not in old_objects:bpy.data.objects.remove(ob,do_unlink=True)
  scene.camera,scene.render.engine,scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.render.filepath=saved
  bpy.context.view_layer.update()
 drift=max(float(np.max(np.abs(np.array(b.matrix)-bones[n]))) for n,b in rig.pose.bones.items())
 if drift>1e-5 or set(bpy.data.objects)!=old_objects:raise ValueError('GRIP502_SOURCE_PLATE_RESTORE')
 fail.atomic_json(out/'source502.json',dict(context=ctx,frame=276,source_asset=dict(path=ASSET,sha256=ASSET_SHA),source_centre=mean.tolist(),source_to_plate_scale=.001,source_bounds=[P.min(0).tolist(),P.max(0).tolist()],images=results,pose_restore_error=drift,object_restore=True,artistic_acceptance=False,scope='Transient source-only geometry plates. No body/hand/shaft construction, source qualification, film material, wrist fitting or animation binding. Source axis is to be identified from plates; guessed cylinder explicitly rejected.'))
 return dict(report='source502.json')


def interface_probe(bpy,out,loader,body,fail):
 from mathutils import Vector
 from mathutils.bvhtree import BVHTree
 cam=loader('nihang_control').diagnostic_camera(bpy,'grip481_dorsal');bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);mesh=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg);groups={g.index:g.name for g in body.vertex_groups};records=[]
 try:
  if cam.data.type!='ORTHO' or abs(cam.data.ortho_scale-.28)>1e-6:raise ValueError('GRIP502_PROBE_CAMERA')
  tree=BVHTree.FromPolygons([v.co[:] for v in mesh.vertices],[list(p.vertices) for p in mesh.polygons]);inv=ob.matrix_world.inverted();direction=cam.matrix_world.to_3x3()@Vector((0,0,-1));local_direction=(inv.to_3x3()@direction).normalized()
  for x,y in [(674,480),(680,500),(700,520),(660,460)]:
   origin=cam.matrix_world@Vector(((x/768-.5)*.28,(.5-y/768)*.28,0));point,normal,index,distance=tree.ray_cast(inv@origin,local_direction)
   if point is None or not 0<=index<len(mesh.polygons):raise ValueError('GRIP502_PROBE_NO_BODY_HIT')
   ids=mesh.polygons[index].vertices;weights={}
   for i in ids:
    for g in mesh.vertices[i].groups:
     name=groups.get(g.group,'')
     if name.endswith('.L') and name.startswith(('wrist','finger','metacarpal','lowerarm','upperarm')):weights[name]=weights.get(name,0)+g.weight/len(ids)
   records.append(dict(pixel=[x,y],face=index,world=list(ob.matrix_world@point),vertex_indices=list(ids),weights=weights))
 finally:ob.to_mesh_clear();bpy.data.objects.remove(cam,do_unlink=True)
 fail.atomic_json(out/'interface-probe502.json',dict(frame=276,view='grip481_dorsal',records=records,scope='Exact original-body patch from520cyan diagnostic. Read-only evaluated skin weights, not an artistic verdict or a larger cut authorization.'))
