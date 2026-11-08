"""Closed, source-bound mounted-frame diagnostic. No arbitrary recipe code."""
import json,hashlib
import numpy as np
SOURCE='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c'
OWNERS=('MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input')

def inspect(bpy,out,loader):
 from mathutils import Vector
 ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
 if ctx['source']['sha256']!=SOURCE:raise ValueError('STAGING527_EXACT_SOURCE')
 scene=loader('nihang_support').select_production_scene(bpy);f0=scene.frame_current;rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig']
 hashes=lambda:{n:hashlib.sha256(np.asarray([v.co[:] for v in bpy.data.objects[n].data.vertices],dtype='<f8').tobytes()).hexdigest() for n in OWNERS}
 before=hashes();rows=[]
 try:
  for f in [276,294,300,303,333,339,367]:
   scene.frame_set(f);bpy.context.view_layer.update()
   rows.append(dict(frame=f,rig_world=np.asarray(rig.matrix_world).tolist(),bones={n:dict(world=np.asarray(rig.matrix_world@p.matrix).tolist(),head=list(rig.matrix_world@p.head),tail=list(rig.matrix_world@p.tail),parent=p.parent.name if p.parent else None,constraints=[dict(name=c.name,type=c.type,influence=float(c.influence)) for c in p.constraints]) for n,p in rig.pose.bones.items()},horse_hash=hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f8').tobytes()).hexdigest(),owners={n:dict(matrix=np.asarray(bpy.data.objects[n].matrix_world).tolist(),parent=bpy.data.objects[n].parent.name if bpy.data.objects[n].parent else None) for n in ['BIKE travel owner','mounted leader','320 articulated upper body mounted leader',*OWNERS,'LEADER spear world contact owner','leader spear shaft']}))
  scene.frame_set(276);bpy.context.view_layer.update();center=rig.matrix_world@rig.pose.bones['spine01'].head;objects=[]
  for o in scene.objects:
   if o.hide_render or o.type not in {'MESH','CURVE','EMPTY','ARMATURE'}:continue
   if o.type in {'MESH','CURVE'}:
    bb=np.asarray([o.matrix_world@Vector(v) for v in o.bound_box]);lo,hi=bb.min(0),bb.max(0)
    distance=float(np.linalg.norm(np.maximum(np.maximum(lo-np.asarray(center),np.asarray(center)-hi),0)))
   else:distance=float((o.matrix_world.translation-center).length)
   if distance>1.25:continue
   objects.append(dict(name=o.name,type=o.type,parent=o.parent.name if o.parent else None,parent_type=o.parent_type,parent_bone=o.parent_bone,world=np.asarray(o.matrix_world).tolist(),modifiers=[dict(name=m.name,type=m.type,object=m.object.name if m.type=='ARMATURE' and m.object else None) for m in o.modifiers] if o.type=='MESH' else [],materials=[m.name if m else None for m in o.data.materials] if o.type in {'MESH','CURVE'} else [],vertex_groups=[g.name for g in o.vertex_groups] if o.type=='MESH' else []))
 finally:scene.frame_set(f0);bpy.context.view_layer.update()
 report=dict(source=ctx['source'],source_geometry_unchanged=hashes()==before,restored_frame=f0,rows=rows,nearby_objects=objects,rig_parent=rig.parent.name if rig.parent else None,artistic_acceptance=False,scope='Read-only source ownership, complete mounted arm/torso/head frames and neighboring equipment. No staging or gaze qualification.')
 (out/'staging527-inspection.json').write_text(json.dumps(report,indent=2)+'\n')
 if not report['source_geometry_unchanged']:raise ValueError('STAGING527_SOURCE_EDIT')
 return dict(report='staging527-inspection.json')

VIEWS={'connection519_stage_reference','connection519_stage_reverse','connection519_stage_context'}

def camera(bpy,view):
 from mathutils import Vector
 if view not in VIEWS:raise ValueError('STAGING527_VIEW')
 scene=bpy.context.scene;origin=bpy.data.objects['mounted leader'].matrix_world.translation;target=origin+Vector((0,0,.30));data=bpy.data.cameras.new('527 '+view);ob=bpy.data.objects.new(data.name,data);scene.collection.objects.link(ob)
 if view.endswith('context'):
  bike=bpy.data.objects['BIKE travel owner'].matrix_world.translation;ob.location=bike+Vector((-1.7,6,2.1));data.type='PERSP';data.lens=48;data.sensor_fit='VERTICAL';data.sensor_height=36
 else:
  data.type='ORTHO';data.ortho_scale=1.8;ob.location=target+Vector((-6.6,4.2,.15) if view.endswith('reference') else (5.,-1.8,.55))
 data.clip_start=.03;data.clip_end=500;ob.rotation_euler=(target-ob.location).to_track_quat('-Z','Y').to_euler();return ob


def static_carrier(bpy,out,loader):
 """Reuse585fixed topology; no source-coordinate normalization/refitting."""
 old=loader('nihang_connection519');drop=loader('nihang_drop524');body,hand,bridge=[bpy.data.objects[n] for n in OWNERS];pre=old.prejoin_index521(bpy,body);hw=old.points(hand);bw=old.points(bridge)
 counts=np.zeros(len(bridge.data.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in bridge.data.loops],int),1);edges=np.asarray([e.vertices[:] for e in bridge.data.edges],int)[counts==1];parts=drop.boundary_components(edges);partial=set(np.flatnonzero(np.asarray([x.value for x in bridge.data.attributes['connection521_proximal_rim'].data],bool)));prox=np.asarray(next(x['indices'] for x in parts if partial<=set(x['indices'])),int);dist=np.asarray(next(x['indices'] for x in parts if not partial<=set(x['indices'])),int)
 if len(prox)!=48 or len(dist)!=501:raise ValueError('STAGING527_FULL_RIMS')
 matches=[]
 for part in drop.boundary_components(pre['boundary_edges']):
  if part['closed'] and len(part['indices'])==48 and np.linalg.norm(bw[prox][:,None,:]-pre['points'][part['indices']][None,:,:],axis=2).min(1).max()<3e-5:matches.append(part['indices'])
 if len(matches)!=1:raise ValueError('STAGING527_BODY_RIM')
 group=body.modifiers['504 static welded wrist'].node_group;store=next(n for n in group.nodes if n.bl_idname=='GeometryNodeStoreNamedAttribute' and n.inputs['Name'].default_value=='connection521_proximal_rim');drop.index_store_field(group,store,matches[0]);tag=np.zeros(len(bridge.data.vertices),bool);tag[prox]=True;bridge.data.attributes['connection521_proximal_rim'].data.foreach_set('value',tag.tolist());bridge.data.update()
 carrier,keep,report=loader('nihang_drop524_stitch').make(bpy,body,hand,bridge,prox,dist,hw,bw,out)
 return carrier,report


def stage_body(bpy,out,loader,yaw=30.,right_support=False,frame_end=300,defer_wrist_tail=False):
 from mathutils import Matrix,Vector
 from mathutils.kdtree import KDTree
 ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
 if ctx['source']['sha256']!=SOURCE or yaw not in {30.,40.} or frame_end not in {300,301} or (defer_wrist_tail and frame_end!=301):raise ValueError('STAGING527_CLOSED_SOURCE_PROFILE')
 scene=loader('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];body,hand,bridge=[bpy.data.objects[n] for n in OWNERS];pole=bpy.data.objects['LEADER spear world contact owner'];collar=bpy.data.objects['502 static local wood grip collar'];frames=list(range(276,frame_end+1));probe=[276,294,300,303,333,339,367]
 raw={n:np.asarray([v.co[:] for v in bpy.data.objects[n].data.vertices],float).copy() for n in OWNERS};surfaces={n:loader('nihang_drop524').source_surface_hash(bpy.data.objects[n]) for n in OWNERS}
 def horse_hash():return hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f8').tobytes()).hexdigest()
 protected={}
 for f in probe:scene.frame_set(f);bpy.context.view_layer.update();protected[f]=horse_hash()
 head_objects=[o for o in bpy.data.objects if o.parent==rig and o.type in {'MESH','CURVE'} and not (o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers))]
 head_objects=[o for o in head_objects if o.name.startswith(('pupil.','iris.','eyeball.','brow.','MF Nihang ','MF347 '))]
 if not {'pupil.L','pupil.R','eyeball.L','eyeball.R'}<=set(o.name for o in head_objects):raise ValueError('STAGING527_EYE_OWNERS')
 rein=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')]
 objects=list(dict.fromkeys([hand,bridge,pole,collar,*head_objects]));centers={o.name:np.asarray([v.co[:] for v in o.data.vertices],float).mean(0) for o in head_objects if o.type=='MESH'};states={}
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update();states[f]=dict(basis={n:p.matrix_basis.copy() for n,p in rig.pose.bones.items()},bones={n:rig.matrix_world@p.matrix.copy() for n,p in rig.pose.bones.items()},objects={o.name:o.matrix_world.copy() for o in objects},rein={o.name:dict(matrix=o.matrix_world.copy(),points=[np.asarray([p.co[:3] for p in s.points],float) for s in o.data.splines]) for o in rein},bike=bpy.data.objects['BIKE travel owner'].matrix_world.translation.copy())
 scene.frame_set(276);bpy.context.view_layer.update();fist_limit=loader('nihang_drop524').output_roundoff_limit(loader('nihang_connection519').points(hand));carrier,stitch=static_carrier(bpy,out,loader)
 for ob in [rig,*objects]:
  if ob.animation_data and ob.animation_data.action:ob.animation_data.action=ob.animation_data.action.copy()
 for o in rein:
  o.data=o.data.copy()
  if o.data.animation_data and o.data.animation_data.action:o.data.animation_data.action=o.data.animation_data.action.copy()
 group=body.modifiers['504 static welded wrist'].node_group;mask=group.nodes['Vector Math'];center0=Vector(mask.inputs[1].default_value);B0=body.matrix_world.copy();rows=[];max_fist=0.;max_seam=0
 def key(bone):
  for prop in ('location','rotation_quaternion','scale'):bone.keyframe_insert(data_path=prop,frame=f,group='527 mounted body frame')
 def yaw_bone(name,angle):
  bone=rig.pose.bones[name];bone.rotation_mode='QUATERNION';W=rig.matrix_world@bone.matrix;D=Matrix.Translation(W.translation)@Matrix.Rotation(np.radians(angle),4,'Z')@Matrix.Translation(-W.translation);bone.matrix=rig.matrix_world.inverted()@D@W;bpy.context.view_layer.update();key(bone)
 def world_center(name,M):return M@Vector(centers[name])
 for f in frames:
  scene.frame_set(f)
  for n,p in rig.pose.bones.items():p.matrix_basis=states[f]['basis'][n]
  bpy.context.view_layer.update()
  for n in ['spine03','spine02','spine01']:yaw_bone(n,yaw/3)
  # The reference's rein arm reaches the horse; opening the chest must not
  # swing that supported arm sideways with it. Preserve its source world
  # direction and elbow flexion, translated with the actual shoulder.
  if right_support:yaw_bone('upperarm01.R',-yaw)
  for n in ['neck01','neck02','neck03']:yaw_bone(n,-yaw/3)
  original=states[f];headD=(rig.matrix_world@rig.pose.bones['head'].matrix)@original['bones']['head'].inverted();eye0=sum((world_center(n,original['objects'][n]) for n in ['eyeball.L','eyeball.R']),Vector())/2;pupil0=sum((world_center(n,original['objects'][n]) for n in ['pupil.L','pupil.R']),Vector())/2;gaze=(headD.to_3x3()@(pupil0-eye0)).normalized();target=original['bike']+Vector((0,0,1.65));desired=(target-headD@eye0).normalized();Q=gaze.rotation_difference(desired).to_matrix().to_4x4();hb=rig.pose.bones['head'];W=rig.matrix_world@hb.matrix;hb.rotation_mode='QUATERNION';hb.matrix=rig.matrix_world.inverted()@Matrix.Translation(W.translation)@Q@Matrix.Translation(-W.translation)@W;bpy.context.view_layer.update();key(hb);headD=(rig.matrix_world@hb.matrix)@original['bones']['head'].inverted()
  wristD=(rig.matrix_world@rig.pose.bones['wrist.L'].matrix)@original['bones']['wrist.L'].inverted();rightD=(rig.matrix_world@rig.pose.bones['wrist.R'].matrix)@original['bones']['wrist.R'].inverted()
  for o in objects:
   D=headD if o in head_objects else wristD;o.rotation_mode='QUATERNION';o.matrix_world=D@original['objects'][o.name]
   for prop in ('location','rotation_quaternion','scale'):o.keyframe_insert(data_path=prop,frame=f,group='527 carried contact owners')
  for o in rein:
   source=original['rein'][o.name];inv=o.matrix_world.inverted();oldwrist=original['bones']['wrist.R'].translation
   for spline,points in zip(o.data.splines,source['points']):
    world=np.asarray([source['matrix']@Vector(p) for p in points]);end=0 if np.linalg.norm(world[0]-np.asarray(oldwrist))<np.linalg.norm(world[-1]-np.asarray(oldwrist)) else len(world)-1;weights=np.linspace(0,1,len(world));weights=weights[::-1] if end==0 else weights
    for pt,p,w in zip(spline.points,world,weights):
     v=Vector(p);moved=v+(rightD@v-v)*float(w*w);local=inv@moved;pt.co=(*local,1);pt.keyframe_insert(data_path='co',frame=f)
  mask.inputs[1].default_value=B0.inverted()@wristD@B0@center0;mask.inputs[1].keyframe_insert(data_path='default_value',frame=f);bpy.context.view_layer.update()
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=ev.to_mesh()
  try:
   pts=[ev.matrix_world@v.co for v in mesh.vertices];tree=KDTree(len(pts))
   for i,p in enumerate(pts):tree.insert(p,i)
   tree.balance();expected=[hand.matrix_world@v.co for v in hand.data.vertices];error=max(tree.find(p)[2] for p in expected);max_fist=max(max_fist,error);counts=np.zeros(len(mesh.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in mesh.loops],int),1);edges=np.asarray([e.vertices[:] for e in mesh.edges],int)[counts==1];wrist=rig.matrix_world@rig.pose.bones['wrist.L'].head;holes=sum(all((pts[int(i)]-wrist).length<.085 for i in e) for e in edges);max_seam=max(max_seam,holes)
  finally:ev.to_mesh_clear()
  eye=sum((world_center(n,bpy.data.objects[n].matrix_world) for n in ['eyeball.L','eyeball.R']),Vector())/2;pupil=sum((world_center(n,bpy.data.objects[n].matrix_world) for n in ['pupil.L','pupil.R']),Vector())/2;aim=(pupil-eye).normalized();angle=float(np.degrees(np.arccos(np.clip(aim.dot((target-eye).normalized()),-1,1))));seat_error=float(((rig.matrix_world@rig.pose.bones['spine05'].matrix).translation-original['bones']['spine05'].translation).length)
  rows.append(dict(frame=f,eye_target_proxy=list(target),eye_forward=list(aim),gaze_error_deg=angle,seat_anchor_error_m=seat_error,wrist_boundaries=int(holes),final_fist_surface_error_m=error,head_delta=np.asarray(headD).tolist(),hand_delta=np.asarray(wristD).tolist()))
 geometry=max(float(abs(raw[n]-np.asarray([v.co[:] for v in bpy.data.objects[n].data.vertices],float)).max()) for n in OWNERS);surface=all(surfaces[n]==loader('nihang_drop524').source_surface_hash(bpy.data.objects[n]) for n in OWNERS);horse_ok=True
 for f in probe:scene.frame_set(f);bpy.context.view_layer.update();horse_ok=horse_ok and horse_hash()==protected[f]
 report=dict(source=ctx['source'],profile=dict(torso_world_yaw_deg=yaw,rein_arm_counteryaw=right_support,distributed_spines=['spine03','spine02','spine01'],neck_counterrotation=True,head_target='Bike seated-rider proxy+1.65m, not camera'),frames=frames,rows=rows,head_accessories=[o.name for o in head_objects],reins=[o.name for o in rein],fixed_stitch=stitch,source_geometry_max_error_m=geometry,source_uv_materials_unchanged=surface,accepted_horse_unchanged=horse_ok,max_fist_surface_error_m=max_fist,final_fist_tolerance_m=fist_limit,max_local_boundaries=max_seam,artistic_acceptance=False,scope='Mounted-frame diagnostic276..300; no reference-drop/hoist/flag or phase-boundary acceptance.')
 (out/'staging527-body.json').write_text(json.dumps(report,indent=2)+'\n')
 report['deferred_wrist_frames']=[301] if defer_wrist_tail else []
 (out/'staging527-body.json').write_text(json.dumps(report,indent=2)+'\n')
 guarded=[r for r in rows if r['frame'] not in report['deferred_wrist_frames']]
 if geometry>1e-7 or not surface or not horse_ok or max(r['final_fist_surface_error_m'] for r in guarded)>fist_limit or max(r['wrist_boundaries'] for r in guarded) or max(r['seat_anchor_error_m'] for r in rows)>1e-5 or max(r['gaze_error_deg'] for r in rows)>2:raise ValueError('STAGING527_PRESERVATION_OR_SUPPORT '+str(dict(geometry=geometry,horse=horse_ok,fist=max_fist,seams=max_seam,gaze=max(r['gaze_error_deg'] for r in rows))))
 rig['staging527_hand_deltas']=json.dumps({str(r['frame']):r['hand_delta'] for r in rows})
 rig['connection519_verified_window']='staging527-intermediate-unqualified' if defer_wrist_tail else f'staging527-diagnostic-276:{frame_end}';scene.frame_set(276);bpy.context.view_layer.update();return dict(report='staging527-body.json',diagnostic_only=True)
