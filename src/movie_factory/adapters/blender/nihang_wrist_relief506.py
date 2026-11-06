"""Bounded static cast-relief reduction; entire actual fist/contact stays fixed."""
import hashlib,json
from pathlib import Path
import numpy as np

def smoothstep(lo,hi,x):
 t=np.clip((np.asarray(x)-lo)/(hi-lo),0.,1.);return t*t*(3.-2.*t)

def support(points,wrist,axis,shaft_xy=None):
 p=np.asarray(points,float);n=np.asarray(axis,float);n=n/np.linalg.norm(n);up=np.array([0.,0.,1.])-n*n[2]
 if np.linalg.norm(up)<.1:raise ValueError('WRIST506_TRANSVERSE_AXIS')
 up/=np.linalg.norm(up);d=p-wrist;a=d@n;h=d@up
 weight=smoothstep(-.075,-.050,a)*(1.-smoothstep(-.010,-.002,a))*(1.-smoothstep(.045,.065,h))
 if shaft_xy is not None:weight*=smoothstep(.04,.05,np.linalg.norm(p[:,:2]-np.asarray(shaft_xy),axis=1))
 return weight

def relax(points,edges,weight,pairs=100,maximum=.002):
 original=np.asarray(points,float);p=original.copy();e=np.asarray(edges,int);src=np.r_[e[:,0],e[:,1]];dst=np.r_[e[:,1],e[:,0]];degree=np.bincount(src,minlength=len(p));fixed=np.asarray(weight)==0
 if np.any((degree==0)&~fixed) or not np.isfinite(p).all():raise ValueError('WRIST506_RELAX_INPUT')
 for _ in range(pairs):
  for factor in [.5,-.53]:
   mean=np.column_stack([np.bincount(src,weights=p[dst,j],minlength=len(p)) for j in range(3)])/np.maximum(degree,1)[:,None];p+=factor*np.asarray(weight)[:,None]*(mean-p);d=p-original;length=np.linalg.norm(d,axis=1);limit=maximum*np.asarray(weight);p=original+d*np.minimum(1.,limit/np.maximum(length,1e-15))[:,None];p[fixed]=original[fixed]
 if not np.isfinite(p).all() or not np.array_equal(p[fixed],original[fixed]):raise ValueError('WRIST506_RELAX_FROZEN')
 return p

def constrained_relax(points,edges,triangles,weight):
 p=np.asarray(points,float);e=np.asarray(edges,int);tri=np.asarray(triangles,int);weights=np.array(weight,float);old=np.cross(p[tri[:,1]]-p[tri[:,0]],p[tri[:,2]]-p[tri[:,0]]);valid=np.linalg.norm(old,axis=1)>1e-12;history=[]
 for iteration in range(4):
  q=relax(p,e,weights);cross=np.cross(q[tri[:,1]]-q[tri[:,0]],q[tri[:,2]]-q[tri[:,0]]);bad=valid&(np.einsum('ij,ij->i',old,cross)<=0);history.append(dict(iteration=iteration,flipped_triangles=int(bad.sum()),selected_vertices=int((weights>0).sum())))
  if not bad.any():return q,weights,history
  distance=np.full(len(p),99);distance[np.unique(tri[bad])]=0
  for ring in range(1,7):
   touched=(distance[e[:,0]]<ring)|(distance[e[:,1]]<ring);ids=np.unique(e[touched]);distance[ids]=np.minimum(distance[ids],ring)
  taper=np.clip((distance-2)/4,0.,1.);weights=np.minimum(weights,np.asarray(weight)*taper)
 raise ValueError('WRIST506_RELIEF_FACE_FLIP_UNRESOLVED '+str(history))

def run(bpy,out,loader):
 diag=loader('nihang_wrist506');base=loader('nihang_grip_surface505');fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
 if ctx['source']['sha256']!=diag.SOURCE:raise ValueError('WRIST506_RELIEF_SOURCE')
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='Exact542local wrist relief',expected=diag.SOURCE,actual=ctx['source']['sha256'],space='source')))
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body,hand,bridge=[bpy.data.objects[n] for n in base.OBJECTS];root=Path(__file__).resolve().parents[4];path=root/diag.DATA
 if hashlib.sha256(path.read_bytes()).hexdigest()!=diag.DATA_SHA:raise ValueError('WRIST506_RELIEF_REFERENCE')
 z=np.load(path,allow_pickle=False);w=z['wrist'];axis=z['axis'];p,edges=diag.export_mesh(hand);raw=np.asarray([v.co[:] for v in hand.data.vertices]);before_bridge=np.asarray([v.co[:] for v in bridge.data.vertices]);oldmat=list(body.data.materials)
 # Actual shaft, not an inferred finger channel, defines the frozen contact area.
 ob=bpy.data.objects['leader spear shaft'].evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh()
 try:shaft_points=np.asarray([ob.matrix_world@v.co for v in me.vertices])
 finally:ob.to_mesh_clear()
 centre=shaft_points.mean(0);weight=support(p,w,axis,centre[:2]);selected=weight>0
 if selected.sum()<100:raise ValueError('WRIST506_EMPTY_SUPPORT')
 hand.data.calc_loop_triangles();tri=np.asarray([t.vertices[:] for t in hand.data.loop_triangles]);after,weight,safety_steps=constrained_relax(p,edges,tri,weight);selected=weight>0;delta=np.linalg.norm(after-p,axis=1)
 if delta.max()>.002000001:raise ValueError('WRIST506_RELIEF_DISPLACEMENT '+str(float(delta.max())))
 # Independent triangle inversion veto. Topology and protected points stay fixed.
 hand.data.calc_loop_triangles();tri=np.asarray([t.vertices[:] for t in hand.data.loop_triangles]);old_cross=np.cross(p[tri[:,1]]-p[tri[:,0]],p[tri[:,2]]-p[tri[:,0]]);new_cross=np.cross(after[tri[:,1]]-after[tri[:,0]],after[tri[:,2]]-after[tri[:,0]]);changed=np.any(selected[tri],axis=1);valid=changed&(np.linalg.norm(old_cross,axis=1)>1e-12);dots=np.einsum('ij,ij->i',old_cross,new_cross);flips=int(np.count_nonzero(valid&(dots<=0)))
 if flips:raise ValueError('WRIST506_RELIEF_FACE_FLIP '+str(flips))
 # Compare every other mesh and rig using the same digest before/after, excluding
 # only this hand's coordinate bytes (temporarily restored for that check below).
 frozen=base.geometry_digest(bpy);inv=np.linalg.inv(np.asarray(hand.matrix_world));local=(np.c_[after,np.ones(len(after))]@inv.T)[:,:3];local[~selected]=raw[~selected];hand.data.vertices.foreach_set('co',local.ravel());hand.data.update();bpy.context.view_layer.update()
 # Refresh only the changed source-hand normal attributes; bridge endpoint and
 # original body tangent references remain untouched at the fixed joined rim.
 attr=hand.data.attributes.get('505 premerge tangent reference')
 if attr is None:raise ValueError('WRIST506_NORMAL_REFERENCE_MISSING')
 normals=np.asarray([v.normal[:] for v in hand.data.vertices]);world=normals@np.linalg.inv(np.asarray(hand.matrix_world)[:3,:3]);target=world@np.asarray(body.matrix_world)[:3,:3];target/=np.maximum(np.linalg.norm(target,axis=1),1e-12)[:,None];values=np.asarray([v.vector[:] for v in attr.data]);values[selected]=target[selected];attr.data.foreach_set('vector',values.ravel());hand.data.update()
 # A real no-edit blast-radius comparison, not just a selected-vertex count.
 corrected=np.asarray([v.co[:] for v in hand.data.vertices]);hand.data.vertices.foreach_set('co',raw.ravel());hand.data.update();frozen_ok=base.geometry_digest(bpy)==frozen;hand.data.vertices.foreach_set('co',corrected.ravel());hand.data.update();bpy.context.view_layer.update();actual=np.asarray([hand.matrix_world@v.co for v in hand.data.vertices]);fixed_error=float(np.max(np.abs(corrected[~selected]-raw[~selected])));contact=np.linalg.norm(p[:,:2]-centre[:2],axis=1)<=.04;contact_error=float(np.max(np.linalg.norm(actual[contact]-p[contact],axis=1))) if contact.any() else 0.
 if not frozen_ok or fixed_error>0 or contact_error>1e-6 or not np.array_equal(before_bridge,np.asarray([v.co[:] for v in bridge.data.vertices])) or list(body.data.materials)!=oldmat:raise ValueError('WRIST506_RELIEF_PRESERVATION')
 np.savez(out/'wrist506-relief.npz',before=p,after=actual,weight=weight,axis=axis,wrist=w,shaft=centre)
 report=dict(frame=276,source=ctx['source'],diagnostic=False,selected_vertices=int(selected.sum()),maximum_displacement_m=float(delta.max()),p95_displacement_m=float(np.quantile(delta[selected],.95)),protected_coordinate_error=fixed_error,shaft_contact_error_m=contact_error,other_meshes_rig_and_bridge_unchanged=frozen_ok,materials_unchanged=list(body.data.materials)==oldmat,face_flips=flips,safety_steps=safety_steps,unbound=True,artistic_acceptance=False,method='Local100paired relaxation steps bounded2mm, fixed rim/fingers/thumb/contact and tapered protection around fragile scan triangles; changed normal references refreshed. Original material/UV/pose retained. No wrist shortening or new anatomy preset.')
 (out/'wrist506.json').write_text(json.dumps(report,indent=2)+'\n');diag.render_views(bpy,out,loader,'INTERNAL',('palmar','dorsal','axial','thumb'));return report
