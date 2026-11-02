"""Anatomical-direction controls: A/B are geometric sides, NOT assumed palms."""
import importlib.util,json
import numpy as np
from pathlib import Path
VIEWS={f'hand433_{s}_{v}' for s in ('L','R') for v in ('A','B','edge')}

def validate(e):
    if set(e)!={'kind','target','state','side'} or e['kind']!='mounted_hand433_control' or e['target']!='mounted leader':raise ValueError('HAND433_FIELDS')
    if (e['state'],e['side']) not in {('inspect','BOTH'),('rest','R'),('rest','L')}:raise ValueError('HAND433_SCOPE')
    return e

def run(bpy,out,e):
    validate(e)
    from mathutils import Matrix
    spec=importlib.util.spec_from_file_location('hand433_support',Path(__file__).with_name('nihang_support.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);scene=m.select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];saved=scene.frame_current;report=dict(scope='Diagnostic source/control only; no palm/dorsum semantic qualification or artist PASS.',recipe=e,markers={k:rig.get(k) for k in ['grip363','hand363','gesture353','integrate353']},hands={})
    def mx(x):return [list(r) for r in x]
    for side in ('R','L'):
        ns=[n for n in rig.data.bones.keys() if n.endswith('.'+side) and n.startswith(('wrist','finger','metacarpal'))];b=rig.data.bones;across=(b['finger2-1.'+side].head_local-b['finger5-1.'+side].head_local).normalized();long=(b['finger3-1.'+side].head_local-b['wrist.'+side].head_local).normalized();n=across.cross(long).normalized();rows=[]
        for f in [294,303,314,333,350,367]:
            scene.frame_set(f);bpy.context.view_layer.update();rows.append(dict(frame=f,bones={name:dict(matrix=mx(rig.pose.bones[name].matrix),basis=mx(rig.pose.bones[name].matrix_basis),head=list(rig.pose.bones[name].head),tail=list(rig.pose.bones[name].tail)) for name in ns}))
        report['hands'][side]=dict(orientation='UNVERIFIED: A=across cross longitudinal, B=-A; neither is called palm until independent landmark/reference check.',axis_across=list(across),axis_longitudinal=list(long),candidate_normal_A=list(n),rest={name:dict(matrix=mx(b[name].matrix_local),head=list(b[name].head_local),tail=list(b[name].tail_local),parent=b[name].parent.name if b[name].parent else None) for name in ns},samples=rows)
    # Actual shaft and evaluated skin controls, sampled before neutral edits.
    # Distances are geometry evidence, not automatic grip/artistic approval.
    report['spear_surface_controls']=[]
    shaft=bpy.data.objects['leader spear shaft'];body=bpy.data.objects['MF coherent Nihang body']
    for frame in [294,303,314,333,350,367]:
        scene.frame_set(frame);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
        obj=shaft.evaluated_get(dg);mesh=obj.to_mesh()
        try:points=np.asarray([tuple(obj.matrix_world@v.co) for v in mesh.vertices],dtype=float)
        finally:obj.to_mesh_clear()
        center=points.mean(axis=0);_,_,vt=np.linalg.svd(points-center,full_matrices=False);axis=vt[0];axial=(points-center)@axis;radial=np.linalg.norm((points-center)-axial[:,None]*axis,axis=1);radius=float(np.median(radial));lo,hi=float(axial.min()),float(axial.max())
        ev=body.evaluated_get(dg);mesh=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg);digits={}
        try:
            for digit in range(1,6):
                groups={g.index for g in body.vertex_groups if g.name.startswith(f'finger{digit}-') and g.name.endswith('.L')}
                pts=np.asarray([tuple(ev.matrix_world@v.co) for v in mesh.vertices if sum(g.weight for g in v.groups if g.group in groups)>.3],dtype=float)
                if len(pts)==0:raise ValueError('HAND433_DIGIT_REGION_MISSING')
                d=pts-center;t=d@axis;sd=np.linalg.norm(d-t[:,None]*axis,axis=1)-radius;inside=(t>lo)&(t<hi)
                digits[str(digit)]=dict(vertices=len(pts),min_radial_surface_distance=float(sd[inside].min()) if inside.any() else None,vertices_inside_shaft_3mm=int(((sd<-.003)&inside).sum()),nearest_absolute_surface_distance=float(np.abs(sd[inside]).min()) if inside.any() else None)
        finally:ev.to_mesh_clear()
        report['spear_surface_controls'].append(dict(frame=frame,axis=list(axis),center=list(center),shaft_radius=radius,shaft_length=hi-lo,digits=digits,scope='PCA cylinder radial vertex check; not exact end-cap/contact/volume or grip acceptance.'))
    if e['state']=='inspect':
        report['right_hand_horse_clearance454']=horse_clearance454(bpy,scene)
    scene.frame_set(333);bpy.context.view_layer.update()
    if e['state']=='rest':
        side=e['side'];names=[n for n in rig.pose.bones.keys() if n.endswith('.'+side) and n.startswith(('finger','metacarpal'))]
        for name in names:
            pb=rig.pose.bones[name];pb.rotation_mode='QUATERNION';pb.matrix_basis=Matrix.Identity(4)
            for prop in ('location','rotation_quaternion','scale'):pb.keyframe_insert(prop,frame=333)
        bpy.context.view_layer.update();report['rest_control']=dict(side=side,bones=names,frame=333,scope='Only diagnostic derivative: source wrist retained, finger/metacarpal basis reset to native neutral. Not a production grip or source master.')
    scene.frame_set(333 if e['state']=='rest' else saved);bpy.context.view_layer.update();(out/'hand433.json').write_text(json.dumps(report,indent=2)+'\n');return dict(report='hand433.json',scope=report['scope'],state=e['state'],side=e['side'])


def parity454(counts):
    """Three finite, agreeing ray counts; disagreement is explicitly unknown."""
    if len(counts)!=3 or any(type(x) is not int or x<0 for x in counts):return None
    votes=[x%2 for x in counts]
    return bool(votes[0]) if len(set(votes))==1 else None


def ray_counts454(tree,p):
    from mathutils import Vector
    counts=[]
    for axis in [(1,.137,.071),(.193,1,.113),(.233,.173,1)]:
        direction=Vector(axis).normalized();origin=p.copy();n=0
        for _ in range(64):
            hit,_,_,_=tree.ray_cast(origin,direction,100.)
            if hit is None:counts.append(n);break
            n+=1;origin=hit+direction*1e-5
        else:counts.append(-1)
    return counts


def winding471(vertices,triangles,point):
    """Independent closed oriented triangle solid-angle check; unknown stays unknown."""
    v=np.asarray(vertices,dtype=float)[np.asarray(triangles,dtype=int)]-np.asarray(point,dtype=float)
    lengths=np.linalg.norm(v,axis=2)
    if not np.isfinite(lengths).all() or (lengths<1e-9).any():return dict(winding=None,inside=None)
    a,b,c=v[:,0],v[:,1],v[:,2];la,lb,lc=lengths.T
    numerator=np.einsum('ij,ij->i',a,np.cross(b,c))
    denominator=la*lb*lc+np.einsum('ij,ij->i',a,b)*lc+np.einsum('ij,ij->i',b,c)*la+np.einsum('ij,ij->i',c,a)*lb
    w=float(np.sum(2*np.arctan2(numerator,denominator))/(4*np.pi))
    vote=False if abs(w)<1e-6 else True if abs(abs(w)-1)<1e-6 else None
    return dict(winding=w,inside=vote)


def horse_clearance454(bpy,scene,frames=(294,303,314,333,350,367),side='R',resolve_winding=False):
    """Read-only evaluated geometry diagnostic; never an automatic contact pass."""
    if side not in {'R','L'}:raise ValueError('CLEARANCE454_SIDE')
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    cube=[Vector(v) for v in [(-1,-1,-1),(-1,-1,1),(-1,1,-1),(-1,1,1),
                            (1,-1,-1),(1,-1,1),(1,1,-1),(1,1,1)]]
    control=BVHTree.FromPolygons(cube,[(0,1,3,2),(4,6,7,5),(0,4,5,1),
                                     (2,3,7,6),(0,2,6,4),(1,5,7,3)])
    calibration=[]
    for point,expected in [((.13,.17,.19),True),((2,.2,.3),False)]:
        counts=ray_counts454(control,Vector(point));actual=parity454(counts)
        if actual is not expected:raise ValueError('CLEARANCE454_CALIBRATION')
        calibration.append(dict(point=point,expected_inside=expected,counts=counts,actual_inside=actual))
    if resolve_winding:
        faces=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
        ts=[t for a,b,c,d in faces for t in [(a,b,c),(a,c,d)]]
        for row in calibration:
            row['winding_control']=winding471(cube,ts,row['point'])
            if row['winding_control']['inside'] is not row['expected_inside']:raise ValueError('WINDING471_CALIBRATION')
    scale=float(scene.unit_settings.scale_length)
    if not np.isfinite(scale) or scale<=0:raise ValueError('CLEARANCE454_SCALE')
    horse=bpy.data.objects['horse'];body=bpy.data.objects['MF coherent Nihang body']
    groups={g.index for g in body.vertex_groups if g.name.endswith('.'+side) and
            g.name.startswith(('wrist','finger','metacarpal'))}
    if not groups:raise ValueError('CLEARANCE454_HAND_GROUPS')
    rows=[]
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
        ev=horse.evaluated_get(dg);mesh=ev.to_mesh()
        try:
            vertices=[ev.matrix_world@v.co for v in mesh.vertices]
            faces=[tuple(p.vertices) for p in mesh.polygons]
            edges={}
            for face in faces:
                for a,z in zip(face,face[1:]+face[:1]):
                    k=tuple(sorted((a,z)));edges[k]=edges.get(k,0)+1
            manifold=all(n==2 for n in edges.values())
            tree=BVHTree.FromPolygons(vertices,faces)
            mesh.calc_loop_triangles();triangles=[tuple(t.vertices) for t in mesh.loop_triangles] if resolve_winding else []
        finally:ev.to_mesh_clear()
        ev=body.evaluated_get(dg);mesh=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
        try:points=[(v.index,ev.matrix_world@v.co) for v in mesh.vertices
                    if sum(g.weight for g in v.groups if g.group in groups)>.3]
        finally:ev.to_mesh_clear()
        if not points:raise ValueError('CLEARANCE454_EVALUATED_HAND')
        inside=[];ambiguous=0;minimum=None;resolved=[];unresolved=0
        for index,p in points:
            nearest,normal,face,distance=tree.find_nearest(p)
            if nearest is None:raise ValueError('CLEARANCE454_EMPTY_HORSE')
            minimum=distance*scale if minimum is None else min(minimum,distance*scale)
            counts=ray_counts454(tree,p)
            vote=parity454(counts)
            if vote is None:
                ambiguous+=1
                if resolve_winding and manifold and distance*scale>.003:
                    w=winding471(vertices,triangles,p);vote=w['inside'];resolved.append(dict(vertex=index,ray_counts=counts,**w))
                if vote is None:unresolved+=1
            if vote and distance*scale>.003:
                inside.append(dict(vertex=index,depth_m=distance*scale,point=list(p),nearest=list(nearest)))
        rows.append(dict(frame=f,hand_vertices=len(points),horse_vertices=len(vertices),
            closed_manifold=manifold,boundary_edges=sum(n==1 for n in edges.values()),
            nonmanifold_edges=sum(n>2 for n in edges.values()),ambiguous_vertices=ambiguous,
            consistent_inside_over_3mm=len(inside),nearest_surface_m=minimum,
            deepest=sorted(inside,key=lambda x:-x['depth_m'])[:5],
            **(dict(winding_resolutions=resolved,unresolved_after_winding=unresolved) if resolve_winding else {})))
    return dict(scope='World-meter evaluated '+side+'hand/horse query only; three agreeing ray parities. '+
        ('Ambiguous points farther than3mm use independently calibrated closed-mesh solid angles; raw ray ambiguity retained. ' if resolve_winding else '')+
        'Open/nonmanifold mesh or disagreement limits inference. No anatomical/contact/art PASS.',
        source_scene_scale_length=scale,coordinate_points='Blender world units; distances use scene scale_length',calibration=calibration,rows=rows)

def camera(bpy,view):
    from mathutils import Vector,Matrix
    if view not in VIEWS:raise ValueError('HAND433_VIEW')
    _,side,which=view.split('_');scene=bpy.context.scene;rig=bpy.data.objects['MF coherent Nihang rig'];body=bpy.data.objects['MF coherent Nihang body'];bones=rig.data.bones;wrist=rig.pose.bones['wrist.'+side];mapping=rig.matrix_world@wrist.matrix@bones['wrist.'+side].matrix_local.inverted();across=(bones['finger2-1.'+side].head_local-bones['finger5-1.'+side].head_local).normalized();long=(bones['finger3-1.'+side].head_local-bones['wrist.'+side].head_local).normalized();normal=across.cross(long).normalized();target=mapping@(bones['wrist.'+side].head_local+long*.09);world_long=(mapping.to_3x3()@long).normalized();axis=mapping.to_3x3()@({'A':normal,'B':-normal,'edge':across}[which]);location=target+axis.normalized()*.8
    # Isolate the evaluated hand, preserving the actual deformed surface. The
    # isolated view cannot establish prop/cloth clearance; context is separate.
    dg=bpy.context.evaluated_depsgraph_get();ev=body.evaluated_get(dg);mesh=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg);groups={g.index for g in body.vertex_groups if g.name.endswith('.'+side) and g.name.startswith(('wrist','finger','metacarpal'))}
    try:
        ids={v.index for v in mesh.vertices if sum(g.weight for g in v.groups if g.group in groups)>.15};faces=[list(p.vertices) for p in mesh.polygons if all(i in ids for i in p.vertices)];used=sorted({i for f in faces for i in f});remap={a:i for i,a in enumerate(used)}
        if len(faces)<30:raise ValueError('HAND433_EVALUATED_REGION')
        data=bpy.data.meshes.new('433 isolated hand temporary');data.from_pydata([tuple(ev.matrix_world@mesh.vertices[i].co) for i in used],[],[[remap[i] for i in f] for f in faces]);data.update()
    finally:ev.to_mesh_clear()
    # Visibility tracks can override hide_render at render evaluation. Isolate
    # by temporary collection unlinking, after evaluated skin has been copied.
    # This derivative is never saved; cleanup restores exact memberships.
    def collections(c):
        return [c]+[z for child in c.children for z in collections(child)]
    owned=set(collections(scene.collection));saved={}
    for source in list(scene.objects):
        memberships=[c for c in source.users_collection if c in owned]
        saved[source.name]=[c.name for c in memberships]
        for c in memberships:c.objects.unlink(source)
    ob=bpy.data.objects.new(data.name,data);scene.collection.objects.link(ob)
    for p in data.polygons:p.use_smooth=True
    mat=bpy.data.materials.new('433 clay temporary');mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.45,.39,.32,1);bs.inputs['Roughness'].default_value=.8;data.materials.append(mat)
    cd=bpy.data.cameras.new('433 camera temporary');cd.type='ORTHO';cd.ortho_scale=.34;cam=bpy.data.objects.new(cd.name,cd);scene.collection.objects.link(cam);z=(location-target).normalized();y=(world_long-z*world_long.dot(z)).normalized();x=y.cross(z).normalized();cam.matrix_world=Matrix(((x.x,y.x,z.x,location.x),(x.y,y.y,z.y,location.y),(x.z,y.z,z.z,location.z),(0,0,0,1)))
    for sign,power in [(1,45),(-1,20)]:
        light=bpy.data.lights.new('433 light temporary','AREA');light.energy=power;light.size=.45;obj=bpy.data.objects.new(light.name,light);scene.collection.objects.link(obj);obj.location=location+world_long*.18+(mapping.to_3x3()@across)*(.22*sign);obj.rotation_euler=(target-obj.location).to_track_quat('-Z','Y').to_euler()
    scene['hand433_hidden_restore']=json.dumps(saved);return cam

def cleanup(bpy):
    scene=bpy.context.scene;saved=json.loads(scene.get('hand433_hidden_restore','{}'))
    for name,cols in saved.items():
        if name not in bpy.data.objects:raise ValueError('HAND433_RESTORE_OBJECT_MISSING')
        for colname in cols:
            col=scene.collection if colname==scene.collection.name else bpy.data.collections.get(colname)
            if col is None:raise ValueError('HAND433_RESTORE_COLLECTION_MISSING')
            if name not in col.objects:col.objects.link(bpy.data.objects[name])
    for ob in list(bpy.data.objects):
        if ob.name.startswith(('433 isolated hand temporary','433 light temporary')):
            data=ob.data;bpy.data.objects.remove(ob,do_unlink=True)
            if data.users==0:
                (bpy.data.meshes if isinstance(data,bpy.types.Mesh) else bpy.data.lights).remove(data)
    for mat in list(bpy.data.materials):
        if mat.name.startswith('433 clay temporary') and mat.users==0:bpy.data.materials.remove(mat)
    if 'hand433_hidden_restore' in scene:del scene['hand433_hidden_restore']
