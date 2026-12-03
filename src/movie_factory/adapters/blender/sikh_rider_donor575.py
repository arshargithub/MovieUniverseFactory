"""A seated body fitting from core MakeHuman geometry. The FaceBuilder head stays authoritative."""
import json
import math
import numpy as np

DONOR='a621515bc9e573de31c840a387d4ab45577df6b4938f094a30e41ce370812b91'
TOPOLOGY='4ebc50c6e074a3ea4a699fd927468213f2769c2c550f0672999256e082554a31'

def fitted_jacket(bpy,root,h):
    from mathutils import Vector,Matrix,Quaternion
    from mathutils.bvhtree import BVHTree
    donor=root/'.runtime/art-direction/series01-sikh265/candidate-04/character.blend'
    topology=root/'results/sikh575-body/body-faces.json'
    h.checked(donor,DONOR);h.checked(topology,TOPOLOGY)
    name='Sikh265 coherent MPFB male'
    with bpy.data.libraries.load(str(donor),link=False) as (src,dst):
        if not {name,name+'.rig'}<=set(src.objects):raise ValueError('RIDER575_MISSING_DONOR')
        dst.objects=[name,name+'.rig']
    body,rig=dst.objects
    if body.type!='MESH' or rig.type!='ARMATURE' or len(body.data.vertices)!=19158:raise ValueError('RIDER575_SOURCE')
    group=bpy.data.collections.new('Editable MPFB donor | body and armature')
    bpy.context.scene.collection.children.link(group)
    for obj in (rig,body):group.objects.link(obj)
    arm=[m for m in body.modifiers if m.type=='ARMATURE']
    if not arm or arm[0].object!=rig:raise ValueError('RIDER575_RIG_BINDING')
    # Keep vertex indices for the verified core body polygons; exclude helper
    # cages, eyes, donor head, facial hair, donor wardrobe and custom UI.
    for m in body.modifiers:
        if m.type!='ARMATURE':m.show_viewport=False;m.show_render=False
    bones=rig.pose.bones
    bpy.context.view_layer.update()
    depsgraph=bpy.context.evaluated_depsgraph_get()
    neutral=body.evaluated_get(depsgraph)
    rest=np.array([tuple(neutral.matrix_world@v.co) for v in neutral.data.vertices])
    def point(k):return bones[k].head.copy()
    def rotate(k,q):
        bone=bones[k];p=bone.head.copy()
        bone.matrix=Matrix.Translation(p)@q.to_matrix().to_4x4()@Matrix.Translation(-p)@bone.matrix
        bpy.context.view_layer.update()
    def joint(a,b,length1,length2,pole):
        d=b-a;r=d.length
        if r>length1+length2+.001 or r<abs(length1-length2)-.001:raise ValueError(f'RIDER575_UNREACHABLE {r:.4f} {length1+length2:.4f}')
        axis=d.normalized();side=(pole-pole.dot(axis)*axis).normalized()
        x=(length1**2-length2**2+r**2)/(2*r)
        return a+axis*x+side*math.sqrt(max(0,length1*length1-x*x))
    def aim(k,next_bone,wanted):
        start=point(k);rotate(k,(point(next_bone)-start).rotation_difference(wanted-start))
    def limb(top,middle,end,target,pole):
        a,e,f=point(top),point(middle),point(end)
        elbow=joint(a,target,(e-a).length,(f-e).length,Vector(pole))
        aim(top,middle,elbow);aim(middle,end,target)
        return (point(end)-target).length
    hip=(point('upperleg01.L')+point('upperleg01.R'))/2
    offset=Vector((0,.40,.85))-hip
    tilt=Quaternion((1,0,0),math.radians(15))
    rotate('spine05',tilt);rotate('neck01',tilt.inverted())
    reach={}
    for sig,lr in [(1,'L'),(-1,'R')]:
        grip=Vector((sig*.37,-.145,1.08))-offset
        # Center of a fist lies beyond the wrist joint, measured here by the
        # midpoint of wrist and second knuckle; no finger closure is claimed.
        wrist='wrist.'+lr;knuckle='finger2-1.'+lr
        palm_length=(point(knuckle)-point(wrist)).length*.56
        direction=Vector((sig*.10,-.93,-.16)).normalized()
        wrist_target=grip-direction*palm_length
        arm_err=limb('upperarm01.'+lr,'lowerarm01.'+lr,wrist,wrist_target,(sig*.7,.25,-.60))
        aim(wrist,knuckle,wrist_target+direction*(palm_length/.56))
        palm=point(wrist)+(point(knuckle)-point(wrist))*.56
        peg=Vector((sig*.27,-.16,.37))-offset
        leg_err=limb('upperleg01.'+lr,'lowerleg01.'+lr,'foot.'+lr,peg,(sig*.3,-1,.05))
        reach[lr]=dict(wrist_error_m=arm_err,palm_center_error_m=(palm-grip).length,
                       ankle_target_error_m=leg_err,grip_local_m=list(grip+offset))
    dg=bpy.context.evaluated_depsgraph_get()
    posed=body.evaluated_get(dg)
    if len(posed.data.vertices)!=19158:raise ValueError('RIDER575_TOPOLOGY_CHANGED')
    xyz=np.array([tuple(posed.matrix_world@v.co) for v in posed.data.vertices])
    normal=np.array([tuple((posed.matrix_world.to_3x3()@v.normal).normalized()) for v in posed.data.vertices])

    # Register eye spacing from the donor readback to the retained head. The
    # eye position here is a fitting landmark, not a production neck seam.
    local_eye=Vector((0,-.1351945,1.7768134))
    eye=rig.matrix_world@bones['head'].matrix@bones['head'].bone.matrix_local.inverted()@local_eye
    scale=11.4;center=np.array([0,-.91,.21])
    xyz=(xyz-np.array(eye))*scale+center
    faces=json.loads(topology.read_text())
    valid=(rest[:,2]>.94)&(rest[:,2]<1.635)&(np.abs(rest[:,0])<.51)
    upper_chest=float((rig.matrix_world@bones['neck01'].head).z)
    posed_z=(xyz[:,2]-center[2])/scale+eye.z
    valid &= posed_z < upper_chest+.005
    kept=[tuple(f) for f in faces if all(valid[i] for i in f)]
    if not 1300<len(kept)<11000:raise ValueError(f'RIDER575_SHIRT_REGION {len(kept)}')
    # Cut the garment from the actual posed surface with wearing ease over
    # deltoids, upper arms and chest. Its edges define the sleeve and neckline.
    side=np.minimum(1,np.abs(rest[:,0])/.30);z=rest[:,2]
    ease=(.013+.007*side+.007*np.exp(-((z-1.30)/.14)**2))*scale
    folds=.018*np.sin(45*z+18*rest[:,0])*np.sin(42*rest[:,0]-13*z)
    garment_points=xyz+(ease+folds)[:,None]*normal
    def surface(title,vertices,faces,col):
        mesh=bpy.data.meshes.new(title);mesh.from_pydata(vertices,[],faces);mesh.update()
        obj=bpy.data.objects.new(title,mesh);bpy.context.scene.collection.objects.link(obj)
        obj.parent=bpy.data.objects['Sikh rider head']
        for poly in mesh.polygons:poly.use_smooth=True
        mat=bpy.data.materials.new(title);mat.use_nodes=True
        nt=mat.node_tree;bs=nt.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.92
        tex=nt.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=18
        ramp=nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].color=tuple(.62*c for c in col)+(1,)
        ramp.color_ramp.elements[1].color=tuple(1.42*c for c in col)+(1,)
        nt.links.new(tex.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],bs.inputs['Base Color']);mesh.materials.append(mat)
        return obj
    ids=np.unique(np.concatenate(kept));mapping={v:i for i,v in enumerate(ids)}
    shell=surface('Rider donor fitting | riding coat',garment_points[ids].tolist(),[[mapping[v] for v in f] for f in kept],(.055,.036,.025))
    bvh=BVHTree.FromPolygons(garment_points[ids].tolist(),[[mapping[v] for v in f] for f in kept])
    # Construct the collar between measured neck and shoulder contours so
    # the FaceBuilder neck cut cannot appear as a jagged skin-colored lip.
    head=bpy.data.objects['Sikh rider head']
    neck=BVHTree.FromPolygons([tuple(v.co) for v in head.data.vertices],
                              [tuple(p.vertices) for p in head.data.polygons])
    band=[]
    for k in range(96):
        a=2*math.pi*k/96;direction=Vector((math.cos(a),math.sin(a),0))
        z=-1.30+.10*math.sin(a)
        origin=Vector((0,.05,z))
        pt=neck.ray_cast(origin+direction*3,-direction,6)[0]
        radius=(pt-origin).dot(direction) if pt is not None else .65
        radius=max(.45,min(1.10,radius))+.075
        top=origin+direction*radius
        # Intersect the neckline with the garment gradually around its sweep.
        contact_pt=None
        for extra in np.linspace(.07,.67,24):
            pos=origin+direction*(radius+float(extra))
            hit=bvh.ray_cast(Vector((pos.x,pos.y,z+.15)),Vector((0,0,-1)),.95)[0]
            if hit is not None:
                contact_pt=hit;break
        if contact_pt is None:contact_pt=top+direction*.26+Vector((0,0,-.69))
        base=contact_pt+direction*.065+Vector((0,0,-.03))
        band.append([tuple(top.lerp(base,j/5)+direction*(.037*math.sin(math.pi*j/5))) for j in range(6)])
    ring_faces=[(k*6+j,((k+1)%96)*6+j,((k+1)%96)*6+j+1,k*6+j+1) for k in range(96) for j in range(5)]
    collar=surface('Rider donor fitting | joined collar',np.asarray(band).reshape(-1,3).tolist(),ring_faces,(.032,.026,.021))
    placed={}
    for title,x0,x1,width,col,offset_y in [
        ('Cross collar',.58,-1.02,.33,(.071,.052,.038),.045),
        ('Under collar',-.57,.63,.24,(.041,.032,.027),.023),
        ('Diagonal leather belt',-1.22,1.62,.27,(.096,.050,.024),.075)]:
        verts=[];polys=[];miss=0
        for i in range(70):
            t=i/69; xx=x0+(x1-x0)*t
            top=-2.02 if title=='Diagonal leather belt' else -1.92
            zz=top+(-6.11-top)*t
            for j in range(7):
                u=j/6-.5;x=xx+2*width*u
                hit=bvh.ray_cast(Vector((x,-6,zz)),Vector((0,1,0)),14)[0]
                if hit is None:verts.append(None);miss+=1
                else:verts.append((x,hit.y-offset_y-.018*(1-4*u*u),zz))
            if i:
                for j in range(6):
                    q=(7*(i-1)+j,7*i+j,7*i+j+1,7*(i-1)+j+1)
                    if all(verts[k] is not None for k in q):polys.append(q)
        kept_ids=sorted({v for f in polys for v in f});index={v:i for i,v in enumerate(kept_ids)}
        if not polys:raise ValueError('RIDER575_COLLAR_MISSING')
        surface('Rider donor fitting | '+title,[verts[v] for v in kept_ids],[[index[v] for v in f] for f in polys],col)
        placed[title]=dict(faces=len(polys),samples_outside_coat=miss)
    group.hide_render=True
    for obj in (rig,body):obj.hide_render=True;obj.hide_set(True)
    # Enforce the neck cut in posed space, independent of neutral blend shapes.
    if max(garment_points[ids,2])>(upper_chest-eye.z)*scale+center[2]+.31:
        raise ValueError('RIDER575_SHIRT_OVER_FACE')
    proof={'landmarks':{},'pose_surface':{},'nominal_bike_offset':list(offset)}
    for lr in ('L','R'):
        for joint_name in ('upperarm01','lowerarm01','wrist','upperleg01','lowerleg01','foot'):
            proof['landmarks'][joint_name+'.'+lr]=list(point(joint_name+'.'+lr)+offset)
    for tag,data in [('points',(xyz-center)/scale+np.array(eye)+np.array(offset)),
                     ('polygons',faces)]:
        proof['pose_surface'][tag]=np.asarray(data).round(5).tolist() if tag=='points' else data
    # Exact saved diagnostic is drawn from the posed donor only. It must not
    # be mistaken for an image of the film outfit, head, or actual motorcycle.
    grid=json.loads((root/'results/sikh575-body/shoulder-pattern.json').read_text())
    # Translate whole material rows along the front axis. Transverse edge
    # lengths and the shared ear attachment are invariant under this move.
    release=np.array(grid['released'])
    target=np.zeros(len(release));supported=np.zeros(len(release),dtype=bool)
    for i,row in enumerate(release):
        if i<20:continue
        gaps=[]
        for x,y,z in row:
            hit=bvh.ray_cast(Vector((x,-6,z)),Vector((0,1,0)),12)[0]
            if hit is not None:gaps.append(hit.y-y)
        if gaps:
            target[i]=min(gaps)-.055;supported[i]=True
    if supported.any():
        ids=np.where(supported)[0]
        target=np.interp(np.arange(len(target)),[0,*ids],[0,*target[ids]])
        target=np.convolve(np.pad(target,3,mode='edge'),np.ones(7)/7,mode='valid')
        target*=np.clip((np.arange(len(target))-17)/13,0.,1.)
        for i in range(1,len(target)):
            target[i]=np.clip(target[i],target[i-1]-.038,target[i-1]+.038)
        # Any tight turn at the shoulder needs clearance even between samples.
        release[:,:,1]+=target[:,None]
    grid['released']=release.tolist()
    contact={}
    for state in ('released','covered'):
        pts=np.asarray(grid[state],dtype=float)
        rows,cols=pts.shape[:2]
        quads=[(i*cols+j,(i+1)*cols+j,(i+1)*cols+j+1,i*cols+j+1)
               for i in range(rows-1) for j in range(cols-1)]
        fabric=BVHTree.FromPolygons(pts.reshape(-1,3).tolist(),quads)
        contact[state]={'crossed_garment_faces':len(set(f for f,_ in bvh.overlap(fabric)))}
    source_to_head=Matrix.Translation(Vector(center))@Matrix.Scale(scale,4)@Matrix.Translation(-eye)
    registration=bpy.data.objects['Sikh rider head'].matrix_world@source_to_head
    # Move each imported root once. Applying the same delta to an armature and
    # its already-parented body would apply the registration twice.
    imported=(rig,body)
    worlds={o.name:o.matrix_world.copy() for o in imported}
    for obj in imported:
        if obj.parent not in imported:obj.matrix_world=registration@worlds[obj.name]
    bpy.context.view_layer.update()
    return_proof=proof
    return dict(source=DONOR,body_vertices=len(body.data.vertices),core_body_faces=len(faces),bones=len(rig.data.bones),
                adjusted_release=grid['released'],diagnostic=return_proof,cloth_intersection=contact, seated_pose=reach,world_eyes=list(eye),registration_scale=scale,shirt_faces=len(kept),lapels=placed,
                qualifications='One static fitting with posed donor rig retained. Shell derived in this pose only. Actual controls and glove contact through motion, skinned jacket, neck seam, and visual approval remain open.')
