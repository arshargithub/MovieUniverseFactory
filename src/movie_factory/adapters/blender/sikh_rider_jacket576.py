"""Skinned rider garment study in the two retained motorcycle cameras."""
import json
import math
from pathlib import Path

import numpy as np

SOURCE = '5345d4ff2a6293568e91991b6099840a7097349afb10ca45b89163e378b69ad4'
FILM = '.runtime/factory-native/sikh-takeoff-continuous-c7-contact-finish/scene.blend'
FILM_SHA = '025b8c839ba4dab9836fe6e0caa6a5cd97a00c0e8b5c8af1127532733f0c58da'
VIEWS = {310:(13,'approach'),311:(208,'ear reach'),312:(208,'reaching sleeve'),315:(208,'back of reaching shoulder')}


def textile(bpy, name, color, leather=False):
    mat=bpy.data.materials.new(name);mat.diffuse_color=(*color,1);mat.use_nodes=True
    nodes=mat.node_tree.nodes;link=mat.node_tree.links.new;bs=nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=.64 if leather else .87
    bs.inputs['Sheen Weight'].default_value=.025 if leather else .21
    coord=nodes.new('ShaderNodeTexCoord');noise=nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value=16;noise.inputs['Detail'].default_value=3.5
    link(coord.outputs['Generated'],noise.inputs['Vector'])
    ramp=nodes.new('ShaderNodeValToRGB')
    for element,m in zip(ramp.color_ramp.elements,(.55,1.45)):
        element.color=tuple(v*m for v in color)+(1.,)
    link(noise.outputs['Fac'],ramp.inputs[0]);link(ramp.outputs[0],bs.inputs['Base Color'])
    cloudy=nodes.new('ShaderNodeTexNoise');cloudy.inputs['Scale'].default_value=73;cloudy.inputs['Detail'].default_value=2
    link(coord.outputs['Object'],cloudy.inputs['Vector'])
    dyed=nodes.new('ShaderNodeMixRGB');dyed.blend_type='MULTIPLY';dyed.inputs[0].default_value=.55
    link(ramp.outputs[0],dyed.inputs[1]);link(cloudy.outputs['Fac'],dyed.inputs[2]);link(dyed.outputs[0],bs.inputs['Base Color'])
    weave=nodes.new('ShaderNodeTexNoise');weave.inputs['Scale'].default_value=270
    link(coord.outputs['Generated'],weave.inputs['Vector'])
    bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.16;bump.inputs['Distance'].default_value=.001
    link(weave.outputs['Fac'],bump.inputs['Height']);link(bump.outputs['Normal'],bs.inputs['Normal'])
    return mat


def build(out,root,parent,control,h,posed_fitting=None):
    import bpy
    from mathutils import Vector,Matrix,Quaternion
    from mathutils.kdtree import KDTree
    h.checked(parent,SOURCE);h.checked(root/FILM,FILM_SHA)
    topo=root/'results/sikh575-body/body-faces.json'
    h.checked(topo,'4ebc50c6e074a3ea4a699fd927468213f2769c2c550f0672999256e082554a31')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    studio=bpy.context.scene;head=bpy.data.objects['Sikh rider head']
    import importlib.util
    spec=importlib.util.spec_from_file_location('donor575',Path(__file__).with_name('sikh_rider_donor575.py'))
    donor_module=importlib.util.module_from_spec(spec);spec.loader.exec_module(donor_module)
    donor_module.fitted_jacket(bpy,root,h)
    body=bpy.data.objects['Sikh265 coherent MPFB male'];rig=bpy.data.objects[body.name+'.rig']
    # Remove only the failed derivatives from rendering. Preserve the source objects.
    old=[o for o in studio.objects if o.name.startswith('Rider donor fitting | ')]
    for o in old:o.hide_render=True
    for col in rig.users_collection:col.hide_render=False;col.hide_viewport=False
    rig.hide_set(False);body.hide_set(False);body.hide_render=True
    bones=rig.pose.bones
    hip=(bones['upperleg01.L'].head+bones['upperleg01.R'].head)*.5
    offset=Vector((0,.40,.85))-hip
    # The C329 donor is registered to the head. Transfer their relative matrices to bike metres.
    head_local=rig.matrix_world.inverted()@head.matrix_world
    body_local=rig.matrix_world.inverted()@body.matrix_world
    coordinate=Matrix.Translation(offset)
    rig.matrix_world=coordinate;head.matrix_world=coordinate@head_local
    body.matrix_world=coordinate@body_local
    bpy.context.view_layer.update()
    rig.data.pose_position='REST';bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get();neutral=body.evaluated_get(dg)
    xyz=np.array([tuple(body_local@v.co) for v in neutral.data.vertices])
    normal=np.array([tuple((body_local.to_3x3()@v.normal).normalized()) for v in neutral.data.vertices])
    original=json.loads(topo.read_text())
    skin=textile(bpy,'Rider | hand skin',(.241,.118,.064));cotton=textile(bpy,'Rider | woven umber coat',(.074,.047,.029))
    denim=textile(bpy,'Rider | dark trouser cotton',(.032,.029,.027))
    def skinmesh(name,points,faces,sources,mat):
        mesh=bpy.data.meshes.new(name);mesh.from_pydata(points,[],faces);mesh.update()
        ob=bpy.data.objects.new(name,mesh);studio.collection.objects.link(ob);ob.parent=rig
        mesh.materials.append(mat)
        groups={}
        for i,src in enumerate(sources):
            for g in body.data.vertices[int(src)].groups:
                label=body.vertex_groups[g.group].name
                if g.weight<=0 or label not in bones:continue
                if label not in groups:groups[label]=ob.vertex_groups.new(name=label)
                groups[label].add([i],g.weight,'REPLACE')
        for f in mesh.polygons:f.use_smooth=True
        deform=ob.modifiers.new('Donor deformations','ARMATURE');deform.object=rig
        deform.use_deform_preserve_volume=True
        return ob
    def subset(label,vertices,mask,mat):
        polys=[f for f in original if all(mask[i] for i in f)]
        ids=sorted({i for face in polys for i in face});indices={v:i for i,v in enumerate(ids)}
        if len(ids)<30:raise ValueError('JACKET576_EMPTY_REGION '+label)
        return skinmesh(label,vertices[ids].tolist(),[[indices[v] for v in face] for face in polys],ids,mat),ids
    x,y,z=xyz.T; span=np.abs(x)
    wrist=bones['wrist.L'].bone.head_local
    arm_axis=np.array(wrist-bones['lowerarm01.L'].bone.head_local);arm_axis/=np.linalg.norm(arm_axis)
    lateral=np.column_stack((span,y,z));from_wrist=(lateral-np.array(wrist))@arm_axis
    arm=span>.30
    sleeve=arm&(from_wrist<.009)
    torso=(span<.36)&(z>1.47)&(z<1.63)
    garment=(torso|sleeve)&(z>.865)&(z<1.635)
    ease=.014+.009*np.minimum(1,span/.33)
    # Small compressed folds accumulate near the bent elbow and waist.
    ease+=.011*np.cos(113*z+21*span)*np.exp(-((span-.38)/.087)**2)
    ease+=.003*np.cos(88*z+14*x)*np.exp(-((z-.93)/.08)**2)
    ids=sorted({i for face in original for i in face if .77<xyz[i,2]<1.65})
    spec=importlib.util.spec_from_file_location('shirt576',Path(__file__).with_name('sikh_rider_shirt576.py'))
    shirt=importlib.util.module_from_spec(spec);spec.loader.exec_module(shirt)
    if not posed_fitting:
        inset,_=subset('Riding jacket | woven chest inset',xyz+.003*normal,(span<.248)&(z>1.04)&(z<1.65),textile(bpy,'Rider | dyed linen beneath the opening',(.105,.073,.045)))
    shirt_proof=shirt.fit(bpy,root,rig,body,xyz,skinmesh,textile,h.checked,posed=bool(posed_fitting))
    if posed_fitting:
        subset('Rider | skin behind open collar',xyz,(z>1.42)&(z<1.605)&(span<.13),skin)
    subset('Rider | hands',xyz,arm&(from_wrist>-.025),skin)
    subset('Rider | seated trousers',xyz+.009*normal,(z<.92)&(z>.07),denim)
    boot=textile(bpy,'Rider | boot leather',(.047,.024,.014),True)
    for sign,side in ((1,'L'),(-1,'R')):
        ankle=bones['foot.'+side].bone.head_local
        rings=[]
        for level,rx,ry,cy in ((.014,.058,.136,-.080),(.026,.065,.144,-.079),(.046,.065,.142,-.075),(.065,.061,.130,-.073),(.09,.055,.095,-.046),(.13,.050,.063,-.014),(.19,.053,.058,-.009),(.23,.054,.055,-.008)):
            ring=[]
            for k in range(64):
                a=math.tau*k/64;c=math.cos(a);sn=math.sin(a)
                ring.append((ankle.x+rx*math.copysign(abs(c)**.77,c),ankle.y+cy+ry*math.copysign(abs(sn)**.80,sn),level))
            rings.extend(ring)
        polys=[(i*64+k,i*64+(k+1)%64,(i+1)*64+(k+1)%64,(i+1)*64+k) for i in range(7) for k in range(64)]
        polys.append(tuple(reversed(range(64))))
        shoe=skinmesh('Rider | riding boot '+side,rings,polys,[ids[0]]*len(rings),boot)
        shoe.vertex_groups.clear();shoe.vertex_groups.new(name='foot.'+side).add(list(range(len(rings))),1,'REPLACE')
    rig.data.pose_position='POSE';bpy.context.view_layer.update()
    detail={'neckline':'joined on the garment edge'}
    # Sample the shot cameras and both bike poses from the accepted edit's source.
    with bpy.data.libraries.load(str(root/FILM),link=False) as (src,dst):
        dst.scenes=[src.scenes[0]]
    film=dst.scenes[0];bpy.context.window.scene=film
    bike=bpy.data.objects['BIKE travel owner']
    members=[o for o in bike.children_recursive if o.type in ('MESH','CURVE') and not o.hide_render and not o.name.lower().startswith(('proxy','slung','gun sling','wood stock','cartridge','fitted double','fitted sling','fitted stock')) and not any(p.name.startswith('PROXY') for p in ancestors(o))]
    if not members:raise ValueError('JACKET576_MISSING_BIKE')
    if not any('adapted low drag bar' in o.name for o in members):raise ValueError('MISSING_HANDLEBAR')
    cameras={};grips={}
    for frame in (13,208):
        film.frame_set(frame);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
        local=bike.matrix_world.inverted();cam=film.camera.evaluated_get(dg)
        c=bpy.data.objects.new('Retained film camera '+str(frame),cam.data.copy());studio.collection.objects.link(c)
        c.data.animation_data_clear();c.matrix_world=local@cam.matrix_world
        cameras[str(frame)]={'name':cam.name,'lens':c.data.lens,'matrix':[list(row) for row in c.matrix_world]}
        grips[frame]={}
        for ob in members:
            e=ob.evaluated_get(dg)
            if ob.name.startswith('rubber grip'):
                midpoint=sum((Vector(corner) for corner in e.bound_box),Vector((0,0,0)))/8
                grip=local@e.matrix_world@midpoint;grips[frame]['L' if grip.x>0 else 'R']=grip
            mesh=bpy.data.meshes.new_from_object(e,depsgraph=dg)
            clone=bpy.data.objects.new('Bike fit '+str(frame)+' | '+ob.name,mesh);studio.collection.objects.link(clone)
            clone.matrix_world=local@e.matrix_world
        if frame==13:aspect=film.render.resolution_x/film.render.resolution_y
    bpy.context.window.scene=studio;bpy.data.scenes.remove(film)
    pose_witness={}
    def keypose():
        for name in moving:
            bone=bones.get(name)
            if bone:
                rotation='rotation_quaternion' if bone.rotation_mode=='QUATERNION' else 'rotation_axis_angle' if bone.rotation_mode=='AXIS_ANGLE' else 'rotation_euler'
                for attr in (rotation,'location','scale'):
                    bone.keyframe_insert(attr,frame=studio.frame_current,group=name)
    def rotate(k,q):
        b=bones[k];p=b.head.copy();b.matrix=Matrix.Translation(p)@q.to_matrix().to_4x4()@Matrix.Translation(-p)@b.matrix
        bpy.context.view_layer.update()
    def aim(k,j,target):
        p=bones[k].head.copy();rotate(k,(bones[j].head-p).rotation_difference(target-p))
    moving=[bone.name for bone in bones if bone.name.split('.')[0] in ('shoulder01','upperarm01','lowerarm01','wrist') or bone.name.startswith('finger')]
    def frozen():
        return {k:[list(r) for r in bones[k].matrix_basis] for k in moving}
    def reach(side,wrist_target,pole):
        upper='upperarm01.'+side;lower='lowerarm01.'+side;hand='wrist.'+side
        a=bones[upper].head.copy();e=bones[lower].head.copy();w=bones[hand].head.copy()
        l1=(a-e).length;l2=(e-w).length;d=(wrist_target-a).length
        if not abs(l1-l2)<d<l1+l2:raise ValueError('JACKET576_ARM_REACH '+str((side,d,l1+l2)))
        axis=(wrist_target-a).normalized();pole=Vector(pole);pole=(pole-pole.dot(axis)*axis).normalized()
        along=(l1*l1-l2*l2+d*d)/(2*d);elbow=a+axis*along+pole*math.sqrt(max(0,l1*l1-along*along))
        aim(upper,lower,elbow);aim(lower,hand,wrist_target)
    def direct(name,direction):
        bone=bones[name];rotate(name,(bone.tail-bone.head).rotation_difference(Vector(direction)))
    def on_bar(side,frame):
        sign=1 if side=='L' else -1
        g=grips[frame][side]-offset;hand='wrist.'+side;knuckle='finger3-1.'+side
        direction=Vector((0,-1,-.08)).normalized()
        top=g+Vector((0,-.006,.025))
        w=top-direction*(bones[hand].head-bones[knuckle].head).length
        reach(side,w,(sign*.7,.25,-.60));aim(hand,knuckle,top)
        for digit in (2,3,4,5):
            for phalanx,vec in enumerate(((0,-.6,-1),(0,.7,-1),(0,1,.25)),1):
                key=f'finger{digit}-{phalanx}.'+side
                if key in bones:direct(key,vec)
    studio.frame_set(13)
    for side in ('L','R'):on_bar(side,13)
    keypose();pose_witness['13']=frozen()
    studio.frame_set(208);on_bar('L',208)
    if posed_fitting:
        # The scapula travels around the rib cage as the right hand crosses
        # to the far ear. Solve the same fingertip target from that shoulder.
        sh=bones['upperarm01.R'].head.copy()
        aim('shoulder01.R','upperarm01.R',sh+Vector((.022,-.084,.024)))
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    key=crown.data.shape_keys.key_blocks['Cover tucked above left ear']
    corner=max([v.co.copy() for v in list(key.data)[-11:]],key=lambda v:v.z)
    target=rig.matrix_world.inverted()@crown.matrix_world@corner+Vector((.002,-.001,0))
    hand='wrist.R';knuckle='finger2-1.R'
    # Keep the entire palm outboard of the cheek. The fingertip alone enters
    # the space occupied by the free corner of the fabric.
    direction=Vector((-.39,.36,.85)).normalized()
    length=(bones[knuckle].head-bones[hand].head).length
    digit=sum(bones[f'finger2-{i}.R'].length for i in (1,2,3))
    top=target-direction*digit
    reach('R',top-direction*length,(-.84,-.76,-.53));aim(hand,knuckle,top)
    from mathutils import Quaternion
    axis=(bones[knuckle].head-bones[hand].head).normalized()
    across=bones['finger5-1.R'].head-bones[knuckle].head
    desired=Vector((.10,-1,.30))
    def plane(v):return (v-axis*v.dot(axis)).normalized()
    a=plane(across);b=plane(desired)
    rotate(hand,Quaternion(axis,math.atan2(axis.dot(a.cross(b)),a.dot(b))))
    for i in (1,2,3):direct(f'finger2-{i}.R',direction)
    for d in (3,4,5):
        for i,v in enumerate(((-.12,.27,.93),(-.43,.38,.38),(-.36,.09,-.38)),1):direct(f'finger{d}-{i}.R',v)
    for i,v in enumerate(((-.25,.33,.82),(-.51,.14,.76),(-.72,-.04,.47)),1):direct(f'finger1-{i}.R',v)
    keypose();pose_witness['208']=frozen()
    studio['jacket576_poses']=json.dumps(pose_witness)
    if posed_fitting:
        detail=posed_fitting(bpy,studio,rig,head,textile)
        studio.frame_set(208)
        for k,matrix in pose_witness['208'].items():
            bones[k].matrix_basis=Matrix(matrix)
        bpy.context.view_layer.update()
    error=(bones['finger2-3.R'].tail-target).length
    if error>.006:raise ValueError('JACKET576_EAR_TARGET '+str(error))
    studio['jacket576']=True;studio['jacket576_aspect']=aspect
    studio.frame_set(13);body.hide_render=True
    body.hide_set(True);rig.hide_set(False)
    for o in studio.objects:
        if o.name.startswith(('Fitting only','Fitting garment')):o.hide_render=True
    info=dict(garment=shirt_proof,tuck_world=list(target+offset),reach_error_m=error,coat_vertices=len(ids),details=detail,bike_meshes=len(members),cameras=cameras,source=FILM_SHA,aspect=aspect)
    for n,v in [('patch-evidence',info),('snapshot',h.snapshot(bpy)),('dependencies',control.dependencies(bpy,root)),('script-diagnostics',control.script_diagnostics(bpy))]:h.report(out,n+'.json',v)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']


def ancestors(o):
    while o.parent:
        o=o.parent
        yield o


def capture(out,scene,q,report,control,root,snapshot):
    import bpy
    from mathutils import Vector
    from mathutils import Matrix
    frame,label=VIEWS.get(q['frame'],(13,'front wardrobe study') if q['frame']==319 else (111,'crossing midpoint'));scene.frame_set(frame)
    rig=bpy.data.objects['Sikh265 coherent MPFB male.rig'];rig.hide_set(False)
    poses=json.loads(scene['jacket576_poses'])
    for k,m in poses.get(str(frame),{}).items():rig.pose.bones[k].matrix_basis=Matrix(m)
    bpy.context.view_layer.update()
    camera=bpy.data.objects['Retained film camera '+str(frame if frame in (13,208) else 208)]
    for o in scene.objects:
        if o.name.startswith('Bike fit '):o.hide_render=not o.name.startswith(f'Bike fit {13 if frame==13 else 208} |')
    if q['frame'] in (312,315,319,324):
        camera=bpy.data.objects.new('Wardrobe inspection',bpy.data.cameras.new('Wardrobe inspection'))
        scene.collection.objects.link(camera)
        camera.location=(1.64,-.98,1.73) if q['frame'] in (312,324) else (-1.04,1.14,1.79)
        if q['frame']==319:camera.location=(-.86,-1.60,1.65)
        camera.rotation_euler=(Vector((0,.12,1.39))-camera.location).to_track_quat('-Z','Y').to_euler()
        camera.data.lens=58
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    if scene.get('mounted_shamla578'):
        covered=q['frame'] in (311,319,328,329)
        if not covered:
            # Gauge the released cloth with the arm lowered. This is an
            # endpoint fitting, separate from the actual uncover animation.
            scene.frame_set(13)
            for k,m in poses['13'].items():rig.pose.bones[k].matrix_basis=Matrix(m)
            bpy.context.view_layer.update()
            if q['frame'] in (310,312,315,324):
                angles={310:(0,-1.75,1.57),312:(-1.36,-1.05,1.63),315:(-1.14,1.38,1.65),324:(1.25,-1.22,1.62)}
                if q['frame']==310:
                    camera=bpy.data.objects.new('Straight frontal shamla fitting',bpy.data.cameras.new('Frontal cloth fit'))
                    scene.collection.objects.link(camera)
                camera.location=angles[q['frame']]
                camera.rotation_euler=(Vector((0,.13,1.45))-camera.location).to_track_quat('-Z','Y').to_euler()
                camera.data.lens=70
        if q['frame'] in (328,329,344,345):
            import importlib.util
            f=q['frame'];tuck=f in (328,329)
            scene.frame_set(13)
            for k,m in poses['13'].items():rig.pose.bones[k].matrix_basis=Matrix(m)
            bpy.context.view_layer.update()
            camera=bpy.data.objects.new('Mounted cloth inspection',bpy.data.cameras.new('Mounted cloth inspection'))
            scene.collection.objects.link(camera)
            center=crown.matrix_world@Vector((.88,-.025,.13) if tuck else (-.75,.025,-.54))
            offset=Vector((1.,-.21,.04) if tuck else (-.97,.29,.035)).normalized()
            camera.location=center+offset*.52
            camera.rotation_euler=(center-camera.location).to_track_quat('-Z','Y').to_euler()
            camera.data.lens=69
            if f in (329,345):
                file=Path(__file__).with_name('rider_fabric578.py')
                spec=importlib.util.spec_from_file_location('mounted_cloth_inspection',file)
                mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
                mod.inspect_attachment(bpy,crown,tuck)
            label={328:'Actual opposite tuck',329:'Inspection only: actual tucked edge',344:'Actual sewn ear exit',345:'Inspection only: actual joined selvage'}[f]
        crown.data.shape_keys.key_blocks['Cover tucked above left ear'].value=float(covered)
    else:
        crown.data.shape_keys.key_blocks['Cover tucked above left ear'].value=1.
    scene.camera=camera;scene.render.engine='CYCLES';scene.cycles.samples=q['samples'];scene.cycles.use_denoising=True
    for ob in scene.objects:
        if ob.type=='LIGHT':ob.hide_render=True
    scene.world=bpy.data.worlds.new('Rider fitting studio');scene.world.use_nodes=True
    scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.14,.18,.25,1.)
    for name,loc,energy,size in [('Warm key',(-2,-3,3.6),155,1.8),('Shoulder rim',(1.5,1.3,2.5),95,1.4)]:
        data=bpy.data.lights.new(name,'AREA');data.energy=energy;data.shape='DISK';data.size=size
        light=bpy.data.objects.new(name,data);scene.collection.objects.link(light);light.location=loc
        light.rotation_euler=(Vector((0,0,1.35))-light.location).to_track_quat('-Z','Y').to_euler()
    aspect=scene['jacket576_aspect'] if q['frame'] in (310,311) else 1.
    if scene.get('mounted_shamla578') and q['frame']==310:aspect=1.
    # Keep the real camera fit and lens in its original sensor aspect.
    w=int(round(768*aspect));scene.render.resolution_x=w;scene.render.resolution_y=768;scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG';scene.render.filepath=str(out/'frame.png')
    bpy.ops.render.render(write_still=True)
    if w!=768:
        im=bpy.data.images.load(str(out/'frame.png'),check_existing=False);pixels=np.empty(w*768*4,dtype='f');im.pixels.foreach_get(pixels)
        canvas=np.zeros((768,768,4),dtype='f');canvas[:,:,3]=1;left=(768-w)//2;canvas[:,left:left+w]=pixels.reshape(768,w,4)
        im.scale(768,768);im.pixels.foreach_set(canvas.ravel());im.filepath_raw=str(out/'frame.png');im.save();bpy.data.images.remove(im)
    import hashlib
    frames=dict(frames=[dict(frame=q['frame'],source_frame=frame,view=q['view'],engine='CYCLES',samples=q['samples'],camera_matrix=[list(r) for r in camera.matrix_world],sha256=hashlib.sha256((out/'frame.png').read_bytes()).hexdigest(),purpose=label)])
    if scene.get('mounted_shamla578'):
        frames['wearing_state']='covered' if covered else 'released'
        frames['body_pose']=frame if covered else 13
    if scene.get('drape577') and not scene.get('mounted_shamla578') and q['frame'] in (315,324):
        import importlib.util
        spec=importlib.util.spec_from_file_location('drape577',Path(__file__).with_name('sikh_rider_drape577.py'))
        helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
        frames['contact_pixels']=helper.identify_contact(scene,camera,q['frame'])
    for n,v in [('frames',frames),('snapshot',snapshot),('dependencies',control.dependencies(bpy,root)),('script-diagnostics',control.script_diagnostics(bpy))]:report(out,n+'.json',v)
    return ['frame.png','snapshot.json','dependencies.json','script-diagnostics.json','frames.json']
