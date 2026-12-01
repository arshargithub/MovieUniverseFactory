"""Lay an actual folded length of indigo cotton over the inner wound turn."""
import json
import numpy as np

def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    crossing=parent.parent.name=='sikh552-rider-face-turban-c246-turn565-dress'
    h.checked(parent,'42f20ca25cd5fb0af52f99d0fa848ae353f17672ec15dab79c8aa06f77d4944f' if crossing else '5b31f31db61279c6534a43ad8aa9d5dcbd9429384ca2a853e459be886e334381')
    source=root/'results/sikh565-crown'
    h.checked(source/'laid-course.npz','597be06f6ce6775e933dad6f2c7684b70965bfc89d5f31967c281c456f4796a9')
    h.checked(source/'laid-indigo.png','a579059cff0a631e496ecc181623f6abfb0dbc32f10e70cac13ae7663669d8d2')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    data=np.load(source/'laid-course.npz',allow_pickle=False)
    dirs=data['directions'].astype(float);phase=data['phase'];nr,nc=dirs.shape[:2]
    outer=np.array([v.co[:] for v in crown.data.shape_keys.key_blocks[0].data[:175*321]])
    shell=BVHTree.FromPolygons(outer.tolist(),[tuple(p.vertices) for p in crown.data.polygons[:174*320]])
    org=np.array([0.,-.08,.57])
    if crossing:
        main=bpy.data.objects['Pagg | laid outer turn with folded selvage']
        # Seat the first folded lip against its foundation. The turned edge stays
        # visible, but only a thin indigo line should appear at the high summit.
        verts=np.array([v.co[:] for v in main.data.vertices],dtype='f')
        for ix in range(nr*nc):
            vec=dirs[ix//nc,ix%nc]
            hit=shell.ray_cast(Vector(org+4*vec),Vector(-vec),4.25)[0]
            if hit is None:continue
            base=np.dot(np.array(hit)-org,vec)
            height=np.dot(verts[ix]-org,vec)-base
            if height>0:verts[ix]-=.59*height*vec
        main.data.vertices.foreach_set('co',verts.ravel());main.data.update()
        underside=main.data.materials[1].node_tree.nodes.get('Principled BSDF')
        underside.inputs['Base Color'].default_value=(.012,.016,.041,1)
        # The neighbouring lap crosses lower on the far side. It disappears
        # under the hero turn in front and is fully supported all the way around.
        dirs[:,:,0]*=-1
        rot=.15
        xx=dirs[:,:,0].copy();yy=dirs[:,:,1].copy()
        dirs[:,:,0]=np.cos(rot)*xx-np.sin(rot)*yy
        dirs[:,:,1]=np.sin(rot)*xx+np.cos(rot)*yy
        dirs[:,:,2]-=.08
        dirs/=np.linalg.norm(dirs,axis=2,keepdims=True)
    r=np.zeros((nr,nc));latitude=np.zeros_like(r)
    for i,row in enumerate(dirs):
        for j,vec in enumerate(row):
            hit,_,idx,_=shell.ray_cast(Vector(org+4*vec),Vector(-vec),4.25)
            if hit is None:continue
            r[i,j]=np.dot(np.array(hit)-org,vec);latitude[i,j]=idx//320
    good=r>.18
    # Use a slight turn under at either end and wherever the course passes the
    # actual rim. The volume underneath each visible hem is filled with cotton.
    t,u=np.mgrid[:nr,:nc];u=u/(nc-1)
    ends=ease(t/(nr*.11))*ease((nr-1-t)/(nr*.13))
    w=ends*ease((latitude-2)/9)
    lift=.015+.038*ease(u/.84)+.014*np.exp(-((u-.92)/.055)**2)
    lift+=.006*np.cos((u*2.2+t/nr*.25)*np.pi)*np.sin(u*np.pi)
    if crossing:
        w*=ease((dirs[:,:,0]-.04)/.49)
        lift*=.58
    depth=r+w*lift-(1-w)*.038
    vs=(org+depth[:,:,None]*dirs).reshape(-1,3).tolist()
    bottom=(org+(r-.026)[:,:,None]*dirs).reshape(-1,3)
    vs+=bottom.tolist()
    faces=[];materials=[];uvs=[]
    def emit(face,mat):
        faces.append(tuple(face));materials.append(mat)
        uv=[]
        for idx in face:
            i,j=divmod(idx%(nr*nc),nc);uv.append((j/(nc-1),1-i/(nr-1)))
        uvs.extend(uv)
    supported=good[:-1,:-1]&good[1:,:-1]&good[:-1,1:]&good[1:,1:]
    N=nr*nc
    for i,j in np.argwhere(supported):
        i=int(i);j=int(j);a=i*nc+j;b=a+nc
        face=[a,b,b+1,a+1]
        normal=np.cross(np.asarray(vs[b])-vs[a],np.asarray(vs[a+1])-vs[a])
        if np.dot(normal,dirs[i,j])<0:face.reverse()
        emit(face,0)
        for edge,keep in [((a,b),j==0 or not supported[i,j-1]),((b+1,a+1),j==nc-2 or not supported[i,j+1]),
                          ((a+1,a),i==0 or not supported[i-1,j]),((b,b+1),i==nr-2 or not supported[i+1,j])]:
            if keep:
                a1,a2=edge
                emit((a1,a2,a2+N,a1+N),1)
    m=bpy.data.meshes.new('Hand-laid upper lap and turned selvages')
    m.from_pydata(vs,[],faces);m.update()
    mat=bpy.data.materials.new('Indigo broadcloth | upper lap');mat.use_nodes=True
    sh=mat.node_tree.nodes.get('Principled BSDF')
    sh.inputs['Roughness'].default_value=.9;sh.inputs['Specular IOR Level'].default_value=.035
    tex=mat.node_tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(source/'laid-indigo.png'),check_existing=False);tex.image.pack()
    mat.node_tree.links.new(tex.outputs['Color'],sh.inputs['Base Color'])
    rim=bpy.data.materials.new('Indigo upper lap | turned underside');rim.use_nodes=True
    sh=rim.node_tree.nodes.get('Principled BSDF');sh.inputs['Base Color'].default_value=(.007,.009,.023,1)
    sh.inputs['Roughness'].default_value=.9;sh.inputs['Specular IOR Level'].default_value=.025
    m.materials.append(mat);m.materials.append(rim)
    m.polygons.foreach_set('material_index',np.array(materials,dtype='i'))
    m.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
    uv=m.uv_layers.new(name='Longitudinal warp and selvage')
    uv.data.foreach_set('uv',np.asarray(uvs,dtype='f').ravel())
    piece=bpy.data.objects.new('Pagg | undercrossing rear turn' if crossing else 'Pagg | laid outer turn with folded selvage',m)
    bpy.context.scene.collection.objects.link(piece);piece.parent=crown
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,outer_lap_faces=int(supported.sum()),
                 lower_crossing_present=bool(crossing),folded_return_faces=len(faces)-int(supported.sum()),wrapped_phase_radians=float(phase[-1]-phase[0]),
                 tucked_ends_below_mm_native=float(np.max((depth-r)[[0,-1]])))
    assert proof['outer_lap_faces']>4200 and proof['tucked_ends_below_mm_native']<0 and proof['folded_return_faces']>0
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
