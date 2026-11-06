"""Exact-source static wrist alignment diagnostic; closed handler, no user code."""
import hashlib,json
from pathlib import Path
import numpy as np

SOURCE='fe2427d74cfa8ab08d4c6dcc5d3ffc623a5404f49cd6255cdc352f2d7a1db9b8'

def world_points(ob):
    return np.asarray([ob.matrix_world@v.co for v in ob.data.vertices],float)

def inspect(bpy,out,loader):
    base=loader('nihang_grip_surface505');fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE:raise ValueError('WRIST508_EXACT_SOURCE')
    fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='550static wrist alignment source',expected=SOURCE,actual=ctx['source']['sha256'],space='source')))
    scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();before=base.geometry_digest(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];body,hand,bridge=[bpy.data.objects[n] for n in base.OBJECTS]
    names=[n for n in rig.pose.bones.keys() if n.endswith('.L') and n.startswith(('clavicle','shoulder','upperarm','lowerarm','wrist','metacarpal'))]
    bones={n:dict(head=list(rig.matrix_world@rig.pose.bones[n].head),tail=list(rig.matrix_world@rig.pose.bones[n].tail),matrix=np.asarray(rig.matrix_world@rig.pose.bones[n].matrix).tolist(),parent=rig.data.bones[n].parent.name if rig.data.bones[n].parent else None) for n in names}
    arrays={};dg=bpy.context.evaluated_depsgraph_get()
    for label,ob in [('body',body),('hand',hand),('bridge',bridge)]:
        ev=ob.evaluated_get(dg);me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
        try:
            arrays[label]=np.asarray([ev.matrix_world@v.co for v in me.vertices]);me.calc_loop_triangles();arrays[label+'_tri']=np.asarray([t.vertices[:] for t in me.loop_triangles]);arrays[label+'_matrix']=np.asarray(ob.matrix_world)
        finally:ev.to_mesh_clear()
    # Base correspondence with geometry-changing modifiers disabled transiently.
    saved=[(m,m.show_viewport) for m in body.modifiers]
    try:
        for m,_ in saved:
            if m.type!='ARMATURE':m.show_viewport=False
        bpy.context.view_layer.update();ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:
            if len(me.vertices)!=len(body.data.vertices):raise ValueError('WRIST508_BASE_CORRESPONDENCE')
            arrays['body_posed_base']=np.asarray([ev.matrix_world@v.co for v in me.vertices])
        finally:ev.to_mesh_clear()
    finally:
        for m,v in saved:m.show_viewport=v
        bpy.context.view_layer.update()
    groups={g.index:g.name for g in body.vertex_groups};arrays['left_arm_weight']=np.asarray([sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups.get(g.group,'').startswith(('upperarm','lowerarm','wrist'))) for v in body.data.vertices])
    for name in ['leader spear shaft','LEADER spear world contact owner','502 static local wood grip collar']:
        ob=bpy.data.objects.get(name)
        if ob is not None:arrays[name+'_matrix']=np.asarray(ob.matrix_world)
    np.savez(out/'alignment508.npz',**arrays)
    if before!=base.geometry_digest(bpy):raise ValueError('WRIST508_DIAGNOSTIC_DRIFT')
    report=dict(frame=276,source=ctx['source'],bones=bones,geometry_unchanged=True,materials_restored=True,normal_modifier_restored=True,diagnostic=True,unbound=True,artistic_acceptance=False,objects=[dict(name=o.name,type=o.type,parent=o.parent.name if o.parent else None,modifiers=[dict(name=m.name,type=m.type) for m in o.modifiers]) for o in [body,hand,bridge]],scope='Axes and evaluated/base correspondence only; no pose, geometry or surface correction.')
    (out/'alignment508.json').write_text(json.dumps(report,indent=2)+'\n');return report


VIEW_SOURCE='6246cf8f643ee77a7ed151cc5f01589ab42f72fe1c4a84bc8b60c7ba18f301de'
CAMERAS='results/grip508-wrist-alignment/CAMERAS550.json'
CAMERAS_SHA='efc730194bfae14a2f55206079ac01ffc48c5b60b170f319d63e4e0a88f88010'

def camera(bpy,view):
    from mathutils import Matrix
    root=Path(__file__).resolve().parents[4];p=root/CAMERAS
    if hashlib.sha256(p.read_bytes()).hexdigest()!=CAMERAS_SHA:raise ValueError('WRIST508_CAMERA_SOURCE')
    profiles=json.loads(p.read_text())
    if view not in profiles:raise ValueError('WRIST508_CAMERA_NAME')
    q=profiles[view];data=bpy.data.cameras.new('508 fixed550diagnostic');data.type=q['type'];data.ortho_scale=q['ortho_scale'];data.lens=q['lens']
    if q['type']=='PERSP':data.sensor_fit='VERTICAL';data.sensor_height=36;data.clip_start=.03
    ob=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(ob);ob.matrix_world=Matrix(q['matrix'])
    if q['fill']:
        light=bpy.data.lights.new('508 fixed550thumb fill','AREA');light.energy=15.;light.shape='DISK';light.size=.45;l=bpy.data.objects.new(light.name,light);bpy.context.scene.collection.objects.link(l);l.matrix_world=ob.matrix_world.copy()
    return ob

def views_only(bpy,out,loader):
    base=loader('nihang_grip_surface505');fail=loader('nihang_spear436').failure_tools();h=loader('nihang_grip_fk482');ctx=fail.native_context(out,__file__)
    if ctx['source']['sha256']!=VIEW_SOURCE:raise ValueError('WRIST508_VIEWS_SOURCE')
    fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='553fixed-view evidence only',expected=VIEW_SOURCE,actual=ctx['source']['sha256'],space='source')))
    scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();before=base.geometry_digest(bpy)
    report=dict(frame=276,source=ctx['source'],diagnostic=True,geometry_unchanged=before==base.geometry_digest(bpy),materials_restored=True,normal_modifier_restored=True,unbound=True,artistic_acceptance=False,scope='Evidence-only saved553control. Fixed source550view profiles; no actor/pole/rig/material/camera changes.')
    (out/'alignment508.json').write_text(json.dumps(report,indent=2)+'\n');return report
