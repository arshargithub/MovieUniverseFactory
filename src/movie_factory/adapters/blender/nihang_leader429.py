"""Closed leader-control inventory; no caller code, paths or scene edits."""
import hashlib
import json
import numpy as np


def validate(edit):
    if edit != {'kind':'mounted_leader429_inspect','target':'mounted leader'}:
        raise ValueError('LEADER429_INSPECT_FIELDS')


def inspect(bpy, out, edit):
    validate(edit)
    from mathutils import Vector
    scene=bpy.context.scene; saved=(scene.frame_current,scene.frame_subframe)
    rig=bpy.data.objects['MF coherent Nihang rig'];root=bpy.data.objects['mounted leader']
    horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner']
    wanted=('pelvis','hips','spine01','spine02','spine03','neck','head','eye.L','eye.R',
            'clavicle.L','clavicle.R','upperarm01.L','upperarm01.R','lowerarm01.L',
            'lowerarm01.R','wrist.L','wrist.R','finger3-1.L','finger3-1.R',
            'finger3-2.L','finger3-2.R','upperleg01.L','upperleg01.R','foot.L','foot.R')
    names=[n for n in wanted if n in rig.pose.bones]
    def rows(mx):return [list(r) for r in mx]
    objects=sorted(set([root,rig,pole]+list(root.children_recursive)+list(pole.children_recursive)),key=lambda o:o.name)
    result=dict(scope='Read-only current leader/pole/hand/seat owner inventory. No geometry, material, action, visibility or camera edits.',objects={},bones={},samples=[],horse_pose_hashes={})
    for o in objects:
        d=dict(type=o.type,parent=o.parent.name if o.parent else None,parent_type=o.parent_type,parent_bone=o.parent_bone,hidden=o.hide_render,action=o.animation_data.action.name if o.animation_data and o.animation_data.action else None,modifiers=[dict(type=m.type,object=getattr(getattr(m,'object',None),'name',None)) for m in o.modifiers])
        if o.type=='MESH':d.update(vertices=len(o.data.vertices),uv_layers=list(o.data.uv_layers.keys()),shape_keys=len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0,materials=[m.name if m else None for m in o.data.materials])
        result['objects'][o.name]=d
    for b in rig.data.bones:
        result['bones'][b.name]=dict(parent=b.parent.name if b.parent else None,head=list(b.head_local),tail=list(b.tail_local),matrix=rows(b.matrix_local),deform=b.use_deform)
    shaft=bpy.data.objects['leader spear shaft']
    try:
        for f in range(252,392):
            scene.frame_set(f);bpy.context.view_layer.update()
            payload=np.array([horse.matrix_world[:]]+[b.matrix[:] for b in horse.pose.bones],dtype='<f4').tobytes()
            result['horse_pose_hashes'][str(f)]=hashlib.sha256(payload).hexdigest()
            if f not in {252,275,276,283,294,298,300,303,306,310,314,320,327,333,339,343,350,367,368,391}:continue
            dg=bpy.context.evaluated_depsgraph_get();ev=shaft.evaluated_get(dg);mesh=ev.to_mesh()
            try:
                pts=[ev.matrix_world@v.co for v in mesh.vertices];lo=min(pts,key=lambda p:p.z);hi=max(pts,key=lambda p:p.z)
                ends=dict(low=list(lo),high=list(hi),length=(hi-lo).length)
            finally:ev.to_mesh_clear()
            result['samples'].append(dict(frame=f,root=rows(root.matrix_world),rig=rows(rig.matrix_world),pole=rows(pole.matrix_world),shaft=ends,bones={n:dict(head=list(rig.matrix_world@rig.pose.bones[n].head),tail=list(rig.matrix_world@rig.pose.bones[n].tail),basis=rows(rig.pose.bones[n].matrix_basis),matrix=rows(rig.pose.bones[n].matrix)) for n in names},visible_pad_owners=[o.name for o in bpy.data.objects if not o.hide_render and any(x in o.name.lower() for x in ('contact-solved saddle','fitted saddle blanket','saddle pad'))]))
    finally:
        scene.frame_set(saved[0],subframe=saved[1]);bpy.context.view_layer.update()
    p=out/'leader429-inventory.json';p.write_text(json.dumps(result,indent=2)+'\n')
    return dict(scope=result['scope'],inventory=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),object_count=len(objects),bone_count=len(result['bones']),sample_count=len(result['samples']))
