"""Two modest foot placements on the original guard's marks in the shorter crowd cut."""
import math


def ease(t):
    t = min(1., max(0., t))
    return t*t*(3.-2.*t)


def foot_path(foot, frame):
    """Travel fraction, lift and weight over the passing foot. Intervals never overlap."""
    windows = ((369, 379, 392, 404), (358, 369, 380, 392))[foot]
    a, b, c, d = windows
    u = min(1., max(0., (frame-a)/(b-a)))
    v = min(1., max(0., (frame-c)/(d-c)))
    wave = lambda x: math.sin(math.pi*x)**2
    fraction = .37*ease(u)+.63*ease(v)
    return fraction, .034*wave(u)+.044*wave(v)


def body_fraction(frame):
    # Weight begins moving before the free shoe lands and travels through
    # contact without reversing direction while the trailing foot gathers.
    return .37*ease((frame-360)/18) + .63*ease((frame-380)/23)


def apply(bpy, scene):
    import numpy as np
    from mathutils import Euler, Matrix, Vector
    from .sikh_crowd_motion import (ground_surface, stance_height, limit_pelvis,
                                    pant_template, replacement_points, knee_for, BEND_LENGTH)
    from .sikh_crowd_support_motion import actor_state, take, wrap
    from .sikh_crowd_nape import boot_clearance
    from .sikh_crowd_diagonal import surface_traces
    scene.frame_set(357)
    bpy.context.view_layer.update()
    a = actor_state(scene, 0)
    frames = range(357, 406)
    for f in frames:
        scene.frame_set(f)
        bpy.context.view_layer.update()
        take(scene, a, f)
    first, last = (a['samples'][f] for f in [357,405])
    root = a['root']
    road = ground_surface(scene)
    scene.frame_set(367)
    legs = [o for o in root.children if o.name.startswith('Captured fitted trouser')
            and not o.hide_render and o.data.shape_keys and 'supported step 0367' in o.data.shape_keys.key_blocks]
    assert len(legs) == 2
    legs.sort(key=lambda o: sum(v.co.x for v in o.data.shape_keys.key_blocks['supported step 0357'].data[:24]))
    templates = [pant_template(o) for o in legs]
    hips = [Vector((-.11,0,.84)), Vector((.11,0,.84))]
    rows=[]
    for f in range(358,405):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        old = a['samples'][f]
        u = body_fraction(f)
        ft = [foot_path(n,f) for n in (0,1)]
        ang = first['angles'].copy()
        for axis in range(3):
            ang[axis] += u*wrap(last['angles'][axis]-first['angles'][axis])
        lead_lift = ft[1][1]; gather_lift=ft[0][1]
        # A small independent shoulder turn and weight shift keep eyes on
        # the rider without the previous motor-like yaw and lateral recoil.
        ang.z -= .07*(lead_lift+gather_lift)/.044
        ang.y += .019*(gather_lift-lead_lift)/.044
        loc = first['loc'].lerp(last['loc'],u)
        loc.y -= .023*(lead_lift+gather_lift)/.044
        loc.z -= .011*(lead_lift+gather_lift)/.044
        feet=[]; rots=[]
        for n,(v,lift) in enumerate(ft):
            m0,m1 = first['feet'][n],last['feet'][n]
            pt = m0.translation.lerp(m1.translation,v)
            quat = m0.to_quaternion().slerp(m1.to_quaternion(),v)
            angle = quat.to_euler()
            angle.x -= .075*lift/.044
            basis=angle.to_matrix()@Matrix.Diagonal(m0.to_scale())
            # Evaluate the road under the entire sole, including heel and toe.
            offsets=[basis@vert.co for vert in a['boots'][n].data.vertices]
            low=min(v.z for v in offsets)
            from .sikh_crowd_motion import ground_z
            pt.z=max(ground_z(road,pt+v)-v.z for v in offsets if v.z<low+.045)+.0007+lift
            feet.append(pt);rots.append(angle)
        matrix=Matrix.LocRotScale(loc,ang.to_quaternion(),root.scale)
        loc.z-=limit_pelvis(matrix,feet,hips);matrix.translation=loc
        root.location=loc;root.rotation_euler=ang
        for prop in ('location','rotation_euler'):
            root.keyframe_insert(prop,frame=f)
        bpy.context.view_layer.update()
        for n,(boot,leg,pt,rot) in enumerate(zip(a['boots'],legs,feet,rots)):
            parent=boot.parent.matrix_world@boot.matrix_parent_inverse
            boot.location=parent.inverted()@pt
            boot.rotation_euler=(parent.to_quaternion().inverted()@rot.to_quaternion()).to_euler()
            boot.keyframe_insert('location',frame=f);boot.keyframe_insert('rotation_euler',frame=f)
            target=leg.matrix_world.inverted()@pt
            hip=hips[n];knee=knee_for(hip,target,BEND_LENGTH)
            shape=leg.data.shape_keys.key_blocks[f'supported step {f:04d}']
            shape.data.foreach_set('co',replacement_points(templates[n],hip,knee,target))
        old_yaw=old['angles'].z
        head_turn=wrap(old_yaw-ang.z)
        chest=first['ch']+u*(last['ch']-first['ch'])+.035*(lead_lift-gather_lift)/.044
        for ob,value in ((a['head'],old['h']+head_turn),(a['crown'],old['c']+head_turn),(a['chest'],chest)):
            ob.rotation_euler.z=value;ob.keyframe_insert('rotation_euler',index=2,frame=f)
        for degrees,key in a['shirt_keys']:
            key.value=max(0.,1.-abs(math.degrees(chest)-degrees)/22)
            key.keyframe_insert('value',frame=f)
        hm=old['head'];pivot=Matrix.Translation(hm.translation)
        adjusted=pivot@Matrix.Rotation(head_turn,4,'Z')@pivot.inverted()@hm
        neck=adjusted.inverted()@Matrix.Rotation(chest-old['ch'],4,'Z')@hm@old['neck']
        for i,j,key in a['neckkeys']:
            key.value=neck[i][j]-float(i==j);key.keyframe_insert('value',frame=f)
        rows.append(dict(frame=f,pelvis=list(loc),root_yaw_deg=math.degrees(ang.z),feet=[list(x) for x in feet]))
    controls=boot_clearance(bpy,scene,0,frames=frames)
    cloth=surface_traces(bpy,scene,0,list(frames))
    scene.frame_set(357);bpy.context.view_layer.update()
    return dict(performers={'0':rows},foot_clearance=controls,traced_cloth=cloth)
