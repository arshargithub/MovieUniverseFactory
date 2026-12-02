"""Shape only the released pose of the existing C307 joined cotton panel."""
import json
import numpy as np

PARENT = '5345d4ff2a6293568e91991b6099840a7097349afb10ca45b89163e378b69ad4'
CROWN = 175 * 321


def cut(seam, rows):
    """Follow the shoulder towards the chest, storing breadth in unequal pleats."""
    t = np.linspace(0, 1, rows)[:, None]
    u = np.linspace(-.5, .5, len(seam))[None, :]
    root = seam.mean(axis=0)
    # Leave the ear depthwise, pass over the collar, and come to rest on the chest.
    # The two lower plies have different lengths. One selvage turns back on itself.
    ease = lambda v: np.clip(v, 0., 1.)**2 * (3.-2.*np.clip(v,0.,1.))
    x = root[0] - .20*ease(t/.20) - .17*ease((t-.13)/.36) + .15*ease((t-.65)/.35)
    y = root[1] - .50 * ease(t/.46)
    z = root[2] + (-4.15-root[2])*t
    width = .12 + 1.67*(.22*ease(t/.125)+.40*ease(t/.36)+.38*ease((t-.26)/.68))
    # At the native seam, x increases as y decreases. Continue its
    # handedness over the neck to avoid an edge-on, twisting cord.
    heading = -.86*(1-ease(t/.49))-.10
    plies = np.maximum(u-.22,0)*ease((t-.26)/.57)
    ends=np.linspace(-.5,.5,11)
    lower=ease((t-.10)/.48)
    # The short outer lap runs across the longer underlayer before
    # it doubles back in depth. Its hem therefore crosses the body of
    # the hanging cloth instead of only scalloping the outer contour.
    pleats=np.interp(u,ends,[-.50,-.40,-.47,-.28,-.12,-.22,.02,.19,.10,.31,.44])
    outer_lap=np.interp(u,ends,[-.50,-.30,-.095,-.15,-.47,-.25,.015,.19,.10,.31,.44])
    lap=ease((t-.10)/.39)
    layers=(1-lap)*pleats+lap*outer_lap
    transverse=width*(u*(1-lower)+layers*lower)*(.93+.07*(1-lower))
    ridge = (.5+.5*np.cos(2*np.pi*(2.25*u-.15*t+.07*np.sin(5*u+3*t))))**1.25
    relief = ease(t/.25)*(.12*ridge + .38*plies)
    hem=ease((t-.63)/.37)*np.interp(u,ends,[.48,.57,.66,.45,.035,.12,.03,-.09,.15,.04,-.075])
    surface=np.stack(np.broadcast_arrays(x+transverse*np.cos(heading), y+transverse*np.sin(heading)-relief,z+hem),axis=-1)
    hem_wrinkle=ease((t-.62)/.38)
    surface[:,:,0]+=hem_wrinkle*.018*np.sin(22*t+13*u)
    surface[:,:,2]+=hem_wrinkle*(.03*np.sin(19*u+6*t)+.016*np.sin(34*u-9*t))
    if seam[-1,0]<seam[0,0]:
        surface=surface[:,::-1].copy()
    blend=np.clip(t/.12,0,1)
    surface += (1-blend[:,:,None])*(seam-surface[0])[None,:,:]
    return surface


def fold_field(width=256, height=448):
    u,t=np.meshgrid(np.linspace(-.5,.5,width),np.linspace(0,1,height))
    # The four valleys are carried along the length of the same piece.
    # They fan below the ear and two merge as the lower selvage turns back.
    valleys=np.zeros_like(u)
    for index,center in enumerate((-.38,-.17,.08,.34)):
        axis=center+.032*np.sin(3.3*t+index)+.025*np.sin(6.8*t-1.5*index)
        dist=u-axis
        valleys+=.74*np.exp(-(dist/.029)**2)+.26*np.exp(-((dist-.028)/.056)**2)
    # Cotton compresses into small oblique buckles near its hem.
    distal=np.clip((t-.52)/.48,0.,1.)**1.5
    creases=(.5+.5*np.cos(8*u+51*t+4*np.sin(11*u+3*t)+1.5*np.sin(10*t)))**9
    grain=.045*np.sin(42*u+18*t)*np.sin(63*t-8*u)+.013*np.sin(91*u-78*t)*np.cos(35*u+175*t)
    weave=.035*np.sin(2*np.pi*(u*81+.2*np.sin(t*21)))*np.sin(t*780)
    return np.asarray(np.clip(.75-.73*valleys+weave+grain-.11*creases*distal,.07,.98),np.float32)


def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,PARENT)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:
        raise ValueError('UNTRUSTED_DRIVER')
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    form=bpy.data.objects.get('Fitting only | shoulder stand')
    if form is None:
        form_source=root/'results/sikh573-shamla/tailoring-form.json'
        h.checked(form_source,'578e179ce1ed3222177422632b63710a1c20f79ef0e5a69a525a6518baf6262c')
        source=json.loads(form_source.read_text())
        mesh=bpy.data.meshes.new('Rider shoulder fitting surface')
        mesh.from_pydata(source['vertices'],[],source['faces'])
        mesh.update()
        form=bpy.data.objects.new('Fitting only | shoulder stand',mesh)
        bpy.context.scene.collection.objects.link(form)
        form.parent=bpy.data.objects['Sikh rider head']
        for face in mesh.polygons:
            face.use_smooth=True
        material=bpy.data.materials.new('Neutral fitting canvas')
        material.diffuse_color=(.095,.075,.055,1)
        material.roughness=.95
        mesh.materials.append(material)
        bpy.context.view_layer.update()

    cloth=crown.data
    keys=cloth.shape_keys.key_blocks
    original=np.array([v.co[:] for v in keys[0].data],dtype='f')
    # Verify the actual shared boundary instead of assuming that it is still
    # the original crown row; earlier fitting passes have moved this seam.
    links={}
    for edge in cloth.edges:
        a,b=sorted(edge.vertices)
        if a<CROWN<=b:
            links[b]=a
    ordered=sorted(links)
    assert ordered==list(range(CROWN,CROWN+11))
    seam=original[[links[i] for i in ordered]]
    n=(len(original)-CROWN)//11
    assert CROWN+n*11==len(original)
    panel=cut(seam,n+1)
    bvh=BVHTree.FromObject(form,bpy.context.evaluated_depsgraph_get())
    bounds=np.full(panel.shape[:2],np.inf)
    for i,row in enumerate(panel[1:],1):
        t=i/(len(panel)-1)
        for j,point in enumerate(row):
            px,py,pz=point
            hit,*_=bvh.ray_cast(Vector((px,-4.,pz)),Vector((0,1,0)),8)
            if hit is None:
                continue
            u=j/(len(row)-1)-.5
            if seam[-1,0]<seam[0,0]:
                u=-u
            # Follow the actual slope of this shoulder. Alternating contact
            # lines let the material bridge adjacent hollows naturally.
            ridge=(.5+.5*np.cos(2*np.pi*(2.25*u-.15*t+.07*np.sin(5*u+3*t))))**1.25
            lower=min(1.,max(0.,(t-.16)/.71))
            stations=np.linspace(-.5,.5,11)
            upper=np.interp(u,stations,[.03,.04,.22,.075,.02,.24,.10,.014,.25,.115,.03])
            lower_plies=np.interp(u,stations,[.16,.24,.19,.13,.035,.075,.11,.03,.24,.105,.03])
            blend=np.clip((t-.20)/.34,0.,1.);blend=blend**2*(3.-2.*blend)
            ridge_layers=(1-blend)*upper+blend*lower_plies
            collar_pad=.083*np.exp(-((pz+1.77)/.46)**2)
            offset=.026+(.16*ridge)*(1-lower)+ridge_layers*lower+collar_pad
            weight=np.clip((-pz-1.18)/.39,0,1)
            weight=weight**2*(3-2*weight)
            point[1]=py*(1-weight)+(hit.y-offset)*weight
            bounds[i,j]=hit.y
    # Bridge the lip of the collar as a hanging textile would. Ray hits
    # alone can alternate between the front and back of this curved form.
    for col in range(panel.shape[1]):
        y=panel[:,col,1]
        smooth=y.copy()
        for i in range(1,len(y)):
            lo=max(0,i-8);hi=min(len(y),i+9)
            smooth[i]=min(y[lo:hi]+.045*np.abs(np.arange(lo,hi)-i))
        smooth=np.convolve(np.pad(smooth,(4,4),mode='edge'),np.ones(9)/9,mode='valid')
        weight=np.minimum(1.,np.arange(len(y))/10.)
        y[:]=y*(1-weight)+smooth*weight
        # Clamp to a safe clearance where a forward-facing support exists.
        margin=.022+.073*np.exp(-((panel[:,col,2]+1.77)/.46)**2)
        y[:]=np.minimum(y,bounds[:,col]-margin)
    valid=np.isfinite(bounds)&(panel[:,:,2]<-1.68)
    distances=(bounds[valid]-panel[:,:,1][valid]).tolist()
    sample=next(poly for poly in cloth.polygons if all(v>=CROWN for v in poly.vertices))
    cotton=cloth.materials[sample.material_index].copy()
    cotton.name='Shamla | relaxed and wrapped indigo cotton'
    tree=cotton.node_tree
    output=next(node for node in tree.nodes if node.type=='OUTPUT_MATERIAL' and node.is_active_output)
    wrapped=output.inputs['Surface'].links[0].from_socket
    shader=tree.nodes.new('ShaderNodeBsdfPrincipled')
    shader.inputs['Base Color'].default_value=(.015,.020,.064,1)
    shader.inputs['Roughness'].default_value=.90
    shader.inputs['Sheen Weight'].default_value=.19
    noise=cotton.node_tree.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value=250
    bump=cotton.node_tree.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value=.14
    bump.inputs['Distance'].default_value=.003
    cotton.node_tree.links.new(noise.outputs['Fac'],bump.inputs['Height'])
    cotton.node_tree.links.new(bump.outputs['Normal'],shader.inputs['Normal'])
    # Engage the actual cloth UV to carry a few longitudinal creases
    # through the silhouette folds. Crown faces retain their own mapping.
    old_uv=cloth.uv_layers.active.name
    uv=cloth.uv_layers.new(name='Shamla weave coordinates')
    join_ids={a:b for a,b in zip((links[v] for v in ordered),range(11))}
    for polygon in cloth.polygons:
        if not any(index>=CROWN for index in polygon.vertices):continue
        for idx in polygon.loop_indices:
            vi=cloth.loops[idx].vertex_index
            if vi<CROWN:row,col=0,join_ids[vi]
            else:
                row,col=divmod(vi-CROWN,11);row+=1
            uv.data[idx].uv=(col/10,row/n)
    cloth.uv_layers.active=cloth.uv_layers[old_uv]
    cloth.uv_layers[old_uv].active_render=True
    field=fold_field()
    height,width=field.shape
    im=bpy.data.images.new('Shamla fine fold relief',width,height,alpha=True)
    im.colorspace_settings.name='Non-Color'
    im.pixels.foreach_set(np.stack((field,field,field,np.ones_like(field)),axis=-1).ravel())
    im.pack()
    nodes=cotton.node_tree.nodes;link=cotton.node_tree.links.new
    uv_node=nodes.new('ShaderNodeUVMap');uv_node.uv_map=uv.name
    tex=nodes.new('ShaderNodeTexImage');tex.image=im;link(uv_node.outputs['UV'],tex.inputs['Vector'])
    dye=nodes.new('ShaderNodeValToRGB')
    dye.color_ramp.elements[0].color=(.004,.0045,.013,1)
    dye.color_ramp.elements[1].color=(.020,.027,.071,1)
    link(tex.outputs['Color'],dye.inputs['Fac']);link(dye.outputs['Color'],shader.inputs['Base Color'])
    folds=nodes.new('ShaderNodeBump');folds.inputs['Distance'].default_value=.066;folds.inputs['Strength'].default_value=.62
    link(tex.outputs['Color'],folds.inputs['Height']);link(bump.outputs['Normal'],folds.inputs['Normal']);link(folds.outputs['Normal'],shader.inputs['Normal'])
    shader.inputs['Sheen Weight'].default_value=.04
    shader.inputs['Specular IOR Level'].default_value=.23
    # The captured wrapped finish belongs to the taut face-covering pose.
    # Drive the relaxed wrinkle relief with the same native key so scrubbing
    # a shape transition also interpolates its finish, including in new files.
    tension=nodes.new('ShaderNodeMixShader')
    tension.label='Relaxed folds to wrapped cotton'
    link(shader.outputs[0],tension.inputs[1]);link(wrapped,tension.inputs[2])
    link(tension.outputs[0],output.inputs['Surface'])
    driver=tension.inputs[0].driver_add('default_value').driver
    driver.type='AVERAGE'
    variable=driver.variables.new();variable.name='wrapped';variable.type='SINGLE_PROP'
    variable.targets[0].id_type='KEY';variable.targets[0].id=cloth.shape_keys
    variable.targets[0].data_path='key_blocks["Cover tucked above left ear"].value'
    cloth.materials.append(cotton)
    for polygon in cloth.polygons:
        if any(index>=CROWN for index in polygon.vertices):
            polygon.material_index=len(cloth.materials)-1
    form_mat=form.data.materials[0]
    form_mat.use_nodes=True
    form_shader=form_mat.node_tree.nodes.get('Principled BSDF')
    form_shader.inputs['Base Color'].default_value=(.13,.10,.085,1)
    form_shader.inputs['Roughness'].default_value=.91
    released=panel[1:].astype('f').reshape(-1,3)
    changed=[]
    for key in keys:
        old=np.array([v.co[:] for v in key.data],dtype='f')
        if np.max(abs(old[CROWN:]-original[CROWN:]))<1e-5:
            old[CROWN:]=released
            key.data.foreach_set('co',old.ravel())
            changed.append(key.name)
    assert changed and len(changed)<len(keys)
    old=original.copy()
    old[CROWN:]=released
    cloth.vertices.foreach_set('co',old.ravel())
    cloth.update()
    # Use the existing tailoring form for contact review. It is not the shot costume.
    form.hide_render=False
    crown['shamla573_fitting']=True
    crown['released_shoulder555']=True
    bpy.context.view_layer.update()
    covered_points=np.asarray([v.co[:] for v in keys['Cover tucked above left ear'].data])[CROWN:].reshape(n,11,3)
    covered_panel=np.concatenate((seam[None,:,:],covered_points))
    def lengths(surface):
        return np.linalg.norm(np.diff(surface,axis=0),axis=2).sum(axis=0)
    metrics=dict(covered_path_lengths=lengths(covered_panel).tolist(),released_path_lengths=lengths(panel).tolist(),
                 covered_breadths=np.linalg.norm(np.diff(covered_panel,axis=1),axis=2).sum(axis=1).tolist(),
                 released_breadths=np.linalg.norm(np.diff(panel,axis=1),axis=2).sum(axis=1).tolist())
    report=dict(native_paths=dict(released=panel.tolist(),covered=covered_panel.tolist()),support_depths=distances,dimensions=metrics,root=seam.tolist(),edited_released_keys=changed,
                retained_other_keys=[k.name for k in keys if k.name not in changed],
                seam_edge_count=len(links),width=float(np.ptp(panel[-4,:,0])),
                projected_fall=float(seam[:,2].mean()-panel[-1,:,2].min()),
                reference='results/sikh573-shamla/references.md',support=form.name)
    for name,data in [('patch-evidence',report),('snapshot',h.snapshot(bpy)),('dependencies',control.dependencies(bpy,root)),('script-diagnostics',control.script_diagnostics(bpy))]:
        h.report(out,name+'.json',data)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
