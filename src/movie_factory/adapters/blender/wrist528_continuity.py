"""Bounded local-channel entry bridge; not an animation acceptance oracle."""


def entry(bpy,scene,rig,loader):
    import numpy as np
    from mathutils import Matrix
    names={'spine01','spine02','spine03','neck01','neck02','neck03','head'}
    names|={n for n in rig.pose.bones.keys() if n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal'))}
    names=sorted(names);source={}
    for f in range(252,277):
        scene.frame_set(f);bpy.context.view_layer.update()
        source[f]={n:rig.pose.bones[n].matrix_basis.decompose() for n in names}
    for f in range(252,276):
        scene.frame_set(f);u=loader('nihang_drop524').smooth((f-252)/24)
        for n in names:
            a,q,s=source[f][n];b,r,t=source[276][n];p=rig.pose.bones[n]
            p.rotation_mode='QUATERNION';p.location=a.lerp(b,u);p.rotation_quaternion=q.slerp(r,u);p.scale=s.lerp(t,u)
            for prop in ['location','rotation_quaternion','scale']:p.keyframe_insert(data_path=prop,frame=f,group='528 entry support bridge')
    return dict(changed_frames=list(range(252,276)),method='Existing upper-body local channels smoothly converge to exact276carry; no global retiming or horse changes.',
                working_window_preserved=[276,301],artistic_acceptance=False)


def exit(bpy,scene,rig,loader):
    """Remove301axial roll and join the existing later pose over302..324.

    Wrist/hand contact at301stays fixed; no hoist performance is qualified.
    """
    import numpy as np
    from mathutils import Matrix,Vector
    arm=set(loader('nihang_drop524').ARM)
    changed=arm|{p.name for p in rig.pose.bones['upperarm01.L'].children_recursive}
    source={};basis={};M=rig.matrix_world
    names={'spine01','spine02','spine03','neck01','neck02','neck03','head'}
    names|={n for n in rig.pose.bones.keys() if n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal'))}
    for f in range(300,325):
        scene.frame_set(f);bpy.context.view_layer.update()
        source[f]={n:p.matrix.copy() for n,p in rig.pose.bones.items()}
        basis[f]={n:rig.pose.bones[n].matrix_basis.decompose() for n in names}
    desired={301:{n:m.copy() for n,m in source[301].items()}}
    for n in sorted(arm-{'wrist.L'}):
        before,current=source[300][n],source[301][n]
        Q=before.to_3x3().col[1].rotation_difference(current.to_3x3().col[1])
        R=Q.to_matrix()@before.to_3x3()
        for j in range(3):R.col[j]*=current.to_3x3().col[j].length/max(before.to_3x3().col[j].length,1e-9)
        target=R.to_4x4();target.translation=current.translation
        desired[301][n]=target
    channels,_=loader('nihang_spear436').bake_channels(rig.data.bones,desired,[301],changed,Matrix.LocRotScale)
    scene.frame_set(301)
    for n in sorted(changed):
        p=rig.pose.bones[n];p.rotation_mode='QUATERNION';p.location,p.rotation_quaternion,p.scale=channels[n][0]
        for prop in ['location','rotation_quaternion','scale']:p.keyframe_insert(data_path=prop,frame=301,group='528 plant roll continuity')
    bpy.context.view_layer.update();actual=rig.pose.bones['wrist.L'].matrix
    wrist_error=float(np.max(abs(np.asarray(actual)-np.asarray(source[301]['wrist.L']))))
    if wrist_error>5e-6:raise ValueError('CONTINUITY528_PLANTED_WRIST')
    planted={n:rig.pose.bones[n].matrix_basis.decompose() for n in names}
    for f in range(302,325):
        scene.frame_set(f);u=loader('nihang_drop524').smooth((f-301)/23)
        for n in sorted(names):
            a,q,s=planted[n];b,r,t=basis[f][n];p=rig.pose.bones[n];p.rotation_mode='QUATERNION'
            p.location=a.lerp(b,u);p.rotation_quaternion=q.slerp(r,u);p.scale=s.lerp(t,u)
            for prop in ['location','rotation_quaternion','scale']:p.keyframe_insert(data_path=prop,frame=f,group='528 exit support bridge')
    return dict(changed_frames=list(range(301,325)),planted_wrist_matrix_error=wrist_error,
                method='301parallel-transported arm roll keeps original joint/wrist positions;302..324local channels converge to existing later pose.',
                working_window_preserved=[276,300],artistic_acceptance=False)
