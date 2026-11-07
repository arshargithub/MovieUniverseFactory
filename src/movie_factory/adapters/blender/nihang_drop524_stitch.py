"""Source-preserving, explicit topology stitch; no spatial finger remeshing."""
import json
import numpy as np

def ordered_cycle(edges):
 adj={}
 for a,b in edges:
  adj.setdefault(int(a),[]).append(int(b));adj.setdefault(int(b),[]).append(int(a))
 if not adj or any(len(v)!=2 for v in adj.values()):raise ValueError('STITCH524_NOT_CLOSED_LOOP')
 first=min(adj);out=[first];prev=None;cur=first
 while True:
  nxt=next(v for v in adj[cur] if v!=prev)
  if nxt==first:break
  if nxt in out:raise ValueError('STITCH524_CYCLE')
  out.append(nxt);prev,cur=cur,nxt
 if len(out)!=len(adj):raise ValueError('STITCH524_MULTIPLE_LOOPS')
 return np.asarray(out,int)

def cyclic_match(source,target):
 source,target=np.asarray(source,float),np.asarray(target,float)
 if source.shape!=target.shape or source.ndim!=2 or source.shape[1]!=3:raise ValueError('STITCH524_MATCH_SHAPE')
 best=None
 for order in (np.arange(len(target)),np.arange(len(target))[::-1]):
  for shift in range(len(target)):
   ids=np.roll(order,shift);d=np.linalg.norm(source-target[ids],axis=1);score=float((d*d).sum())
   if best is None or score<best[0]:best=(score,ids,float(d.max()))
 return best[1],best[2]

def make(bpy,body,hand,bridge,prox,dist,hand_world,bridge_world,out):
 from mathutils import Matrix
 # Native topological boundary sets, not the old partial numerical repair tag.
 counts=np.zeros(len(hand.data.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in hand.data.loops],int),1);he=np.asarray([e.vertices[:] for e in hand.data.edges],int)[counts==1]
 subset=he
 # hand has a single open wrist loop; prove this instead of assuming it.
 hi=ordered_cycle(subset)
 if len(hi)!=len(dist):raise ValueError('STITCH524_HAND_RIM_COUNT')
 be=np.asarray([e.vertices[:] for e in bridge.data.edges],int);bi=ordered_cycle(be[np.all(np.isin(be,dist),axis=1)])
 match,error=cyclic_match(bridge_world[bi],hand_world[hi])
 if error>3e-5:raise ValueError('STITCH524_SOURCE_ENDPOINT_ERROR')
 n=len(hand.data.vertices);keep=np.asarray([i for i in range(len(bridge.data.vertices)) if i not in set(dist)],int)
 mapping={int(b):int(h) for b,h in zip(bi,hi[match])};mapping.update({int(v):n+i for i,v in enumerate(keep)})
 M=np.asarray(hand.matrix_world,float);inv=np.linalg.inv(M);local=np.vstack([np.asarray([v.co[:] for v in hand.data.vertices]),(np.c_[bridge_world[keep],np.ones(len(keep))]@inv.T)[:,:3]])
 faces=[tuple(p.vertices) for p in hand.data.polygons]+[tuple(mapping[int(v)] for v in p.vertices) for p in bridge.data.polygons]
 if any(len(set(f))!=len(f) for f in faces):raise ValueError('STITCH524_DEGENERATE_MAPPING')
 mesh=bpy.data.meshes.new('524 fixed fist and articulated wrist');mesh.from_pydata(local,[],faces);mesh.update()
 ob=bpy.data.objects.new('524 coherent spear hand and wrist carrier',mesh);hand.users_scene[0].collection.objects.link(ob);ob.parent=hand;ob.matrix_parent_inverse=Matrix.Identity(4);ob.matrix_basis=Matrix.Identity(4);ob.hide_render=True
 for mat in [*hand.data.materials,*bridge.data.materials]:mesh.materials.append(mat)
 hp=len(hand.data.polygons)
 for i,p in enumerate(mesh.polygons):
  original=hand.data.polygons[i] if i<hp else bridge.data.polygons[i-hp];p.use_smooth=original.use_smooth;p.material_index=original.material_index+(0 if i<hp else len(hand.data.materials))
 hl=len(hand.data.loops)
 for layer in hand.data.uv_layers:
  uv=mesh.uv_layers.new(name=layer.name);a=np.asarray([v.uv[:] for v in layer.data]);b=np.asarray([v.uv[:] for v in bridge.data.uv_layers.active.data]);uv.data.foreach_set('uv',np.vstack([a,b]).ravel())
  uv.active_render=layer.active_render
 if hand.data.uv_layers.active:mesh.uv_layers.active_index=list(mesh.uv_layers.keys()).index(hand.data.uv_layers.active.name)
 name='505 premerge tangent reference';a=hand.data.attributes[name];b=bridge.data.attributes[name];attr=mesh.attributes.new(name,'FLOAT_VECTOR','POINT');attr.data.foreach_set('vector',np.vstack([np.asarray([v.vector[:] for v in a.data]),np.asarray([v.vector[:] for v in b.data])[keep]]).ravel())
 tag=mesh.attributes.new('connection521_proximal_rim','BOOLEAN','POINT');values=np.zeros(len(local),bool);values[[mapping[int(i)] for i in prox]]=True;tag.data.foreach_set('value',values.tolist());mesh.update()
 edge_count=np.zeros(len(mesh.edges),int);np.add.at(edge_count,np.asarray([l.edge_index for l in mesh.loops],int),1);boundary=np.asarray([e.vertices[:] for e in mesh.edges],int)[edge_count==1];expected={mapping[int(i)] for i in prox}
 if set(np.unique(boundary))!=expected or len(boundary)!=len(prox):raise ValueError('STITCH524_ONLY_PROXIMAL_BOUNDARY')
 g=body.modifiers['504 static welded wrist'].node_group
 infos=[x for x in g.nodes if x.bl_idname=='GeometryNodeObjectInfo'];hinfo=next(x for x in infos if x.inputs['Object'].default_value==hand);binfo=next(x for x in infos if x.inputs['Object'].default_value==bridge);hinfo.inputs['Object'].default_value=ob
 for link in list(g.links):
  if link.from_node==binfo and link.to_node.bl_idname=='GeometryNodeJoinGeometry':g.links.remove(link)
 g.nodes['Merge by Distance'].mute=True
 report=dict(source_hand_vertices=n,source_bridge_vertices=len(bridge.data.vertices),stitched_vertices=len(local),distal_shared_vertices=len(dist),only_open_proximal_vertices=len(prox),source_endpoint_error_m=error,original_hand_geometry_edited=False,original_hand_materials_uv_edited=False,per_frame_distal_merge=False)
 (out/'drop524-stitch.json').write_text(json.dumps(report,indent=2)+'\n');bpy.context.view_layer.update()
 return ob,keep,report
