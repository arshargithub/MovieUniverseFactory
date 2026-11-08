"""Finite reference-facing carry/plant pose range; not a recovered3D performance.

Starts from exact523source, reapplies tested mounted staging, keeps accepted
fist coordinates and horse keys, and deforms only the existing wrist connector.
"""
import json,hashlib
import numpy as np


def unit(v):
 v=np.asarray(v,float);return v/np.linalg.norm(v)


def upright_rotation(axis,cap,toward):
 """Level the actual source shaft before choosing grasp yaw about world up."""
 a=unit(axis);z=np.array((0.,0.,1.));v=np.cross(a,z);c=float(a@z)
 if c<-.99:raise ValueError('POSE527_INVERTED_POLE')
 K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
 R=np.eye(3)+K+K@K/(1+c);n=R@np.asarray(cap);t=np.asarray(toward)
 yaw=np.arctan2(t[1],t[0])-np.arctan2(n[1],n[0]);co,si=np.cos(yaw),np.sin(yaw)
 return np.array([[co,-si,0],[si,co,0],[0,0,1.]])@R


def targets(S,l1,l2,u,low_plant=False):
 """Projected steep carry→side plant, with depth explicitly unconstrained by2D.

 Forearm depth avoids inventing an extended elbow from a foreshortened image.
 These are a bounded pose hypothesis, not human joint-angle acceptance limits.
 """
 cam=unit((-6.6,4.2,0));right=unit((-4.2,-6.6,0));z=np.array((0.,0.,1.))
 upper=unit(right*(.55*(1-u)+.17*u)-z*(.835*(1-u)+.985*u))
 pitch=np.radians(60*(1-u)-(65 if low_plant else 20)*u);lower=cam*np.cos(pitch)+z*np.sin(pitch)
 E=np.asarray(S)+l1*upper;W=E+l2*lower
 return E,W


def run(bpy,out,loader,contact=False,low_plant=False):
 from mathutils import Matrix,Vector
 from mathutils.kdtree import KDTree
 if low_plant and not contact:raise ValueError('POSE527_LOW_PLANT_REQUIRES_CONTACT')
 stage=loader('nihang_staging527');drop=loader('nihang_drop524');old=loader('nihang_connection519')
 stage.stage_body(bpy,out,loader,right_support=True,frame_end=301 if contact else 300,defer_wrist_tail=contact)
 scene=loader('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];body,hand,bridge=[bpy.data.objects[n] for n in stage.OWNERS];pole=bpy.data.objects['LEADER spear world contact owner'];collar=bpy.data.objects['502 static local wood grip collar'];shaft=bpy.data.objects['leader spear shaft'];carrier=bpy.data.objects['524 coherent spear hand and wrist carrier'];frames=list(range(276,302 if contact else 301));ARM=drop.ARM
 raw={o.name:np.asarray([v.co[:] for v in o.data.vertices],float).copy() for o in (body,hand,bridge)};surfaces={o.name:drop.source_surface_hash(o) for o in (body,hand,bridge)};base={};deltas0=json.loads(rig['staging527_hand_deltas'])
 carried=list(dict.fromkeys([hand,bridge,pole,collar]));horse=bpy.data.objects['horse.rig']
 def horse_hash():return hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f8').tobytes()).hexdigest()
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update();base[f]=dict(horse=horse_hash(),shaft_axis=np.asarray(shaft.matrix_world.to_3x3().col[2]),bones={n:rig.matrix_world@p.matrix.copy() for n,p in rig.pose.bones.items()},objects={o.name:o.matrix_world.copy() for o in carried})
 scene.frame_set(276);bpy.context.view_layer.update();bw=old.points(bridge);hw=old.points(hand);pre0=old.prejoin_index521(bpy,body)
 counts=np.zeros(len(bridge.data.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in bridge.data.loops],int),1);edges=np.asarray([e.vertices[:] for e in bridge.data.edges],int)[counts==1];parts=drop.boundary_components(edges);prox=np.asarray(next(p['indices'] for p in parts if len(p['indices'])==48),int);dist=np.asarray(next(p['indices'] for p in parts if len(p['indices'])==501),int)
 tree=KDTree(len(pre0['points']))
 for i,p in enumerate(pre0['points']):tree.insert(Vector(p),i)
 tree.balance();mates=[tree.find(Vector(bw[i]))[1] for i in prox]
 if max(tree.find(Vector(bw[i]))[2] for i in prox)>3e-5:raise ValueError('POSE527_RIM_SOURCE')
 weights=drop.bridge_weights(bw,[e.vertices[:] for e in bridge.data.edges],prox,dist);nearest=np.argmin(np.linalg.norm(bw[:,None,:]-bw[prox][None,:,:],axis=2),axis=1);keep=np.asarray([i for i in range(len(bw)) if i not in set(dist)],int)
 group=body.modifiers['504 static welded wrist'].node_group;mask=group.nodes['Vector Math'];centres={}
 for f in frames:scene.frame_set(f);centres[f]=Vector(mask.inputs[1].default_value)
 wanted={};Hf={};Ff={};metrics=[];M=rig.matrix_world;B=body.matrix_world.copy();planted=None
 offset_local=(bw-bw[prox][nearest])@np.linalg.inv(np.asarray(base[276]['bones']['lowerarm01.L'].to_3x3())).T
 for f in frames:
  original=base[f];S,E,W=[np.asarray(original['bones'][n].translation) for n in ['upperarm01.L','lowerarm01.L','wrist.L']];u=drop.smooth((f-281)/(15 if contact else 19));E2,W2=targets(S,np.linalg.norm(E-S),np.linalg.norm(W-E),u,low_plant=low_plant)
  if contact and f>296:
   W2=planted['wrist'];E2=loader('nihang_alignment508').elbow_solution(S,E,W,W2,planted['elbow']-W2)
  Q1=Vector(E-S).rotation_difference(Vector(E2-S)).to_matrix().to_4x4();Q2=Vector(W-E).rotation_difference(Vector(W2-E2)).to_matrix().to_4x4();U=Matrix.Translation(Vector(S))@Q1@Matrix.Translation(Vector(-S));F=Matrix.Translation(Vector(E2))@Q2@Matrix.Translation(Vector(-E))
  # Keep the pole upright. Choose only a vertical-axis grasp yaw to meet the
  # new forearm from its actual donor wrist-cap side; never reshape digits.
  cap0=Matrix(deltas0['276']).to_3x3()@Vector((.8861705086,-.1929148132,-.4212905227));carrier_delta=original['objects'][hand.name]@base[276]['objects'][hand.name].inverted();cap=carrier_delta.to_3x3()@cap0;toward=Vector(E2-W2);R=Matrix(upright_rotation(original['shaft_axis'],cap,toward).tolist()).to_4x4();H=Matrix.Translation(Vector(W2))@R@Matrix.Translation(Vector(-W))
  if contact and f>296:H=planted['objects'][hand.name]@original['objects'][hand.name].inverted()
  wanted[f]={n:M.inverted()@v for n,v in original['bones'].items()}
  for n in ARM:wanted[f][n]=M.inverted()@(U if n.startswith('upperarm') else H if n=='wrist.L' else F)@original['bones'][n]
  if contact and f==296:planted=dict(wrist=W2.copy(),elbow=E2.copy(),wrist_matrix=H@original['bones']['wrist.L'],objects={o.name:H@original['objects'][o.name] for o in carried},mask_local=(H@original['objects'][hand.name]).inverted()@H@B@centres[f])
  if contact and f>296:wanted[f]['wrist.L']=M.inverted()@planted['wrist_matrix']
  Hf[f]=H;Ff[f]=F
  cap2=H.to_3x3()@cap;angle=float(np.degrees(cap2.angle(toward)));elbow=float(np.degrees(Vector(S-E2).angle(Vector(W2-E2))))
  metrics.append(dict(frame=f,u=u,shoulder=S.tolist(),elbow=E2.tolist(),wrist=W2.tolist(),wrist_cap_to_forearm_deg=angle,elbow_interior_deg=elbow,projected_target='Steep carry then wrist below elbow beside hip; depth is a hypothesis.'))
 channels,_=loader('nihang_spear436').bake_channels(rig.data.bones,wanted,frames,set(ARM),Matrix.LocRotScale)
 if carrier.data.shape_keys or bridge.data.shape_keys:raise ValueError('POSE527_UNEXPECTED_KEYS')
 carrier.shape_key_add(name='Basis');bridge.shape_key_add(name='Basis');keys=[];bkeys=[]
 for f in frames:
  scene.frame_set(f)
  for n in ARM:
   p=rig.pose.bones[n];p.rotation_mode='QUATERNION';p.location,p.rotation_quaternion,p.scale=channels[n][f-frames[0]]
   for prop in ('location','rotation_quaternion','scale'):p.keyframe_insert(data_path=prop,frame=f,group='527 reference-facing pose range')
  bpy.context.view_layer.update();H=Hf[f];F=Ff[f]
  for ob in carried:
   ob.rotation_mode='QUATERNION';ob.matrix_world=planted['objects'][ob.name] if contact and f>296 else H@base[f]['objects'][ob.name]
   for prop in ('location','rotation_quaternion','scale'):ob.keyframe_insert(data_path=prop,frame=f,group='527 unchanged rigid clasp/prop')
  bpy.context.view_layer.update();pre=old.prejoin_index521(bpy,body)
  if pre['topology']!=pre0['topology'] or pre['uv']!=pre0['uv']:raise ValueError('POSE527_BODY_TOPOLOGY')
  # Source-relative torso sway is retained in the original frame transforms.
  new_prox=pre['points'][mates][nearest];lower=np.asarray((rig.matrix_world@rig.pose.bones['lowerarm01.L'].matrix).to_3x3());from_body=new_prox+offset_local@lower.T;from_hand=np.asarray([bridge.matrix_world@v.co for v in bridge.data.vertices]);world=(1-weights[:,None])*from_body+weights[:,None]*from_hand;inv=bridge.matrix_world.inverted();local=np.asarray([inv@Vector(p) for p in world]);k=bridge.shape_key_add(name=f'527 connector {f}');k.data.foreach_set('co',local.ravel());bkeys.append(k)
  inv=hand.matrix_world.inverted();c=carrier.shape_key_add(name=f'527 coherent connector {f}');values=np.vstack([raw[hand.name],np.asarray([inv@Vector(p) for p in world[keep]])]);c.data.foreach_set('co',values.ravel());keys.append(c)
  mask.inputs[1].default_value=B.inverted()@planted['objects'][hand.name]@planted['mask_local'] if contact and f>296 else B.inverted()@H@B@centres[f];mask.inputs[1].keyframe_insert(data_path='default_value',frame=f)
 for seq in [keys,bkeys]:
  for i,k in enumerate(seq):
   for f,v in [(275,0.),(frames[i]-1,0.),(frames[i],1.),(frames[i]+1,0.),(frames[-1]+1,0.)]:k.value=v;k.keyframe_insert(data_path='value',frame=f)
 # A single fixed lower shaft endpoint fit, not an animated stretching spear.
 scene.frame_set(296 if contact else 300);bpy.context.view_layer.update();shaft.data=shaft.data.copy();lo=min(shaft.data.splines[0].points,key=lambda p:p.co.z);oldlo=float(lo.co.z);butt=shaft.matrix_world@Vector(lo.co[:3]);ground=loader('nihang_grip475_field').ground_owned;dz=(ground(bpy,scene,butt)+.003-butt.z)/shaft.matrix_world.to_3x3().col[2].z
 if abs(dz)>.35:raise ValueError('POSE527_FIXED_LOWER_SHAFT_FIT')
 lo.co.z+=dz;bpy.context.view_layer.update();rows=[];fist_limit=drop.output_roundoff_limit(hw)
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update();ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
  try:
   pts=[ev.matrix_world@v.co for v in me.vertices];tree=KDTree(len(pts))
   for i,p in enumerate(pts):tree.insert(p,i)
   tree.balance();error=max(tree.find(p)[2] for p in [hand.matrix_world@v.co for v in hand.data.vertices]);counts=np.zeros(len(me.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in me.loops],int),1);edges=np.asarray([e.vertices[:] for e in me.edges],int)[counts==1];w=rig.matrix_world@rig.pose.bones['wrist.L'].head;holes=sum(all((pts[int(i)]-w).length<.085 for i in e) for e in edges)
  finally:ev.to_mesh_clear()
  other=max(float(abs(np.asarray(M@rig.pose.bones[n].matrix)-np.asarray(v)).max()) for n,v in base[f]['bones'].items() if n not in ARM and not (n.endswith('.L') and n.startswith(('finger','metacarpal'))));butt=shaft.matrix_world@Vector(lo.co[:3]);gap=float(butt.z-ground(bpy,scene,butt));pole_angle=float(np.degrees(shaft.matrix_world.to_3x3().col[2].angle(Vector((0,0,1)))));hold_error=max(float(abs(np.asarray(o.matrix_world)-np.asarray(planted['objects'][o.name])).max()) for o in carried) if contact and f>=296 else 0.;rows.append(dict(frame=f,plant_world_matrix_error=hold_error,shaft_world_tilt_deg=pole_angle,horse_unchanged=horse_hash()==base[f]['horse'],fist_surface_error_m=error,wrist_boundaries=int(holes),other_bones_max_error=other,ground_clearance_m=gap))
 raw_error=max(float(abs(raw[o.name]-np.asarray([v.co[:] for v in o.data.vertices],float)).max()) for o in [body,hand,bridge]);surface=all(surfaces[o.name]==drop.source_surface_hash(o) for o in [body,hand,bridge]);report=dict(contact_frame=296 if contact else 300,plant_world_anchor=bool(contact),frames=frames,pose_metrics=metrics,rows=rows,raw_geometry_max_error_m=raw_error,surface_unchanged=surface,fist_tolerance_m=fist_limit,accepted_horse_unchanged=all(r['horse_unchanged'] for r in rows),fixed_shaft_endpoint_delta_m=float(dz),fixed_shaft_lower_before=oldlo,artistic_acceptance=False,scope='Reference-facing pose range only; timing, boundary continuity and flag motion not qualified.')
 (out/'pose527.json').write_text(json.dumps(report,indent=2)+'\n')
 if raw_error>1e-7 or not surface or not report['accepted_horse_unchanged'] or max(r['fist_surface_error_m'] for r in rows)>fist_limit or max(r['wrist_boundaries'] for r in rows) or max(r['other_bones_max_error'] for r in rows)>1e-4 or max(r['plant_world_matrix_error'] for r in rows)>1e-5 or max(r['shaft_world_tilt_deg'] for r in rows)>.05 or min(r['ground_clearance_m'] for r in rows)<-.001:raise ValueError('POSE527_PRESERVATION_FAILED')
 rig['connection519_verified_window']=f'staging527-diagnostic-276:{frames[-1]}'
 rig['staging527_hand_deltas']=json.dumps({str(f):np.asarray(Hf[f]@Matrix(deltas0[str(f)])).tolist() for f in frames});scene.frame_set(276);bpy.context.view_layer.update();return dict(report='pose527.json',diagnostic_only=True)
