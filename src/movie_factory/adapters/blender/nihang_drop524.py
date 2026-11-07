"""Closed initial side-drop trial from exact Director523connection source.

Local accepted fist, meshes/materials and frozen performance are preserved.
Only declared left support keys, rigid prop/fist transforms and a posed wrist
bridge derivative are authored. This is diagnostic motion, never artistic PASS.
"""
import json,hashlib,heapq
import numpy as np
SOURCE='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c'
FRAMES=tuple(range(276,307));ARM=('upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L')

def smooth(u):
 u=float(np.clip(u,0,1));return u*u*u*(10+u*(-15+6*u))

def output_roundoff_limit(world_points):
 """Unchanged10um weld envelope plus four actual world-coordinate f32 ULPs.

 Canonical input shape and posed rigid-hand guards stay independently strict.
 This is a transport rounding bound, never an anatomical acceptance score.
 """
 return 1e-5+4*float(np.spacing(np.float32(np.max(np.abs(world_points)))))

def drop_angles(u,compact=False):
 return (20-65*u,-20+40*u) if compact else (-45*u,20*u)

def source_surface_hash(ob):
 h=hashlib.sha256();h.update(json.dumps([m.name if m else None for m in ob.data.materials]).encode())
 h.update(np.asarray([p.material_index for p in ob.data.polygons],dtype='<i4').tobytes())
 for layer in ob.data.uv_layers:
  h.update(layer.name.encode());h.update(np.asarray([x.uv[:] for x in layer.data],dtype='<f4').tobytes())
 return h.hexdigest()

def synchronize(bpy,body,bridge):
 """Invalidate evaluated geometry, without changing any authored data values."""
 bridge.data.update();bridge.update_tag(refresh={'OBJECT','DATA'})
 body.data.update();body.update_tag(refresh={'OBJECT','DATA'})
 for mod in body.modifiers:
  if mod.type=='NODES':mod.node_group.update_tag()
 bpy.context.view_layer.update()

def branches(bpy,body,out):
 """Temporary GN output isolation; restore the exact original link in finally."""
 g=body.modifiers['504 static welded wrist'].node_group
 output=next(n for n in g.nodes if n.bl_idname=='NodeGroupOutput' and n.is_active_output)
 links=[l for l in g.links if l.to_socket==output.inputs['Geometry']]
 if len(links)!=1:raise ValueError('DROP524_BRANCH_OUTPUT')
 source=links[0].from_socket;rows=[];arrays={}
 nodes=[n for n in g.nodes if n.bl_idname in {'GeometryNodeObjectInfo','GeometryNodeJoinGeometry','GeometryNodeMergeByDistance','GeometryNodeStoreNamedAttribute'}]
 try:
  g.links.remove(links[0])
  for i,n in enumerate(nodes):
   socket=next((s for s in n.outputs if s.type=='GEOMETRY'),None)
   if socket is None:continue
   link=g.links.new(socket,output.inputs['Geometry']);g.update_tag();bpy.context.view_layer.update()
   ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
   try:
    key=f'branch{i}';arrays[key]=np.asarray([ev.matrix_world@v.co for v in me.vertices]);tag=me.attributes.get('connection521_proximal_rim')
    rows.append(dict(key=key,node=n.name,type=n.bl_idname,vertices=len(me.vertices),object=n.inputs['Object'].default_value.name if n.bl_idname=='GeometryNodeObjectInfo' else None,distance=float(n.inputs['Distance'].default_value) if n.bl_idname=='GeometryNodeMergeByDistance' else None,muted=n.mute,tagged=int(sum(v.value for v in tag.data)) if tag else None))
   finally:ev.to_mesh_clear();g.links.remove(link)
 finally:
  for link in list(g.links):
   if link.to_socket==output.inputs['Geometry']:g.links.remove(link)
  g.links.new(source,output.inputs['Geometry']);g.update_tag();bpy.context.view_layer.update()
 np.savez_compressed(out/'drop524-branches300.npz',**arrays)
 (out/'drop524-branches300.json').write_text(json.dumps(rows,indent=2)+'\n')

def bridge_weights(points,edges,prox,dist):
 """Geodesic interpolation with exact physical endpoint sets."""
 points=np.asarray(points,float);adj=[[] for _ in points]
 for a,b in edges:
  d=float(np.linalg.norm(points[a]-points[b]));adj[a].append((b,d));adj[b].append((a,d))
 def distance(seeds):
  q=[(0.,int(i)) for i in seeds];heapq.heapify(q);out=np.full(len(points),np.inf)
  for i in seeds:out[i]=0
  while q:
   d,i=heapq.heappop(q)
   if d!=out[i]:continue
   for j,w in adj[i]:
    if d+w<out[j]:out[j]=d+w;heapq.heappush(q,(d+w,j))
  return out
 a,b=distance(prox),distance(dist)
 if not np.isfinite(a+b).all() or np.any(a+b<1e-8):raise ValueError('DROP524_BRIDGE_COMPONENTS')
 return a/(a+b)

def boundary_components(edges):
 adj={}
 for a,b in edges:
  adj.setdefault(int(a),set()).add(int(b));adj.setdefault(int(b),set()).add(int(a))
 unseen=set(adj);out=[]
 while unseen:
  stack=[min(unseen)];found=set()
  while stack:
   i=stack.pop()
   if i in found:continue
   found.add(i);unseen.discard(i);stack.extend(adj[i]-found)
  out.append(dict(indices=sorted(found),closed=all(len(adj[i])==2 for i in found)))
 return out

def index_store_field(group,store,indices):
 value=next(x for x in store.inputs if x.name=='Value' and x.type=='BOOLEAN')
 for link in list(group.links):
  if link.to_socket==value:group.links.remove(link)
 index=group.nodes.new('GeometryNodeInputIndex');field=None
 for i in indices:
  cmp=group.nodes.new('ShaderNodeMath');cmp.operation='COMPARE';cmp.inputs[1].default_value=int(i);cmp.inputs[2].default_value=.1;group.links.new(index.outputs['Index'],cmp.inputs[0])
  if field is None:field=cmp.outputs[0]
  else:
   union=group.nodes.new('ShaderNodeMath');union.operation='MAXIMUM';group.links.new(field,union.inputs[0]);group.links.new(cmp.outputs[0],union.inputs[1]);field=union.outputs[0]
 group.links.new(field,value)

def run(bpy,out,loader,diagnostic=False,precision=False,matched=False,trace=False,sync=False,branch_trace=False,complete=False,distal_only=False,precise_rims=False,stitched=False,ground_fit=False,compact=False):
 from mathutils import Matrix,Vector
 frames=tuple(range(276,301 if ground_fit else 307))
 from mathutils.kdtree import KDTree
 old=loader('nihang_connection519');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
 if ctx['source']['sha256']!=SOURCE:raise ValueError('DROP524_EXACT_SOURCE')
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update()
 rig=bpy.data.objects['MF coherent Nihang rig'];body,hand,bridge=[bpy.data.objects[n] for n in old.OWNERS];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];collar=bpy.data.objects['502 static local wood grip collar']
 carried=[hand,bridge,pole]+([collar] if collar.parent!=pole else [])
 raws={o.name:np.asarray([v.co[:] for v in o.data.vertices],float).copy() for o in (body,hand,bridge)}
 source_surfaces={o.name:source_surface_hash(o) for o in (body,hand,bridge)}
 base={n:np.asarray(rig.matrix_world@b.matrix,float).copy() for n,b in rig.pose.bones.items()};parent=rig.pose.bones[ARM[0]].parent.name;P0=base[parent]
 S,E,W=[base[n][:3,3] for n in ('upperarm01.L','lowerarm01.L','wrist.L')];axis=np.cross(E-S,W-E);axis/=np.linalg.norm(axis)
 bridge_world=old.points(bridge);hand_world=old.points(hand);rebases={}
 if precision:
  # Coordinate-frame normalization only, not a hand sculpt. Source masters stay
  # untouched. Keeping world-sized coordinates in a rotating local mesh caused
  # cancellation at both seals. Record the reversible translation explicitly.
  for ob in (hand,bridge):
   center=raws[ob.name].mean(0);M=np.asarray(ob.matrix_world,float).copy();T=np.eye(4);T[:3,3]=center
   ob.data.vertices.foreach_set('co',(raws[ob.name]-center).ravel());ob.data.update();ob.matrix_world=Matrix((M@T).tolist());rebases[ob.name]=center
  bpy.context.view_layer.update()
 matrices={o.name:np.asarray(o.matrix_world,float).copy() for o in carried}
 pre0=old.prejoin_index521(bpy,body);prox=np.flatnonzero(np.asarray([v.value for v in bridge.data.attributes['connection521_proximal_rim'].data],bool))
 complete_report=None;source_ids=list(range(len(pre0['points'])))
 if complete:
  counts=np.zeros(len(bridge.data.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in bridge.data.loops],int),1);edges=np.asarray([e.vertices[:] for e in bridge.data.edges],int)[counts==1]
  parts=boundary_components(edges);near=[p for p in parts if set(prox)<=set(p['indices']) and p['closed']]
  if len(parts)!=2 or len(near)!=1:raise ValueError('DROP524_COMPLETE_BRIDGE_RIMS')
  prox=np.asarray(near[0]['indices'],int);dist_complete=np.asarray(next(p['indices'] for p in parts if p is not near[0]),int)
  if len(prox)!=48 or len(dist_complete)!=501:raise ValueError('DROP524_SOURCE_TOPOLOGICAL_COUNTS')
  candidates=[]
  for part in boundary_components(pre0['boundary_edges']):
   if not part['closed'] or len(part['indices'])!=len(prox):continue
   pts=pre0['points'][part['indices']];error=np.linalg.norm(bridge_world[prox][:,None,:]-pts[None,:,:],axis=2).min(1).max()
   if error<3e-5:candidates.append(part['indices'])
  if len(candidates)!=1:raise ValueError('DROP524_ACTUAL_BODY_BOUNDARY')
  source_ids=candidates[0];group=body.modifiers['504 static welded wrist'].node_group;store=next(n for n in group.nodes if n.bl_idname=='GeometryNodeStoreNamedAttribute' and n.inputs['Name'].default_value=='connection521_proximal_rim');index_store_field(group,store,source_ids)
  tag=np.zeros(len(bridge.data.vertices),bool);tag[prox]=True;bridge.data.attributes['connection521_proximal_rim'].data.foreach_set('value',tag.tolist());bridge.data.update();complete_report=dict(old_partial=29,complete_proximal=len(prox),complete_distal=len(dist_complete),actual_body_boundary=source_ids)
 elif matched:
  group=body.modifiers['504 static welded wrist'].node_group
  store=next(n for n in group.nodes if n.bl_idname=='GeometryNodeStoreNamedAttribute' and n.inputs['Name'].default_value=='connection521_proximal_rim')
  source_ids=[];seen=set()
  def visit(node):
   if node.name in seen:return
   seen.add(node.name)
   if node.bl_idname=='ShaderNodeMath' and node.operation=='COMPARE':source_ids.append(int(node.inputs[1].default_value))
   for link in group.links:
    if link.to_node==node:visit(link.from_node)
  for link in group.links:
   if link.to_node==store and link.to_socket.name=='Value':visit(link.from_node)
  if len(source_ids)!=29 or len(set(source_ids))!=29:raise ValueError('DROP524_TAGGED_BODY_DOMAIN')
 bodytree=KDTree(len(source_ids))
 for i in source_ids:bodytree.insert(Vector(pre0['points'][i]),i)
 bodytree.balance();mates=[]
 for i in prox:
  _,j,d=bodytree.find(Vector(bridge_world[i]));mates.append(j)
  if d>3e-5:raise ValueError('DROP524_SOURCE_PROXIMAL_MATE')
 handtree=KDTree(len(hand_world))
 for i,p in enumerate(hand_world):handtree.insert(Vector(p),i)
 handtree.balance();dist=np.asarray([i for i,p in enumerate(bridge_world) if handtree.find(Vector(p))[2]<=2e-5],int)
 if complete:dist=dist_complete
 if len(prox)!=(48 if complete else 29) or not 20<=len(dist)<=800:raise ValueError('DROP524_BRIDGE_ENDPOINTS')
 if distal_only:
  # Merge only actual attachment rims, never re-weld the posed finger surface.
  # This technical POINT attribute changes no coordinates, UV or material.
  counts=np.zeros(len(hand.data.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in hand.data.loops],int),1);edges=np.asarray([e.vertices[:] for e in hand.data.edges],int)[counts==1]
  candidates=[]
  for part in boundary_components(edges):
   if not part['closed'] or len(part['indices'])!=len(dist):continue
   pts=hand_world[part['indices']];error=np.linalg.norm(bridge_world[dist][:,None,:]-pts[None,:,:],axis=2).min(1).max()
   if error<3e-5:candidates.append(part['indices'])
  if len(candidates)!=1:raise ValueError('DROP524_ACTUAL_HAND_BOUNDARY')
  for ob,ids in [(hand,candidates[0]),(bridge,dist)]:
   name='drop524_distal_attachment';attr=ob.data.attributes.new(name,'BOOLEAN','POINT');values=np.zeros(len(ob.data.vertices),bool);values[ids]=True;attr.data.foreach_set('value',values.tolist());ob.data.update()
  group=body.modifiers['504 static welded wrist'].node_group;merge=group.nodes['Merge by Distance']
  if precise_rims:merge.inputs['Distance'].default_value=2e-5
  for link in list(group.links):
   if link.to_socket==merge.inputs['Selection']:group.links.remove(link)
  field=group.nodes.new('GeometryNodeInputNamedAttribute');field.data_type='BOOLEAN';field.inputs['Name'].default_value='drop524_distal_attachment';group.links.new(next(s for s in field.outputs if s.name=='Attribute' and s.type=='BOOLEAN'),merge.inputs['Selection'])
  complete_report['distal_selection']='Actual501point hand/bridge topological rims only; no per-frame finger-surface remeshing'
  complete_report['distal_distance_m']=float(merge.inputs['Distance'].default_value)
 weight=bridge_weights(bridge_world,[e.vertices[:] for e in bridge.data.edges],prox,dist)
 carrier=None;carrier_keys=[];stitch_report=None
 if stitched:carrier,carrier_keep,stitch_report=loader('nihang_drop524_stitch').make(bpy,body,hand,bridge,prox,dist,hand_world,bridge_world,out)
 nearest=np.argmin(np.linalg.norm(bridge_world[:,None,:]-bridge_world[prox][None,:,:],axis=2),axis=1)
 group=body.modifiers['504 static welded wrist'].node_group;mask=group.nodes['Vector Math'];center0=np.asarray(mask.inputs[1].default_value,float);B0=np.asarray(body.matrix_world,float)
 if mask.operation!='DISTANCE' or mask.inputs[1].is_linked:raise ValueError('DROP524_WELD_SELECTOR')
 # Finite diagnostic: deliberate forearm45degree drop, with20degree wrist
 # compensation. No arbitrary recipe angles or transformation code admitted.
 wanted={};original={};deltas={};forearm={};bridge_pose={};ground=loader('nihang_grip475_field').ground_owned
 shaft_ev=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=shaft_ev.to_mesh()
 try:
  xyz=np.asarray([shaft_ev.matrix_world@v.co for v in mesh.vertices]);butt_rim=xyz[xyz[:,2]<xyz[:,2].min()+.002];butt=butt_rim.mean(0)
 finally:shaft_ev.to_mesh_clear()
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update();original[f]={n:rig.matrix_world@b.matrix.copy() for n,b in rig.pose.bones.items()};P=np.asarray(original[f][parent]);parentD=P@np.linalg.inv(P0);u=smooth((f-281)/19);fa,wa=drop_angles(u,compact);F=parentD@old.rigid_arc(np.radians(fa),axis,E);cw=(F@np.r_[W,1])[:3];H=old.rigid_arc(np.radians(wa),parentD[:3,:3]@axis,cw)@F;deltas[f]=H;forearm[f]=F
  wanted[f]={n:rig.matrix_world.inverted()@m for n,m in original[f].items()}
  for n in ARM:wanted[f][n]=rig.matrix_world.inverted()@Matrix(((parentD if n.startswith('upperarm') else H if n=='wrist.L' else F)@base[n]).tolist())
 pole_fit=None;extension=0.;pole_axis=matrices[pole.name][:3,2];pole_axis=pole_axis/np.linalg.norm(pole_axis)
 if ground_fit:
  def contact_point(f,d):
   cloud=(np.c_[butt_rim-pole_axis*d,np.ones(len(butt_rim))]@deltas[f].T)[:,:3]
   return cloud[np.argmin(cloud[:,2])]
  def clearance(f,d):
   p=contact_point(f,d);return float(p[2]-ground(bpy,scene,p))
  candidates=[]
  for f in frames[-6:]:
   if clearance(f,0)<.003 or clearance(f,.35)>.003:raise ValueError('DROP524_GROUND_BRACKET')
   lo,hi=0.,.35
   for _ in range(18):
    mid=(lo+hi)/2
    if clearance(f,mid)>.003:lo=mid
    else:hi=mid
   candidates.append((lo+hi)/2)
  extension=min(candidates)
  if len(shaft.data.splines)!=1 or len(shaft.data.splines[0].points)!=2:raise ValueError('DROP524_SHAFT_SOURCE_LAYOUT')
  shaft.data=shaft.data.copy()  # Never alter another spear through shared curve data.
  pts=shaft.data.splines[0].points;lower=min(pts,key=lambda p:p.co.z);upper=max(pts,key=lambda p:p.co.z);before=list(lower.co);upper_before=list(upper.co)
  lower.co.z-=extension;bpy.context.view_layer.update()
  if list(upper.co)!=upper_before:raise ValueError('DROP524_UPPER_POLE_CHANGED')
  pole_fit=dict(constant_extension_m=extension,maximum_allowed_m=.35,scope='Only fixed lower endpoint below clasp; upper spear/hand/owner matrices unchanged. No animated length change.',lower_before=before,lower_after=list(lower.co),upper_unchanged=True)
 channels,_=loader('nihang_spear436').bake_channels(rig.data.bones,wanted,list(frames),set(ARM),Matrix.LocRotScale)
 # Pose the original bridge rather than rigidly dragging its proximal rim away.
 if bridge.data.shape_keys:raise ValueError('DROP524_UNEXPECTED_BRIDGE_KEYS')
 bridge.shape_key_add(name='Basis');keys=[]
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update()
  for n in ARM:
   bone=rig.pose.bones[n];loc,quat,scale=channels[n][f-frames[0]];bone.rotation_mode='QUATERNION';bone.location=loc;bone.rotation_quaternion=quat;bone.scale=scale
   for prop in ('location','rotation_quaternion','scale'):bone.keyframe_insert(data_path=prop,frame=f,group='524initial side drop only')
  bpy.context.view_layer.update();H=deltas[f];F=forearm[f]
  for ob in carried:
   ob.rotation_mode='QUATERNION';ob.matrix_world=Matrix((H@matrices[ob.name]).tolist())
   for prop in ('location','rotation_quaternion','scale'):ob.keyframe_insert(data_path=prop,frame=f,group='524accepted rigid grip and prop')
  bpy.context.view_layer.update();pre=old.prejoin_index521(bpy,body)
  if pre['topology']!=pre0['topology'] or pre['uv']!=pre0['uv']:raise ValueError('DROP524_PREJOIN_IDENTITY')
  new_prox=pre['points'][mates][nearest];offset=bridge_world-bridge_world[prox][nearest];from_body=new_prox+offset@F[:3,:3].T;from_hand=(np.c_[bridge_world,np.ones(len(bridge_world))]@H.T)[:,:3];world=(1-weight[:,None])*from_body+weight[:,None]*from_hand
  local=(np.c_[world,np.ones(len(world))]@np.linalg.inv(H@matrices[bridge.name]).T)[:,:3];key=bridge.shape_key_add(name=f'524 posed bridge {f}');key.data.foreach_set('co',local.ravel());keys.append(key)
  if carrier:
   if not carrier.data.shape_keys:carrier.shape_key_add(name='Basis')
   key=carrier.shape_key_add(name=f'524 coherent wrist {f}');local_bridge=(np.c_[world[carrier_keep],np.ones(len(carrier_keep))]@np.linalg.inv(H@matrices[hand.name]).T)[:,:3]
   values=np.vstack([np.asarray([v.co[:] for v in hand.data.vertices]),local_bridge]);key.data.foreach_set('co',values.ravel());carrier_keys.append(key)
  center=(np.linalg.inv(np.asarray(body.matrix_world))@H@B0@np.r_[center0,1])[:3];mask.inputs[1].default_value=center;mask.inputs[1].keyframe_insert(data_path='default_value',frame=f)
 for collection in [keys,carrier_keys]:
  for i,key in enumerate(collection):
   for frame,value in [(frames[0]-1,0.),(frames[i]-1,0.),(frames[i],1.),(frames[i]+1,0.),(frames[-1]+1,0.)]:key.value=value;key.keyframe_insert(data_path='value',frame=frame)
 rows=[];boundary300=[];nearby=[];max_other=0.;max_pose=0.;max_fist=0.;max_contact=0.;max_local=0.
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update();H=deltas[f];actual_hand=old.points(hand);expected=(np.c_[hand_world,np.ones(len(hand_world))]@H.T)[:,:3];max_local=max(max_local,float(abs(actual_hand-expected).max()));max_contact=max(max_contact,float(abs(np.asarray(pole.matrix_world)-H@matrices[pole.name]).max()))
  if sync:synchronize(bpy,body,bridge)
  for n,m in original[f].items():
   if n in ARM or (n.endswith('.L') and n.startswith(('finger','metacarpal'))):continue
   max_other=max(max_other,float(abs(np.asarray(rig.matrix_world@rig.pose.bones[n].matrix)-np.asarray(m)).max()))
  for n in ARM:max_pose=max(max_pose,float(abs(np.asarray(rig.pose.bones[n].matrix)-np.asarray(wanted[f][n])).max()))
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
  try:
   pts=np.asarray([ev.matrix_world@v.co for v in me.vertices]);counts=np.zeros(len(me.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in me.loops],int),1);edges=np.asarray([e.vertices[:] for e in me.edges],int)[counts==1];wr=(H@np.r_[W,1])[:3];inside=np.linalg.norm(pts-wr,axis=1)<.085;holes=int(np.count_nonzero(np.all(inside[edges],axis=1)));tree=KDTree(len(pts))
   for i,p in enumerate(pts):tree.insert(Vector(p),i)
   tree.balance();fist=max(tree.find(Vector(p))[2] for p in actual_hand);max_fist=max(max_fist,fist)
   if f==300:
    names={g.index:g.name for g in body.vertex_groups};ids=np.unique(edges[np.all(inside[edges],axis=1)])
    for i in ids:boundary300.append(dict(vertex=int(i),point=pts[i].tolist(),groups=[(names.get(g.group,''),float(g.weight)) for g in me.vertices[int(i)].groups]))
    for ob in scene.objects:
     if ob.type!='MESH' or ob.hide_render or ob in (body,hand,bridge):continue
     bb=np.asarray([ob.matrix_world@Vector(v) for v in ob.bound_box]);lo=bb.min(0);hi=bb.max(0)
     if np.linalg.norm(np.maximum(np.maximum(lo-wr,wr-hi),0))<.16:nearby.append(dict(name=ob.name,bounds=[lo.tolist(),hi.tolist()],parent=ob.parent.name if ob.parent else None,materials=[m.name for m in ob.data.materials if m]))
  finally:ev.to_mesh_clear()
  if trace and f==300:
   pre_now=old.prejoin_index521(bpy,body);eb=bridge.evaluated_get(bpy.context.evaluated_depsgraph_get());bm=eb.to_mesh()
   try:bridge_now=np.asarray([eb.matrix_world@v.co for v in bm.vertices])
   finally:eb.to_mesh_clear()
   np.savez_compressed(out/'drop524-trace300.npz',source_bridge=bridge_world,bridge=bridge_now,source_hand=hand_world,hand=actual_hand,body_prejoin=pre_now['points'],body_final=pts,prox=prox,dist=dist,mates=np.asarray(mates),weight=weight,forearm=forearm[f],hand_delta=H,boundary_edges=edges[np.all(inside[edges],axis=1)])
   (out/'drop524-keys300.json').write_text(json.dumps(dict(values=[dict(name=k.name,value=k.value) for k in bridge.data.shape_keys.key_blocks],proximal_mate_error=float(np.linalg.norm(bridge_now[prox]-pre_now['points'][mates],axis=1).max())),indent=2)+'\n')
   if branch_trace:branches(bpy,body,out)
  bp=contact_point(f,extension) if ground_fit else (H@np.r_[butt,1])[:3];gz=ground(bpy,scene,bp);poleaxis=(H@matrices[pole.name])[:3,2];tilt=float(np.degrees(np.arccos(np.clip(poleaxis[2]/np.linalg.norm(poleaxis),-1,1))))
  rows.append(dict(frame=f,forearm_drop_deg=(65 if compact else 45)*smooth((f-281)/19),forearm_angle_deg=drop_angles(smooth((f-281)/19),compact)[0],wrist_compensation_deg=drop_angles(smooth((f-281)/19),compact)[1],spear_tilt_deg=tilt,wrist=wr.tolist(),butt=bp.tolist(),ground_z=gz,ground_owner=ground.last_hit[1],butt_clearance_m=float(bp[2]-gz),local_open_edges=holes,fist_surface_error_m=fist))
 coordinate_errors={o.name:float(abs(raws[o.name]-(np.asarray([v.co[:] for v in o.data.vertices],float)+rebases.get(o.name,np.zeros(3)))).max()) for o in (body,hand,bridge)}
 rawok=max(coordinate_errors.values())<1e-7
 surface_ok=all(source_surfaces[o.name]==source_surface_hash(o) for o in (body,hand,bridge))
 # Inspect possible legacy digit fragments; this does not hide or modify them.
 masked=body.vertex_groups[body.modifiers['502 static target original-hand mask'].vertex_group].index
 groups={g.index:g.name for g in body.vertex_groups};remnants=[]
 for v in body.data.vertices:
  if any(g.group==masked and g.weight>1e-6 for g in v.groups):continue
  digits=[(groups.get(g.group,''),float(g.weight)) for g in v.groups if groups.get(g.group,'').startswith('finger') and groups.get(g.group,'').endswith('.L') and g.weight>.25]
  if digits:remnants.append(dict(vertex=v.index,groups=digits))
 report=dict(source=ctx['source'],frames=list(frames),rows=rows,source_geometry_unchanged=rawok,other_bone_world_error=max_other,authored_pose_error=max_pose,hand_rigid_error=max_local,shaft_relative_error=max_contact,max_fist_surface_error_m=max_fist,proximal_vertices=len(prox),distal_vertices=len(dist),diagnostic_only=True,artistic_acceptance=False,flag='INVALIDATED; excluded in diagnostic full view. No new full-performance acceptance.',scope='Initial side-drop276..306only; accepted hand source coordinates and frozen performance preserved. Hoist not authored.')
 limit=output_roundoff_limit(hand_world) if matched else 1e-5
 report.update(coordinate_rebases={n:v.tolist() for n,v in rebases.items()},canonical_coordinate_errors_m=coordinate_errors,unmasked_native_digit_vertices=remnants,boundary300=boundary300,nearby_objects300=nearby,source_proximal_mates=mates,matched_tag_domain=matched,final_fist_tolerance_m=limit,complete_rim=complete_report,distal_only=distal_only,stitch=stitch_report,source_uv_materials_unchanged=surface_ok,pole_fit=pole_fit,compact_carry=compact)
 if ground_fit:
  clearances=[r['butt_clearance_m'] for r in rows];report['ground_contact']=dict(min_clearance_m=min(clearances),final_clearance_m=clearances[-1],terminal_contact_frames=[r['frame'] for r in rows[-6:] if 0<=r['butt_clearance_m']<=.006],minimum_allowed_m=-.003,maximum_terminal_rebound_m=.02)
  report['scope']='Initial side-drop276..300only; ground tap before separate hoist. Source hand and other performance preserved.'
  interface=[]
  for f in frames[-2:]:
   scene.frame_set(f);bpy.context.view_layer.update();interface.append(dict(frame=f,hand=np.asarray(hand.matrix_world).tolist(),pole=np.asarray(pole.matrix_world).tolist(),bones={n:np.asarray(rig.matrix_world@rig.pose.bones[n].matrix).tolist() for n in ARM}))
  report['next_phase_interface']=dict(source_fps=scene.render.fps,poses=interface,rule='Next hoist must preserve300pose and299to300incoming motion; no unqualified301source key inheritance.')
 (out/'drop524-trial.json').write_text(json.dumps(report,indent=2)+'\n')
 if diagnostic:
     # Failed-pose evidence only. Keep every strict guard and failure below;
     # never save or mark this failed source as an artistic prerequisite.
     scene.frame_set(300);bpy.context.view_layer.update();camera0=scene.camera
     lights0={o for o in bpy.data.objects if o.type=='LIGHT'}
     hidden=[(o,o.hide_render) for o in scene.objects if 'flag' in o.name.lower() or 'pennant' in o.name.lower()]
     for o,_ in hidden:o.hide_render=True
     scene.render.engine='BLENDER_EEVEE';scene.eevee.taa_render_samples=4
     scene.render.resolution_x=scene.render.resolution_y=640;scene.render.resolution_percentage=100
     try:
         for inspect_frame in ([276,300] if compact else [300]):
             scene.frame_set(inspect_frame);bpy.context.view_layer.update()
             for label,view in [('full','connection519_drop_full'),('reverse','connection519_chain_reverse'),('palm','connection519_palmar')]:
                 camera=loader('nihang_control').diagnostic_camera(bpy,view);scene.camera=camera
                 scene.render.filepath=str(out/(f'INTERNAL-start276-{label}.png' if inspect_frame==276 else f'INTERNAL-failed300-{label}.png'));scene.render.image_settings.file_format='PNG'
                 try:
                     bpy.ops.render.render(write_still=True)
                     if trace and label=='palm' and inspect_frame==300:
                         bpy.context.view_layer.update();corners=camera.data.view_frame(scene=scene);xmin=min(v.x for v in corners);xmax=max(v.x for v in corners);ymin=min(v.y for v in corners);ymax=max(v.y for v in corners);z=corners[0].z;hits=[]
                         for px,py in [(216,138),(264,92),(302,150),(346,370)]:
                             x=xmin+(xmax-xmin)*px/640;y=ymin+(ymax-ymin)*(1-py/640)
                             if camera.data.type=='ORTHO':origin=camera.matrix_world@Vector((x,y,0));direction=camera.matrix_world.to_3x3()@Vector((0,0,-1))
                             else:origin=camera.matrix_world.translation.copy();direction=camera.matrix_world.to_3x3()@Vector((x,y,z))
                             ok,point,normal,index,ob,mat=scene.ray_cast(bpy.context.evaluated_depsgraph_get(),origin,direction.normalized(),distance=100)
                             hits.append(dict(pixel=[px,py],hit=ok,object=ob.name if ok else None,face=int(index),point=list(point),hidden_render=ob.hide_render if ok else None))
                         (out/'drop524-ray-provenance300.json').write_text(json.dumps(hits,indent=2)+'\n')
                 finally:
                     scene.camera=camera0;data=camera.data;bpy.data.objects.remove(camera,do_unlink=True);bpy.data.cameras.remove(data)
                 for o in list(bpy.data.objects):
                     if o.type=='LIGHT' and o not in lights0:
                         data=o.data;bpy.data.objects.remove(o,do_unlink=True);bpy.data.lights.remove(data)
     finally:
         for o,hide in hidden:o.hide_render=hide
         scene.camera=camera0
 if not rawok or not surface_ok or max(max_other,max_pose,max_local,max_contact)>1e-5 or max_fist>limit or max(r['local_open_edges'] for r in rows)>0:raise ValueError('DROP524_PRESERVATION_OR_SEAM '+str(dict(other=max_other,pose=max_pose,hand=max_local,contact=max_contact,fist=max_fist,holes=max(r['local_open_edges'] for r in rows))))
 if ground_fit and (min(clearances)<-.003 or clearances[-1]>.02 or not report['ground_contact']['terminal_contact_frames']):raise ValueError('DROP524_GROUND_CONTACT '+repr(report['ground_contact']))
 rig['connection519_verified_window']='drop524-diagnostic-276:300' if ground_fit else 'drop524-diagnostic-276:306';rig['connection520_anchor_hand_center']=hand_world.mean(0).tolist();scene.frame_set(276);bpy.context.view_layer.update()
 return dict(report='drop524-trial.json',diagnostic_only=True)
