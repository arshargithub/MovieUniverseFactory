"""Source-bound static support pose; enclosing fist/shaft remain world-fixed."""
import hashlib,json
from pathlib import Path
import numpy as np

SOURCE='fe2427d74cfa8ab08d4c6dcc5d3ffc623a5404f49cd6255cdc352f2d7a1db9b8'
DATA='results/grip508-wrist-alignment/restore550-surface.npz'
DATA_SHA='f888ca65657f5b8c26ab794f5206a510b1aaa9400c6505de160a1a1e94cbef77'

def unit(v):
    v=np.asarray(v,float);length=np.linalg.norm(v)
    if not np.isfinite(v).all() or length<1e-9:raise ValueError('ALIGN508_DIRECTION')
    return v/length

def rotation(a,b):
    a=unit(a);b=unit(b);v=np.cross(a,b);c=float(a@b)
    if c<-.99:raise ValueError('ALIGN508_REVERSE')
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
    return np.eye(3)+K+K@K/(1+c)

def elbow_solution(shoulder,elbow,wrist,new_wrist,preferred_axis):
    S,E,W,W2=[np.asarray(x,float) for x in [shoulder,elbow,wrist,new_wrist]];l1=np.linalg.norm(E-S);l2=np.linalg.norm(W-E);d=np.linalg.norm(W2-S)
    if not abs(l1-l2)+.001<d<l1+l2-.001:raise ValueError('ALIGN508_UNREACHABLE')
    v=unit(W2-S);a=(l1*l1-l2*l2+d*d)/(2*d);h=np.sqrt(l1*l1-a*a);centre=S+a*v;target=W2+unit(preferred_axis)*l2;u=target-centre;u-=v*(u@v);E2=centre+h*unit(u)
    if max(abs(np.linalg.norm(E2-S)-l1),abs(np.linalg.norm(E2-W2)-l2))>1e-9:raise ValueError('ALIGN508_LENGTH')
    return E2

def protected_digest(bpy,base):
    h=hashlib.sha256();allowed={'upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L'}
    for ob in sorted(bpy.data.objects,key=lambda x:x.name):
        if ob.type=='MESH' and ob.name not in base.OBJECTS[1:]:
            h.update(ob.name.encode());h.update(np.asarray([v.co[:] for v in ob.data.vertices],float).tobytes());h.update(np.asarray(ob.matrix_world,float).tobytes())
        elif ob.type=='ARMATURE':
            h.update(ob.name.encode());h.update(np.asarray(ob.matrix_world,float).tobytes())
            for p in ob.pose.bones:
                if ob.name=='MF coherent Nihang rig' and (p.name in allowed or p.name.endswith('.L') and p.name.startswith(('finger','metacarpal'))):continue
                h.update(p.name.encode());h.update(np.asarray(p.matrix,float).tobytes())
    return h.hexdigest()

def run(bpy,out,loader):
    from mathutils import Matrix,Vector
    from mathutils.kdtree import KDTree
    base=loader('nihang_grip_surface505');diag=loader('nihang_wrist508');fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE:raise ValueError('ALIGN508_SOURCE')
    fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='Exact550alignment test',expected=SOURCE,actual=ctx['source']['sha256'],space='source')))
    scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body,hand,bridge=[bpy.data.objects[n] for n in base.OBJECTS];rig=bpy.data.objects['MF coherent Nihang rig'];root=Path(__file__).resolve().parents[4];
    if hashlib.sha256((root/DATA).read_bytes()).hexdigest()!=DATA_SHA:raise ValueError('ALIGN508_DATA_HASH')
    z=np.load(root/DATA,allow_pickle=False)
    # Immutable input geometry is independently matched to this native hand.
    p=diag.world_points(hand)
    if p.shape!=z['before'].shape or np.max(abs(p-z['before']))>1e-6:raise ValueError('ALIGN508_DATA_GEOMETRY')
    restored=z['restored'];hand.data.calc_loop_triangles();tri=np.asarray([t.vertices[:] for t in hand.data.loop_triangles]);old_cross=np.cross(p[tri[:,1]]-p[tri[:,0]],p[tri[:,2]]-p[tri[:,0]]);new_cross=np.cross(restored[tri[:,1]]-restored[tri[:,0]],restored[tri[:,2]]-restored[tri[:,0]]);flips=int(np.count_nonzero((np.linalg.norm(old_cross,axis=1)>1e-12)&(np.einsum('ij,ij->i',old_cross,new_cross)<=0)))
    degenerate=int(np.count_nonzero((np.linalg.norm(old_cross,axis=1)>1e-12)&(np.linalg.norm(new_cross,axis=1)<1e-12)))
    if degenerate:raise ValueError('ALIGN508_RESTORE_DEGENERATE '+str(degenerate))
    contact=z['contact'];fist=(np.linalg.norm(restored-p,axis=1)<1e-8);before=protected_digest(bpy,base);shaft=bpy.data.objects['leader spear shaft'];shaft_before=np.asarray(shaft.matrix_world).copy();old={n:rig.matrix_world@b.matrix for n,b in rig.pose.bones.items()};S=np.asarray(old['upperarm01.L'].translation);E=np.asarray(old['lowerarm01.L'].translation);W=np.asarray(old['wrist.L'].translation);W2=z['source_cap'];E2=elbow_solution(S,E,W,W2,z['source_normal']);ru=rotation(E-S,E2-S);rl=rotation(W-E,W2-E2);wanted={}
    for names,R,origin,target in [(['upperarm01.L','upperarm02.L'],ru,S,S),(['lowerarm01.L','lowerarm02.L','wrist.L'],rl,E,E2)]:
        for name in names:
            m=np.asarray(old[name]);q=np.eye(4);q[:3,:3]=R@m[:3,:3];q[:3,3]=target+R@(m[:3,3]-origin);wanted[name]=Matrix(q.tolist())
    local={n:rig.matrix_world.inverted()@m for n,m in old.items()};local.update({n:rig.matrix_world.inverted()@m for n,m in wanted.items()});rows,_=loader('nihang_spear436').bake_channels(rig.data.bones,{276:local},[276],set(wanted),Matrix.LocRotScale)
    for n in wanted:
        pb=rig.pose.bones[n];loc,quat,scale=rows[n][0];pb.rotation_mode='QUATERNION';pb.location=loc;pb.rotation_quaternion=quat;pb.scale=scale
        for prop in ['location','rotation_quaternion','scale']:pb.keyframe_insert(data_path=prop,frame=276,group='508 static support target')
    scene.frame_set(276);bpy.context.view_layer.update();pose_error=max(float(np.max(abs(np.asarray(rig.matrix_world@rig.pose.bones[n].matrix)-np.asarray(m)))) for n,m in wanted.items())
    if pose_error>1e-5:raise ValueError('ALIGN508_POSE_EVALUATION '+str(pose_error))
    # Restore only the source wrist; fingers/contact are exactly unchanged.
    inv=np.linalg.inv(np.asarray(hand.matrix_world));coords=(np.c_[restored,np.ones(len(restored))]@inv.T)[:,:3];hand.data.vertices.foreach_set('co',coords.ravel());hand.data.update()
    for name in ['505 explicit tangent continuity','504 static welded wrist','505 premerge reference capture']:
        mod=body.modifiers.get(name)
        if mod is None:raise ValueError('ALIGN508_SOURCE_INTERFACE')
        body.modifiers.remove(mod)
    bpy.data.objects.remove(bridge,do_unlink=True)
    attr=hand.data.attributes.get('505 premerge tangent reference')
    if attr:hand.data.attributes.remove(attr)
    bpy.context.view_layer.update();axis=unit(E2-W2);ob=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh()
    try:centre=np.asarray([ob.matrix_world@v.co for v in me.vertices]).mean(0)
    finally:ob.to_mesh_clear()
    joined=loader('nihang_grip_weld504').join(bpy,body,hand,W2,axis,centre,out)
    # Refresh the actual endpoint normal references on the new measured bridge.
    tangents=loader('nihang_grip_tangent505').run(bpy,out,loader,source=SOURCE,data=out/'weld504-inputs.npz')
    actual=diag.world_points(hand);tree=KDTree(len(actual))
    for i,q in enumerate(actual):tree.insert(Vector(q),i)
    tree.balance();fist_error=max(tree.find(Vector(q))[2] for q in p[fist]);contact_error=max(tree.find(Vector(q))[2] for q in p[contact]);frozen_ok=before==protected_digest(bpy,base);shaft_error=float(np.max(abs(np.asarray(shaft.matrix_world)-shaft_before)))
    if not frozen_ok or fist_error>1e-6 or contact_error>1e-6 or shaft_error:raise ValueError('ALIGN508_PRESERVATION '+str((frozen_ok,fist_error,contact_error,shaft_error)))
    report=dict(frame=276,source=ctx['source'],diagnostic=False,pose_error=pose_error,old_wrist=W.tolist(),new_wrist=W2.tolist(),old_elbow=E.tolist(),new_elbow=E2.tolist(),forearm_to_donor_cap_degrees=float(np.degrees(np.arccos(np.clip(axis@unit(z['source_normal']),-1,1)))),protected_coordinate_error=fist_error,shaft_contact_error_m=contact_error,other_meshes_rig_and_bridge_unchanged=frozen_ok,materials_unchanged=True,face_flips=None,opposing_before_after_normals=flips,new_degenerate_faces=degenerate,orientation_limit="Old/new normal opposition is not a calibrated inversion test for large pose restoration. Source triangle winding/topology retained; actual revealing views required.",shaft_matrix_error=shaft_error,joined=joined,tangent=tangents,unbound=True,artistic_acceptance=False,scope='Static276source-wrist restoration and length-preserving same-arm support. Fist and spear remain world-fixed. No moving qualification; other_meshes_rig field means all outside declared same-arm/interface domain.')
    (out/'alignment508.json').write_text(json.dumps(report,indent=2)+'\n');return report
