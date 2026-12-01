"""Apply the registered crown envelope to the two existing cloth states."""
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    source=root/'results/sikh565-crown'
    edge_fit=parent.parent.name=='sikh552-rider-face-turban-c233-planes565-dress'
    lap_fit=parent.parent.name=='sikh552-rider-face-turban-c234-fold565-dress'
    if lap_fit:
        sha='8c96d40607ebced3aa2eed59febeb0f56a4b7294eb0733464288822f4bb5ae06'
        cloth=source/'matte.png';shape=source/'diagonal-laps.npy';old='matte.png'
        h.checked(cloth,'c45f5c320a2b2c7964295ec01a6fba3ef12a84baecbd344382c5d90eaca2175e')
        h.checked(shape,'971632855fd723fc76e561f58972ab51ce167b171bde4351f10c265fa76a7135')
    elif edge_fit:
        sha='2a59c10ab19482fedf66ecdc6af97fa9c465deabee8e4900e2293672f34a4b0a'
        cloth=source/'matte.png';shape=source/'course-edges.npy';old='raked-cotton.png'
        h.checked(cloth,'c45f5c320a2b2c7964295ec01a6fba3ef12a84baecbd344382c5d90eaca2175e')
        h.checked(shape,'c46af576c35d7510adb8430d3dde2b810b11732d019558d98f1339969bb89a2b')
    elif parent.parent.name=='sikh552-rider-face-turban-c232-brow565-dress':
        sha='6f5727cb32f6b768518c91efa73722a0ce5412d53077e714b137f22e2b029573'
        cloth=source/'raked-cotton.png';shape=source/'taut.npy';old='worn-cotton.png'
        h.checked(cloth,'5d080a30232e50cc4a938407671a2804ff0316cb9dd6f2ce1f6ff73f5eed8011')
        h.checked(shape,'f18108915dd6a62997639549e89dec644620ad62d6877149f3d4fed55baed65a')
    elif parent.parent.name=='sikh552-rider-face-turban-c231-crest565-dress':
        sha='cde63cb5732398c3eb2d9de22125ac32b9b640d3eed61bde4ed3ef5fed54cc47'
        cloth=source/'worn-cotton.png';shape=source/'brow-seat.npy';old='cotton.png'
        h.checked(cloth,'35e6d5782a48521a5131ee8d4c2a7abbfd5d3249fbd92320a180c7f3b36a62fd')
        h.checked(shape,'3598429c6d5f4c67fbad80442910c5935259ff3f38a55179ec5b6bf54b9332f6')
    else:
        sha='c57543f6c1a195d013d575789e76cd4c4068599f12e99fc8929215deb84e38b9'
        cloth=source/'cotton.png';shape=source/'crest.npy';old='front-and-side.png'
        h.checked(cloth,'4503ae0385a836043f711107e3f8d8e5a6eface6f24130f6de63490edb9acfb9')
        h.checked(shape,'418ebc48d93337851962855547beb080a5d124537a281a2d63c9690530f8594a')
    h.checked(parent,sha)
    delta=np.load(shape,allow_pickle=False).reshape(-1,3)
    assert delta.shape==(175*321,3) and np.isfinite(delta).all() and np.abs(delta).max()<1.7
    if edge_fit or lap_fit:
        assert not delta[82:93].any() and not delta[140:180].any()
    else:
        assert not delta[:321].any()
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    lifts=[]
    if lap_fit:
        from mathutils import Vector
        from mathutils.bvhtree import BVHTree
        head=bpy.data.objects['Sikh rider head']
        assert np.allclose(head.matrix_world,obj.matrix_world,atol=1e-5)
        skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
        original=np.array([v.co[:] for v in obj.data.shape_keys.key_blocks[0].data],dtype='f')
        for i,point in enumerate(original[:len(delta)]+delta):
            if i<321 or (point[2]<-.20 or point[2]>1.80):continue
            x,y,z=point
            ray=Vector((float(x),float(y),0))
            if ray.length<.18:continue
            ray.normalize()
            hit=skin.ray_cast(Vector((0,0,float(z)))+3*ray,-ray,4)[0]
            if hit is None:continue
            shortage=hit.dot(ray)+.024-float(point[0]*ray.x+point[1]*ray.y)
            if shortage>0:
                delta[i]+=np.array(ray)*shortage
                lifts.append(shortage)
    for points in [key.data for key in obj.data.shape_keys.key_blocks]+[obj.data.vertices]:
        verts=np.empty((len(points),3),dtype='f')
        points.foreach_get('co',verts.ravel())
        verts[:len(delta)]+=delta
        points.foreach_set('co',verts.ravel())
    obj.data.update()
    tree=obj.data.materials[0].node_tree
    tex=next(n for n in tree.nodes if n.type=='TEX_IMAGE' and Path(n.image.filepath).name==old)
    tex.image=bpy.data.images.load(str(cloth));tex.image.pack()
    if edge_fit or lap_fit:
        inner=bpy.data.objects['Pagg | turned temple selvage']
        points=inner.data.vertices
        coords=np.empty((len(points),3),dtype='f');points.foreach_get('co',coords.ravel())
        coords.reshape(9,320,3)[:]+=delta[:320]
        points.foreach_set('co',coords.ravel());inner.data.update()
        shader=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
        shader.inputs['Specular IOR Level'].default_value=.012
        shader.inputs['Sheen Weight'].default_value=0.
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',dict(clearance_repairs=len(lifts),maximum_clearance_repair=max(lifts,default=0.),crest_displacement=delta[-161].tolist(),free_end_displacement=float(abs(delta[82:93]).max()),forehead_seam_displacement=float(abs(delta[140:180]).max()),nape_change=float(abs(delta[:321]).max())))
    h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root))
    h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
