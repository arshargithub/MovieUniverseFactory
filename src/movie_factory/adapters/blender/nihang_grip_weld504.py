"""Frame276 wrist bridge. Original body data and protected fist stay intact."""
import numpy as np

def loop_parameters(points):
    p=np.asarray(points,float);length=np.linalg.norm(np.roll(p,-1,axis=0)-p,axis=1)
    if len(p)<3 or not np.isfinite(p).all() or min(length)<=1e-9:raise ValueError('GRIP504_LOOP_PARAMETER')
    return np.r_[0.,np.cumsum(length)/length.sum()]

def angular_parameters(points,wrist,axis):
    p=np.asarray(points,float)-np.asarray(wrist,float);n=np.asarray(axis,float);n=n/np.linalg.norm(n)
    u=np.cross(n,[0.,0.,1.] if abs(n[2])<.95 else [0.,1.,0.]);u/=np.linalg.norm(u);v=np.cross(n,u)
    theta=np.unwrap(np.arctan2(p@v,p@u));a=np.r_[(theta-theta[0])/(2*np.pi),1.]
    if not np.isfinite(a).all() or min(np.diff(a))<=1e-8:raise ValueError('GRIP504_NONSTAR_RIM')
    return a

def zipper(a,b,pa=None,pb=None):
    """Triangles/quads between two ordered closed loops, outward around +axis."""
    a=list(a);b=list(b);m=len(a);n=len(b)
    if min(m,n)<3:raise ValueError('GRIP504_LOOP_SHORT')
    pa=np.linspace(0,1,m+1) if pa is None else np.asarray(pa);pb=np.linspace(0,1,n+1) if pb is None else np.asarray(pb)
    if len(pa)!=m+1 or len(pb)!=n+1 or min(np.diff(pa))<=0 or min(np.diff(pb))<=0:raise ValueError('GRIP504_ZIP_PARAMETERS')
    faces=[];i=j=0
    while i<m or j<n:
        ta=pa[i+1] if i<m else 2;tb=pb[j+1] if j<n else 2
        if abs(ta-tb)<1e-10:
            faces.append((a[i%m],b[j%n],b[(j+1)%n],a[(i+1)%m]));i+=1;j+=1
        elif ta<tb:faces.append((a[i%m],b[j%n],a[(i+1)%m]));i+=1
        else:faces.append((a[i%m],b[j%n],b[(j+1)%n]));j+=1
    return faces

def ordered_loop(edges,points,w,axis,start=None):
    adj={}
    for a,b in edges:
        adj.setdefault(int(a),[]).append(int(b));adj.setdefault(int(b),[]).append(int(a))
    if len(adj)<4 or any(len(x)!=2 for x in adj.values()):raise ValueError('GRIP504_RIM_NOT_LOOP')
    first=min(adj);ids=[first];previous=None;current=first
    while True:
        nxt=next(x for x in adj[current] if x!=previous)
        if nxt==first:break
        if nxt in ids:raise ValueError('GRIP504_RIM_MULTIPLE')
        ids.append(nxt);previous,current=current,nxt
    if len(ids)!=len(adj):raise ValueError('GRIP504_RIM_COMPONENTS')
    p=points[ids]
    # Direct polygon area, positive winding viewed from +axis.
    area=np.cross(p-w,np.roll(p-w,-1,axis=0)).sum(0)
    if area@axis<0:ids=ids[::-1]
    p=points[ids]
    if start is None:
        u=np.cross(axis,[0.,0.,1.]);u/=np.linalg.norm(u)
        k=int(np.argmax((p-w)@u))
    else:
        d=p-w;d-=np.outer(d@axis,axis);d/=np.linalg.norm(d,axis=1)[:,None];k=int(np.argmax(d@start))
    return ids[k:]+ids[:k]

def join(bpy,body,hand,wrist,axis,axis_point,out):
    import bmesh,json,hashlib
    from mathutils import Vector
    from mathutils.kdtree import KDTree
    w=np.asarray(wrist,float);n=np.asarray(axis,float);n/=np.linalg.norm(n)
    original=np.array([v.co[:] for v in body.data.vertices]);oldhand=np.array([v.co[:] for v in hand.data.vertices]);protected=((oldhand-w)@n<-.025)|(np.linalg.norm(oldhand[:,:2]-np.asarray(axis_point)[:2],axis=1)<.033)
    def sample(ob):
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
        try:
            p=np.array([ev.matrix_world@v.co for v in m.vertices]);normal=np.array([(ev.matrix_world.to_3x3().inverted().transposed()@v.normal).normalized() for v in m.vertices]);cnt=np.zeros(len(m.edges),int);ix=np.empty(len(m.loops),np.int32);m.loops.foreach_get('edge_index',ix);np.add.at(cnt,ix,1);edges=np.array([e.vertices[:] for e in m.edges],int)[cnt==1];uv=np.zeros((len(p),2));num=np.zeros(len(p))
            if not m.uv_layers.active:raise ValueError('GRIP504_UV_MISSING')
            for loop in m.loops:uv[loop.vertex_index]+=m.uv_layers.active.data[loop.index].uv;num[loop.vertex_index]+=1
            uv/=np.maximum(num,1)[:,None]
            return p,normal,edges,uv
        finally:ev.to_mesh_clear()
    before,bn,be,bu=sample(body);d=before-w;local=(np.linalg.norm(d,axis=1)<.085)&(d@n>-.01)&(d@n<.06)
    be=be[np.all(local[be],axis=1)];bi=ordered_loop(be,before,w,n);body_min=float(np.min((before[bi]-w)@n));cut=max(0.,float(np.max((oldhand[protected]-w)@n))+.002)
    (out/'weld504-preflight.json').write_text(json.dumps(dict(body_rim_vertices=len(bi),body_rim_min=body_min,cut=cut,protected_max=float(np.max((oldhand[protected]-w)@n))),indent=2)+'\n')
    if cut>=body_min-.0005 or cut>.018:raise ValueError('GRIP504_NO_SAFE_CUT '+str((cut,body_min)))
    bm=bmesh.new();bm.from_mesh(hand.data);bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=1e-7,plane_co=Vector(w+n*cut),plane_no=Vector(n),clear_outer=True,clear_inner=False);bm.normal_update();bm.to_mesh(hand.data);bm.free();hand.data.update()
    expected=hand.data.uv_layers.get('502 featureless pigment only')
    if expected is None:raise ValueError('GRIP504_PIGMENT_UV')
    hand.data.uv_layers.active_index=list(hand.data.uv_layers.keys()).index(expected.name);expected.active_render=True
    layer=hand.data.uv_layers.get('UVMap') or hand.data.uv_layers.new(name='UVMap');data=np.empty(len(expected.data)*2);expected.data.foreach_get('uv',data);layer.data.foreach_set('uv',data)
    hp,hn,he,hu=sample(hand);start=before[bi[0]]-w;start-=n*(start@n);start/=np.linalg.norm(start);hi=ordered_loop(he,hp,w,n,start)
    tree=KDTree(len(hp))
    for i,p in enumerate(hp):tree.insert(Vector(p),i)
    tree.balance();fist_error=max(tree.find(Vector(p))[2] for p in oldhand[protected])
    if fist_error>1e-6:raise ValueError('GRIP504_FIST_CHANGED '+str(fist_error))
    # Dense intermediate rings interpolate measured skin sections, not a tube preset.
    count=128;t=np.linspace(0,1,count,endpoint=False)
    def resample(ids,p,normal,uv):
        ids=np.asarray(ids);a=angular_parameters(p[ids],w,n);loop=np.r_[ids,ids[0]]
        interp=lambda q:np.column_stack([np.interp(t,a,q[loop,j]) for j in range(q.shape[1])])
        return interp(p),interp(normal),interp(uv)
    p0,n0,u0=resample(bi,before,bn,bu);p1,n1,u1=resample(hi,hp,hn,hu)
    np.savez(out/'weld504-inputs.npz',body=before[bi],body_normals=bn[bi],body_uv=bu[bi],hand=hp[hi],hand_normals=hn[hi],hand_uv=hu[hi],wrist=w,axis=n)
    points=before[bi].tolist();uvs=bu[bi].tolist();rings=[list(range(len(points)))];params=angular_parameters(before[bi],w,n);faces=[]
    for q in [.25,.5,.75]:
        ring=(1-q)*p0+q*p1
        ids=list(range(len(points),len(points)+count));points.extend(ring.tolist());uvs.extend(((1-q)*u0+q*u1).tolist());faces+=zipper(rings[-1],ids,params,np.linspace(0,1,count+1));rings.append(ids);params=np.linspace(0,1,count+1)
    ids=list(range(len(points),len(points)+len(hi)));points.extend(hp[hi].tolist());uvs.extend(hu[hi].tolist());faces+=zipper(rings[-1],ids,params,angular_parameters(hp[hi],w,n))
    pp=np.asarray(points);orientation=[]
    if not np.isfinite(pp).all():raise ValueError('GRIP504_NONFINITE_BRIDGE')
    np.savez(out/'weld504-bridge-debug.npz',points=pp,face_indices=np.array([i for f in faces for i in f]),face_lengths=np.array([len(f) for f in faces]),wrist=w,axis=n)
    for face in faces:
        poly=pp[list(face)];mid=poly.mean(0);area=np.cross(poly-mid,np.roll(poly-mid,-1,axis=0)).sum(0);rad=mid-w-n*((mid-w)@n)
        if np.linalg.norm(area)<1e-12:raise ValueError('GRIP504_BRIDGE_DEGENERATE')
        orientation.append(float(area@rad/(np.linalg.norm(area)*np.linalg.norm(rad))))
    (out/'weld504-shape-check.json').write_text(json.dumps(dict(minimum_radial_orientation=min(orientation),negative_faces=[i for i,x in enumerate(orientation) if x<-.01],correspondence='Monotonic angular correspondence on both rims',tangent_bound='Ruled interpolation, no tangent overshoot'),indent=2)+'\n')
    if min(orientation)<-.01:raise ValueError('GRIP504_BRIDGE_FOLD '+str(min(orientation)))
    mesh=bpy.data.meshes.new('504 measured wrist bridge');mesh.from_pydata(points,[],faces);mesh.update();bridge=bpy.data.objects.new('504 static wrist bridge input',mesh);hand.users_scene[0].collection.objects.link(bridge);mesh.materials.append(body.data.materials[0]);uv=mesh.uv_layers.new(name='UVMap');uv.data.foreach_set('uv',np.asarray([uvs[l.vertex_index] for l in mesh.loops]).ravel())
    for f in mesh.polygons:f.use_smooth=True
    # Join after deformation: original body mesh/rig remain byte-coordinate intact.
    group=bpy.data.node_groups.new('504 static wrist topology join','GeometryNodeTree');group.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');group.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');nodes=group.nodes;links=group.links;inp=nodes.new('NodeGroupInput');output=nodes.new('NodeGroupOutput');joinnode=nodes.new('GeometryNodeJoinGeometry');links.new(inp.outputs['Geometry'],joinnode.inputs['Geometry'])
    for ob in [hand,bridge]:
        info=nodes.new('GeometryNodeObjectInfo');info.transform_space='RELATIVE';info.inputs['Object'].default_value=ob;info.inputs['As Instance'].default_value=False;links.new(info.outputs['Geometry'],joinnode.inputs['Geometry']);ob.hide_render=True
    merge=nodes.new('GeometryNodeMergeByDistance');merge.inputs['Distance'].default_value=.00001;links.new(joinnode.outputs['Geometry'],merge.inputs['Geometry'])
    M=np.array(body.matrix_world);sing=np.linalg.svd(M[:3,:3],compute_uv=False)
    if max(sing)/min(sing)>1.001:raise ValueError('GRIP504_NONUNIFORM_BODY')
    centre=np.linalg.inv(M)@np.r_[w,1.];pos=nodes.new('GeometryNodeInputPosition');dist=nodes.new('ShaderNodeVectorMath');dist.operation='DISTANCE';dist.inputs[1].default_value=centre[:3];links.new(pos.outputs['Position'],dist.inputs[0]);sel=nodes.new('ShaderNodeMath');sel.operation='LESS_THAN';sel.inputs[1].default_value=.11/min(sing);links.new(dist.outputs['Value'],sel.inputs[0]);links.new(sel.outputs[0],merge.inputs['Selection']);links.new(merge.outputs['Geometry'],output.inputs['Geometry']);mod=body.modifiers.new('504 static welded wrist','NODES');mod.node_group=group;bpy.context.view_layer.update()
    after,an,ae,au=sample(body);tree=KDTree(len(after))
    for i,p in enumerate(after):tree.insert(Vector(p),i)
    tree.balance();frozen=before[np.linalg.norm(before-w,axis=1)>.12];outside=max(tree.find(Vector(p))[2] for p in frozen);fist_after=max(tree.find(Vector(p))[2] for p in oldhand[protected]);d=after-w;open_edges=ae[np.all(((np.linalg.norm(d,axis=1)<.09)&(d@n>-.015)&(d@n<.06))[ae],axis=1)]
    report=dict(frame=276,body_rim_vertices=len(bi),hand_rim_vertices=len(hi),bridge_vertices=len(points),bridge_faces=len(faces),minimum_radial_orientation=min(orientation),cut_projection=cut,protected_fist_vertices=int(protected.sum()),fist_cut_error=fist_error,fist_output_error=fist_after,outside_wrist_error=outside,remaining_local_boundary_edges=len(open_edges),original_body_coordinate_error=float(np.max(np.abs(np.array([v.co[:] for v in body.data.vertices])-original))),static=True,unbound=True,scope='Local post-deformation topology bridge. No moving skin binding or artistic qualification.')
    (out/'weld504.json').write_text(json.dumps(report,indent=2)+'\n')
    if outside>1e-5 or fist_after>1e-5 or len(open_edges) or report['original_body_coordinate_error']:raise ValueError('GRIP504_WELD_PROTECTION '+str(report))
    return report
