"""Fit asymmetric folded lips in radial depth without inverting the surface."""
import json
import numpy as np
import importlib.util
from pathlib import Path


def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    fair=parent.parent.name=='sikh552-rider-face-turban-c244-lapform565-dress'
    h.checked(parent,'f7e268b43d276b3a1b2ddcb024600f1f9f1fcf507310fd8a273e320e7e2d6f97' if fair else '91bd15c8aff0d29b1a20d0d8ee0a41d7525ade2ba70a17f6df752b5f93bd8ee2')
    source=root/'results/sikh565-crown'
    for name,sha in [('radial-laps.npy','760c786a71cfc8022a327486c28be367e4240378fc71fb3438e59d924faf4b7e'),
                     ('rebound-cotton.npy','53da8f1405d0e61bee4f244d95836d5da3f1ec2e1f6a0180e356869e5615071b'),
                     ('indigo-guide.npz','be93265be04af951e1bca6d783e5c702c496e5ac823259068a767ab703994fdb')]:
        h.checked(source/name,sha)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    head=bpy.data.objects['Sikh rider head'];skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    mesh=obj.data;keys=mesh.shape_keys.key_blocks
    poses=[]
    for key in keys:
        p=np.empty((len(key.data),3),dtype='f');key.data.foreach_get('co',p.ravel());poses.append(p)
    n=175*321;grid=poses[0][:n].reshape(175,321,3).astype(float)
    form=grid[:,:320]
    if fair:
        readback=root/'.runtime/factory-native/sikh552-rider-face-turban-c243-shell565-dress/crown-shell-readback.npz'
        h.checked(readback,'2c3a1583f46139d5591cfb9b774bf0cd345756229ba23fafec3c793739280962')
        h.checked(source/'fair-radial.npy','43f2477a84bb371634c2845cae41483f8068c0af960287d7a10978bb1c202e73')
        form=np.load(readback,allow_pickle=False)['radial'].astype(float)
    origin=np.array([0,-.08,.57]);ray=form-origin
    radius=np.linalg.norm(ray,axis=2);ray/=radius[:,:,None]
    depth=radius+np.load(source/('fair-radial.npy' if fair else 'radial-laps.npy'),allow_pickle=False)
    moved_for_skin=0
    for i in range(2,175):
        for j in range(320):
            v=ray[i,j];hit=skin.ray_cast(Vector(origin+v*3.45),Vector(-v),3.6)[0]
            if hit is None:continue
            required=np.dot(np.asarray(hit)-origin,v)+.035
            if required>depth[i,j]:
                depth[i,j]=required;moved_for_skin+=1
    new=origin+ray*depth[:,:,None]
    delta=np.concatenate([new,new[:,:1]],axis=1)-grid
    delta[0]=0
    for key,p in zip(keys,poses):
        p[:n]+=delta.reshape(-1,3);key.data.foreach_set('co',p.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel());mesh.update()
    # The regular shell ends in a small open ring. Close its visible pinhole
    # with a tucked bit of the same cotton, keeping all existing UVs and keys.
    ring=new[-1];top=ring.mean(axis=0);top[2]+=.005
    if fair:
        top_obj=bpy.data.objects['Pagg | folded top return']
        cap=top_obj.data;cap.vertices.foreach_set('co',np.vstack([ring,top]).astype('f').ravel());cap.update()
    else:
        cap=bpy.data.meshes.new('Cotton return across the crown opening')
        cap.from_pydata(np.vstack([ring,top]).tolist(),[],[(i,(i+1)%320,320) for i in range(320)])
        cap.materials.append(mesh.materials[0])
        uv=cap.uv_layers.new(name='Same indigo cotton')
        for i,face in enumerate(cap.polygons):
            face.use_smooth=True
            for k,coord in zip(face.loop_indices,[(i/320*.8,.9994),((i+1)/320*.8,.9994),((i+.5)/320*.8,.9998)]):
                uv.data[k].uv=coord
        cap.update();top_obj=bpy.data.objects.new('Pagg | folded top return',cap);bpy.context.scene.collection.objects.link(top_obj);top_obj.parent=obj
    def sibling(name):
        spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
    garment=sibling('sikh_rider_textile565')
    atlas=garment.atlas(out,poses[0][:n].reshape(175,321,3),np.load(source/'indigo-guide.npz',allow_pickle=False),
                        np.load(source/'rebound-cotton.npy',allow_pickle=False),side_limited=True)
    nodes=mesh.materials[0].node_tree.nodes
    tex=next(k for k in nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='worn-indigo.png')
    tex.image=bpy.data.images.load(str(atlas),check_existing=False);tex.image.pack()
    # The rebuilt physical edges can carry light naturally. Reduce the broad
    # normal blend previously used for the crumpled panel trial.
    mix=next(k for k in nodes if k.type=='MIX_SHADER');mix.inputs[0].default_value=.27
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,final_inward=sibling('sikh_rider_shell565').turns(new,origin),
                 skin_clearance_points=moved_for_skin,top_closed_triangles=len(cap.polygons),joined_top_gap=float(abs(ring-new[-1]).max()))
    assert proof['final_inward']==0
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
