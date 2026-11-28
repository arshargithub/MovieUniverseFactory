"""Trusted no-edit native control. Not an animation builder or art evaluator.

Imports bpy only inside the worker. Recipes never contain code, paths, camera
changes or pose edits. A future authoring vocabulary needs separate qualification.
"""
import hashlib
import json
from pathlib import Path

OBJECTS = ('horse.rig', 'HORSE hind support pivot', 'mounted leader',
           '320 articulated upper body mounted leader')
# Exact diagnosed legacy320 defect, permitted ONLY for this unchanged negative
# control. It is not a working-rig certificate or a general invalid-driver waiver.
LEGACY_DRIVER_DEFECT = '054bf94aeb90448916005e7c0e8c5dbe163e7fbbea52cde230adf8c32ee0e21c'
ANATOMY_VIEWS = {f'anatomy_{pose}_{view}' for pose in ('rest','bend','custom','linear') for view in ('front','back')}
ANATOMY_VIEWS |= {'anatomy_custom_side','anatomy_linear_side'}
WARHORSE_VIEWS = {'warhorse_front383','warhorse_side383','warhorse_reverse383'}
WARHORSE384_VIEWS = {'warhorse_head_front384','warhorse_head_side384','warhorse_head_oblique384','warhorse_chest384'}
CANONICAL481_VIEWS={'grip481_palmar','grip481_dorsal','grip481_axial'}
GRIP482_VIEWS={'grip482_thumb_oblique','grip482_thumb_over','grip482_finger_oblique'}
GRIP495_VIEWS={'grip495_shot_medium','grip495_shot_close'}
WRIST508_VIEWS={'grip508_'+n for n in ['palmar','dorsal','axial','thumb','shotClose','shotMedium']}
CONNECTION521_VIEWS={'connection521_'+n for n in ['palmar','dorsal','axial','chain_reverse']}
CONNECTION519_VIEWS={'connection519_'+n for n in ['palmar','dorsal','axial','shotMedium','chain','chain_reverse','drop_full','stage_reference','stage_reverse','stage_context','audit_handles527','audit_reference527','palm_high528','palm_quarter528','headTorso529','hoist_reference530','hoist_reverse530','hoist_front530','hoist_context530','hoist_side530','hoist_palmar530','hoist_dorsal530']}
HOIST_FLAG530_VIEWS={'connection519_hoist_flag530','connection519_hoist_flagReverse530'}
CONNECTION519_VIEWS|=HOIST_FLAG530_VIEWS
GRIP481_VIEWS={f'grip481_native_{p}_{v}' for p in ('open','compact','full') for v in ('front','reverse','top')}
ANATOMY386_VIEWS = {'anatomy_chest_front386','anatomy_chest_side386','anatomy_chest_oblique386'}


def horse402_module():
    import importlib.util
    spec=importlib.util.spec_from_file_location('mf_horse402',Path(__file__).with_name('horse402.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module


def warhorse384_module():
    import importlib.util
    spec=importlib.util.spec_from_file_location('mf_warhorse384',Path(__file__).with_name('warhorse384.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def warhorse_module():
    import importlib.util
    spec=importlib.util.spec_from_file_location('mf_warhorse383',Path(__file__).with_name('warhorse383.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def coverage424_module(view='shot424_leader'):
    import importlib.util
    filename='shot_camera425.py' if view.startswith('shot425_') else 'shot_camera424.py'
    spec=importlib.util.spec_from_file_location('mf_coverage',Path(__file__).with_name(filename))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module


def rider_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("mf_sikh_rider_head",Path(__file__).with_name("sikh_rider_head.py"))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate(recipe):
    if isinstance(recipe,dict) and recipe.get("view") == "sikh_rider_head_study":
        return rider_module().validate_view(recipe)
    if not isinstance(recipe,dict) or not isinstance(recipe.get('view',''),str):raise ValueError('NIHANG_VIEW_TYPE')
    module424=coverage424_module();module425=coverage424_module('shot425_leader');COVERAGE424=module424.VIEWS|module425.VIEWS
    def frame_allowed(v,f):return coverage424_module(v).frame_allowed(v,f)
    if isinstance(recipe,dict) and recipe.get('view','') in CANONICAL481_VIEWS|GRIP482_VIEWS|GRIP495_VIEWS|WRIST508_VIEWS and (recipe.get('frame')!=276 or recipe.get('frames')!=[276]):raise ValueError('GRIP481_CANONICAL_FRAME')
    if isinstance(recipe,dict) and recipe.get('view','') in GRIP481_VIEWS and (recipe.get('frame')!=303 or recipe.get('frames')!=[303] or recipe.get('width',0)>768 or recipe.get('height',0)>768 or recipe.get('samples',0)>8):raise ValueError('GRIP481_CALIBRATION_SCOPE')
    if isinstance(recipe,dict) and recipe.get('view','').startswith('grip479_') and any(f not in {276,303,333} for f in [recipe.get('frame'),*recipe.get('frames',[])]):raise ValueError('GRIP479_POSE_RANGE')
    if isinstance(recipe,dict) and recipe.get('view')=='spear477_review_LB' and any(type(f) is not int or not 252<=f<=391 for f in [recipe.get('frame'),*recipe.get('frames',[])]):raise ValueError('SPEAR477_REVIEW_RANGE')
    if isinstance(recipe,dict) and recipe.get('view')=='leader_fullrear455' and any(type(f) is not int or not 252<=f<=391 for f in [recipe.get('frame'),*recipe.get('frames',[])]):raise ValueError('FULLREAR455_RANGE')
    coverage=isinstance(recipe,dict) and recipe.get('view') in COVERAGE424
    fields={'operation', 'frame', 'width', 'height', 'samples'}
    if coverage and recipe.get('operation')=='nihang_save':fields.add('view')
    if isinstance(recipe,dict) and recipe.get('operation') in {'nihang_frames','nihang_evidence517'}:
        fields.add('frames')
        if 'view' in recipe:fields.add('view')
    if not isinstance(recipe, dict) or set(recipe) != fields:
        raise ValueError('NIHANG_RECIPE_FIELDS')
    if recipe['operation'] not in {'nihang_save', 'nihang_render', 'nihang_rig_inspect','nihang_cast_inspect','nihang_frames','nihang_evidence517'}:
        raise ValueError('NIHANG_OPERATION')
    for key, lo, hi in [('frame', 252, 441), ('width', 64, 1080), ('height', 64, 1920), ('samples', 1, 32)]:
        if type(recipe[key]) is not int or not ((key=='frame' and coverage and frame_allowed(recipe['view'],recipe[key])) or (not (key=='frame' and coverage) and lo <= recipe[key] <= hi)):
            raise ValueError('NIHANG_RECIPE_BOUND:' + key)
    if recipe['operation']=='nihang_evidence517':
        if recipe.get('view') not in WRIST508_VIEWS or recipe.get('frame')!=276 or recipe.get('frames')!=[276]:raise ValueError('EVIDENCE517_STATIC_SCOPE')
    if recipe['operation'] in {'nihang_frames','nihang_evidence517'}:
        if not isinstance(recipe.get('view','production'),str) or recipe.get('view','production') not in ({'grip479_front','grip479_reverse','grip479_top','spear477_review_LB','leader_fullrear455','horse_form_front374','horse_form_side374','horse_form_reverse374','horse_reverse371','horse_phase367','horse_side367','flag363','flag363_reverse','production','horse_chest','horse_chest_side','horse_chest_no_corrective','horse_chest_side_no_corrective','leader_right_contact','leader_left_contact','horse_head','horse_head_reverse','leader_front','leader_reverse','leader_contact','leader_anatomy','leader_face','leader_face_left','leader_face_right','leader_face_profile','crowd_front','crowd_reverse','neutral_front','neutral_back','neutral_side'} | CANONICAL481_VIEWS | GRIP482_VIEWS | GRIP495_VIEWS | WRIST508_VIEWS | CONNECTION519_VIEWS | CONNECTION521_VIEWS | GRIP481_VIEWS | ANATOMY_VIEWS | WARHORSE_VIEWS | WARHORSE384_VIEWS | ANATOMY386_VIEWS | {'abhay_front402','abhay_side402','abhay_oblique402'} | COVERAGE424 | {'tail426_side','tail426_rear'} | {'leader_left_chain434','leader_left_chain434_reverse'} | {'rein441_R_A','rein441_R_B','rein441_R_edge','rein441_R_chain','rein441_R_reverse_chain'} | {f'hand433_{s}_{v}' for s in ('L','R') for v in ('A','B','edge')}):
            raise ValueError('NIHANG_DIAGNOSTIC_VIEW')
        frames=recipe['frames']
        if (not isinstance(frames,list) or not 1<=len(frames)<=16 or
                any(type(f) is not int or not (frame_allowed(recipe['view'],f) if coverage else 252<=f<=441) for f in frames) or
                len(set(frames))!=len(frames) or recipe['frame'] not in frames):
            raise ValueError('NIHANG_FRAME_SET')
    return recipe


def source_form_use(marker,recipe,connection=None,diagnostic=None,hoist=None,pose_only=None,flag_current=None):
    if recipe.get('view') in HOIST_FLAG530_VIEWS and (pose_only or not isinstance(flag_current,str) or len(flag_current)!=64 or any(c not in '0123456789abcdef' for c in flag_current)):raise ValueError('HOIST530_CURRENT_FLAG_REQUIRED')
    if recipe.get('view') in {'connection519_hoist_reference530','connection519_hoist_reverse530','connection519_hoist_front530','connection519_hoist_context530','connection519_hoist_side530','connection519_hoist_palmar530','connection519_hoist_dorsal530'}|HOIST_FLAG530_VIEWS:
        if hoist!='18d2736df0427fc54658125c531a198fe5476c103e29dc6b3ff1039157504eb0' or recipe['operation']!='nihang_frames' or not all(276<=f<=391 for f in recipe['frames']):raise ValueError('HOIST530_DIAGNOSTIC_SCOPE')
        if pose_only and not all(f in {301,314,330,348} for f in recipe['frames']):raise ValueError('HOIST530_POSE_ONLY_NOT_MOTION')
        return  # Source624diagnosis only; no artistic/production qualifier.

    if (connection in {'staging527-diagnostic-276:300','staging527-diagnostic-276:301'} and recipe.get('view') in {'connection519_audit_handles527','connection519_audit_reference527'}
            and recipe['operation']=='nihang_frames' and all(252<=f<=325 for f in recipe['frames'])):
        return  # Read-only boundary-failure audit; not expanded pose/production qualification.
    if (connection in {'drop524-diagnostic-276:306','drop524-diagnostic-276:300','staging527-diagnostic-276:300','staging527-diagnostic-276:301'} and recipe.get('view') in CONNECTION519_VIEWS
            and recipe['operation']=='nihang_frames' and all(276<=f<=({'staging527-diagnostic-276:301':301,'staging527-diagnostic-276:300':300,'drop524-diagnostic-276:300':300}.get(connection,306)) for f in recipe['frames'])):
        return  # Bounded diagnostic, never production/hoist or artistic acceptance.
    if diagnostic=='failed-boundary521-276:300' and recipe.get('view') in CONNECTION521_VIEWS and recipe['operation']=='nihang_frames' and all(f in {276,299,300} for f in recipe['frames']):
        return  # Explicit failed diagnostic evidence only; never a verified marker.
    if marker and recipe['operation'] in {'nihang_render','nihang_frames','nihang_evidence517'}:
        windows={'connection519-exact509-264:288':(264,288),'connection520-exact509-276:300':(276,300)}
        limits=windows.get(connection)
        if (limits and recipe.get('view') in CONNECTION519_VIEWS
                and recipe['operation']=='nihang_frames' and all(limits[0]<=f<=limits[1] for f in recipe['frames'])):
            return  # Guarded connection-test evidence only, never production/finish.
        if recipe.get('view') not in CANONICAL481_VIEWS|GRIP482_VIEWS|GRIP495_VIEWS|WRIST508_VIEWS|{'spear477_review_LB'} or any(f!=marker for f in recipe.get('frames',[recipe['frame']])):raise ValueError('GRIP481_SOURCE_FORM_NOT_MOTION_OR_FINISH')


def grip482_camera_spec(view):
    """Named fixed diagnostic optics only. No pose edits or arbitrary parameters."""
    table={'grip482_thumb_oblique':(1.,.3,.7),'grip482_thumb_over':(.45,.95,.8),'grip482_finger_oblique':(1.,-.2,.2)}
    if view not in table:raise ValueError('GRIP482_VIEW')
    return dict(offset_palmar_across_long=table[view],ortho_scale=.18,fill_watts=15.,fill_size=.45)


def render_engine_for_view(view):
    """Fixed-view aliases inherit the source control's renderer, not a fallback."""
    return 'BLENDER_EEVEE' if view.startswith(('connection521_','connection519_','grip479_','grip481_','grip482_','grip495_','grip508_','shot424_','shot425_','tail426_')) or view in {'spear477_review_LB','leader_fullrear455'} else 'CYCLES'


def playback_clock(scene):
    """Actual source timebase, independent of a later review retiming."""
    from fractions import Fraction
    fps=scene.render.fps;base=scene.render.fps_base
    if type(fps) is not int or fps<=0 or not isinstance(base,(int,float)) or not 0<base<100:
        raise ValueError('NIHANG_SOURCE_CLOCK')
    return dict(fps=fps,fps_base=float(base),rate=str(Fraction(fps)/Fraction(str(base))))

def staging527_camera_route(frame):
    if 276<=frame<=293:return 'shot424_bridge'
    if 294<=frame<=367:return 'leader_fullrear455'
    return 'source_scene'


def motion_clip_use530(window,recipe):
    # A qualified per-shot motion clip is not a universal replacement for the
    # source scene. Native views cannot silently consume its unvalidated tail.
    if window is None or recipe.get('operation') not in {'nihang_render','nihang_frames','nihang_evidence517'}:return
    if list(window)!=[276,376]:raise ValueError('HOIST530_UNREVIEWED_CLIP_WINDOW')
    if any(type(f) is not int or not 276<=f<=376 for f in [recipe['frame'],*recipe.get('frames',[])]):raise ValueError('HOIST530_OUTSIDE_DECLARED_MOTION_CLIP')


def diagnostic_camera(bpy,view):
    if view in HOIST_FLAG530_VIEWS:
        import json
        rig=bpy.data.objects['MF coherent Nihang rig'];text=bpy.data.texts.get('MF363 cloth provenance DATA.json')
        provenance=json.loads(text.as_string()) if text else {}
        if provenance.get('pole_matrix_sha256')!=rig.get('flag530_current_pole') or provenance.get('frames')!=[230,376]:raise ValueError('HOIST530_FLAG_CACHE_PROVENANCE')
        return diagnostic_camera(bpy,'flag363_reverse' if view.endswith('Reverse530') else 'flag363')
    """Named evidence/coverage camera; never edits actor or source camera keys."""
    from mathutils import Vector
    if view in {'connection519_hoist_palmar530','connection519_hoist_dorsal530'}:
        # Use the accepted276inspection camera in the actual donor-hand frame.
        # Legacy527delta metadata ends at301and cannot govern a later hoist.
        scene=bpy.context.scene;frame=scene.frame_current;sub=scene.frame_subframe
        hand=bpy.data.objects['502 UNBOUND static fist target'];target=hand.matrix_world.copy()
        def center():
            ev=hand.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=ev.to_mesh()
            try:return sum((ev.matrix_world@v.co for v in mesh.vertices),Vector())/len(mesh.vertices)
            finally:ev.to_mesh_clear()
        target_center=center();scene.frame_set(276);bpy.context.view_layer.update();base=hand.matrix_world.copy();base_center=center()
        camera=diagnostic_camera(bpy,'connection519_palmar' if 'palmar' in view else 'connection519_dorsal');pose=camera.matrix_world.copy()
        scene.frame_set(frame,subframe=sub);bpy.context.view_layer.update();delta=target@base.inverted();pose=delta@pose
        pose.translation+=target_center-delta@base_center
        offset=pose.translation-target_center
        if 'palmar' in view:offset+=Vector((0,0,.13))
        pose.translation=target_center+offset.normalized()*.16
        camera.matrix_world=pose;camera.rotation_euler=(target_center-camera.location).to_track_quat('-Z','Y').to_euler();camera.data.ortho_scale=.30;camera.data.clip_start=.002
        return camera
    if view in {'connection519_hoist_side530','connection519_hoist_reverse530'}:
        camera=diagnostic_camera(bpy,'connection519_stage_reference');rig=bpy.data.objects['MF coherent Nihang rig'];pos=lambda n:rig.matrix_world@rig.pose.bones[n].head
        side=(pos('upperarm01.L')-pos('upperarm01.R')).normalized();up=(pos('spine01')-pos('spine05')).normalized();front=side.cross(up).normalized()
        # Sign from actual eye geometry, not bone labels or camera eye contact.
        def centre(name):
            ob=bpy.data.objects[name];return sum((ob.matrix_world@v.co for v in ob.data.vertices),Vector())/len(ob.data.vertices)
        if front.dot(centre('pupil.L')-centre('eyeball.L'))<0:front=-front
        centre=(pos('head')+pos('spine05'))/2+Vector((0,0,.06));camera.location=centre+((front*.6+side*.8) if view.endswith('side530') else (-front*.4+side*.9)).normalized()*2.5+Vector((0,0,.12));camera.rotation_euler=(centre-camera.location).to_track_quat('-Z','Y').to_euler();camera.data.ortho_scale=1.35;camera.data.clip_start=.01;return camera
    hoist_views={'connection519_hoist_reference530':'connection519_stage_reference','connection519_hoist_reverse530':'connection519_stage_reverse','connection519_hoist_front530':'connection519_headTorso529','connection519_hoist_context530':'connection519_audit_handles527','connection519_hoist_palmar530':'connection519_palmar','connection519_hoist_dorsal530':'connection519_dorsal'}
    if view in hoist_views:return diagnostic_camera(bpy,hoist_views[view])
    if view=='connection519_headTorso529':
        camera=diagnostic_camera(bpy,'connection519_stage_reference')
        rig=bpy.data.objects['MF coherent Nihang rig']
        pos=lambda n:rig.matrix_world@rig.pose.bones[n].head
        side=pos('upperarm01.L')-pos('upperarm01.R');up=pos('spine01')-pos('spine05')
        front=side.cross(up);front.z=0;front.normalize()
        # Same source facing sign as the head-target helper, observed on616.
        def center_of(name):
            ob=bpy.data.objects[name]
            return sum((ob.matrix_world@v.co for v in ob.data.vertices),Vector())/len(ob.data.vertices)
        eyes=sum((center_of(n) for n in ['eyeball.L','eyeball.R']),Vector())/2
        pupils=sum((center_of(n) for n in ['pupil.L','pupil.R']),Vector())/2
        if front.dot(pupils-eyes)<0:front=-front
        center=(pos('head')+pos('spine01'))/2+Vector((0,0,.07))
        camera.location=center+front*.95+Vector((0,0,.10))
        camera.rotation_euler=(center-camera.location).to_track_quat('-Z','Y').to_euler()
        camera.data.ortho_scale=.82;camera.data.clip_start=.01
        return camera
    if view=='connection519_audit_handles527':
        # External424/425assembly selects these camera profiles; scene.camera
        # alone does not describe the intended film view of this interval.
        route=staging527_camera_route(bpy.context.scene.frame_current)
        if route!='source_scene':return diagnostic_camera(bpy,route)
        # The render loop disposes diagnostic cameras after every frame.
        # Returning the actual source camera would delete it on the first frame.
        source=bpy.context.scene.camera
        if source is None:raise ValueError('STAGING527_SOURCE_CAMERA_MISSING')
        camera=source.copy();camera.data=source.data.copy()
        bpy.context.scene.collection.objects.link(camera)
        return camera
    if view=='connection519_audit_reference527':return diagnostic_camera(bpy,'connection519_stage_reference')
    if view in {'connection519_stage_reference','connection519_stage_reverse','connection519_stage_context'}:
        import importlib.util
        spec=importlib.util.spec_from_file_location('mf_staging527_camera',Path(__file__).with_name('nihang_staging527.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module.camera(bpy,view)
    if view in {'connection519_palm_high528','connection519_palm_quarter528'}:
        camera=diagnostic_camera(bpy,'connection519_palmar')
        hand=bpy.data.objects['502 UNBOUND static fist target']
        center=sum((hand.matrix_world@v.co for v in hand.data.vertices),Vector())/len(hand.data.vertices)
        offset=camera.location-center
        if view.endswith('quarter528'):
            from mathutils import Matrix
            offset=Matrix.Rotation(-.65,3,'Z')@offset
        # A higher3/4inspection avoids the occluding horse flank. No object is
        # hidden and no production camera/geometry is changed.
        offset+=Vector((0,0,.13))
        camera.location=center+offset.normalized()*.18
        camera.rotation_euler=(center-camera.location).to_track_quat('-Z','Y').to_euler()
        camera.data.ortho_scale=.25;camera.data.clip_start=.002
        return camera
    if view=='connection519_drop_full':
        return diagnostic_camera(bpy,'leader_fullrear455')
    if view in CONNECTION521_VIEWS:
        alias=view.replace('connection521_','connection519_',1)
        if alias.endswith('chain_reverse'):return diagnostic_camera(bpy,alias)
        camera=diagnostic_camera(bpy,alias.replace('connection519_','grip508_',1))
        rig=bpy.data.objects['MF coherent Nihang rig'];hand=bpy.data.objects['502 UNBOUND static fist target']
        center=sum((hand.matrix_world@v.co for v in hand.data.vertices),Vector())/len(hand.data.vertices)
        camera.location+=center-Vector(rig['connection520_anchor_hand_center'])
        return camera
    if view in {'connection519_chain','connection519_chain_reverse'}:
        return diagnostic_camera(bpy,'leader_left_chain434_reverse' if view.endswith('_reverse') else 'leader_left_chain434')
    if view in CONNECTION519_VIEWS:
        camera=diagnostic_camera(bpy,view.replace('connection519_','grip508_',1))
        rig=bpy.data.objects['MF coherent Nihang rig']
        if rig.get('connection519_verified_window') in {'staging527-diagnostic-276:300','staging527-diagnostic-276:301'}:
            # Fixed508 inspection cameras must follow the actual rigid hand,
            # including its rotation, rather than the old world-space anchor.
            import json
            from mathutils import Matrix
            hand=bpy.data.objects['502 UNBOUND static fist target']
            center=sum((hand.matrix_world@v.co for v in hand.data.vertices),Vector())/len(hand.data.vertices)
            delta=Matrix(json.loads(rig['staging527_hand_deltas'])[str(bpy.context.scene.frame_current)])
            pose=camera.matrix_world.copy()
            pose.translation+=delta.inverted()@center-Vector(rig['connection520_anchor_hand_center'])
            pose=delta@pose
            # A palm-facing camera can otherwise end up beyond the torso after
            # grasp yaw. Keep this named close diagnostic between hand and body;
            # the independent reverse/film views still show the actual interface.
            if view!='connection519_shotMedium':
                pose.translation=center+(pose.translation-center).normalized()*.12
            camera.matrix_world=pose;camera.data.clip_start=.002
            return camera
        if rig.get('connection519_verified_window') in {'connection520-exact509-276:300','drop524-diagnostic-276:306','drop524-diagnostic-276:300'}:
            # Follow the actual visible donor, not obsolete finger-bone targets.
            hand=bpy.data.objects['502 UNBOUND static fist target']
            center=sum((hand.matrix_world@v.co for v in hand.data.vertices),Vector())/len(hand.data.vertices)
            camera.location+=center-Vector(rig['connection520_anchor_hand_center'])
        return camera
    if view in WRIST508_VIEWS:
        import importlib.util
        spec=importlib.util.spec_from_file_location('mf_wrist508_camera',Path(__file__).with_name('nihang_wrist508.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module.camera(bpy,view)
    if view in GRIP495_VIEWS:
        # Exact accepted425 viewpoint-to-hand sight line, closer for inspection.
        # Static276 only; never a moved production camera or rearing motion proof.
        scene=bpy.context.scene;rig=bpy.data.objects['MF coherent Nihang rig'];M=rig.matrix_world
        hand=M@rig.pose.bones['finger3-1.L'].head
        profile=coverage424_module('shot425_leader').case()['profiles']['shot425_leader']
        origin=Vector(profile['location']);target=hand+Vector((0,0,.18 if view.endswith('medium') else 0))
        ray=(target-origin).normalized();distance=2.2 if view.endswith('medium') else 1.15
        data=bpy.data.cameras.new('495 rearing sight-line inspection');data.type='PERSP';data.lens=60;data.sensor_fit='VERTICAL';data.sensor_height=36;data.clip_start=.03
        camera=bpy.data.objects.new(data.name,data);scene.collection.objects.link(camera);camera.location=target-ray*distance;camera.rotation_euler=ray.to_track_quat('-Z','Y').to_euler()
        return camera
    if view in GRIP482_VIEWS:
        spec=grip482_camera_spec(view);rig=bpy.data.objects['MF coherent Nihang rig'];M=rig.matrix_world
        w=M@rig.pose.bones['wrist.L'].head;a=M@rig.pose.bones['finger2-1.L'].head;z=M@rig.pose.bones['finger5-1.L'].head;mc=M@rig.pose.bones['finger3-1.L'].head;across=(a-z).normalized();long=(mc-w).normalized();long=(long-across*long.dot(across)).normalized();palm=-across.cross(long).normalized()
        target=(M@rig.pose.bones['finger1-3.L'].head+M@rig.pose.bones['finger2-2.L'].head)*.5;p,b,l=spec['offset_palmar_across_long'];offset=(p*palm+b*across+l*long).normalized()
        data=bpy.data.cameras.new('482 grip inspection');data.type='ORTHO';data.ortho_scale=spec['ortho_scale'];camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera);camera.location=target+offset;camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
        light=bpy.data.lights.new('482 temporary inspection fill','AREA');light.energy=spec['fill_watts'];light.shape='DISK';light.size=spec['fill_size'];ob=bpy.data.objects.new(light.name,light);bpy.context.scene.collection.objects.link(ob);ob.location=camera.location;ob.rotation_euler=camera.rotation_euler
        return camera
    if view in CANONICAL481_VIEWS:
        rig=bpy.data.objects['MF coherent Nihang rig'];M=rig.matrix_world;w=M@rig.pose.bones['wrist.L'].head;a=M@rig.pose.bones['finger2-1.L'].head;z=M@rig.pose.bones['finger5-1.L'].head;centre=M@rig.pose.bones['finger3-1.L'].head;across=(a-z).normalized();long=(centre-w).normalized();long=(long-across*long.dot(across)).normalized();palm=-across.cross(long).normalized();offset=palm if view=='grip481_palmar' else (-palm if view=='grip481_dorsal' else Vector((0,0,1))+.35*palm);data=bpy.data.cameras.new('481 anatomical '+view);data.type='ORTHO';data.ortho_scale=.28;camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera);camera.location=centre+offset;camera.rotation_euler=(centre-camera.location).to_track_quat('-Z','Y').to_euler();return camera
    if view in GRIP481_VIEWS:
        import importlib.util
        sp=importlib.util.spec_from_file_location('mf_joint481_control',Path(__file__).with_name('nihang_joint481.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);m.native_control(bpy,view);return diagnostic_camera(bpy,'grip479_'+view.split('_')[-1])
    if view in {'grip479_front','grip479_reverse','grip479_top'}:
        rig=bpy.data.objects['MF coherent Nihang rig'];root=bpy.data.objects['mounted leader'];target=rig.matrix_world@rig.pose.bones['finger3-1.L'].head
        data=bpy.data.cameras.new('479 contextual grip');data.type='ORTHO';data.ortho_scale=.28;camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera)
        offset={'grip479_front':(.8,-1.4,.2),'grip479_reverse':(1.4,.9,.2),'grip479_top':(.6,-.7,1.5)}[view];camera.location=target+root.matrix_world.to_quaternion()@Vector(offset);camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler();return camera
    if view=='spear477_review_LB':view='leader_left_chain434_reverse'
    if view in {'leader_left_chain434','leader_left_chain434_reverse'}:
        import importlib.util
        spec=importlib.util.spec_from_file_location('mf_spear434_camera',Path(__file__).with_name('nihang_spear434.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m.camera(bpy,view)
    if view.startswith('rein441_'):
        import importlib.util
        spec=importlib.util.spec_from_file_location('mf_rein441_camera',Path(__file__).with_name('nihang_rein441.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m.camera(bpy,view)
    if view.startswith('hand433_'):
        import importlib.util
        spec=importlib.util.spec_from_file_location('mf_hand433_camera',Path(__file__).with_name('nihang_hand433.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m.camera(bpy,view)
    if view in {'tail426_side','tail426_rear'}:
        import importlib.util
        spec=importlib.util.spec_from_file_location('mf_tail426',Path(__file__).with_name('nihang_tail426.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m.camera(bpy,view)
    if view=='leader_fullrear455':
        return coverage424_module('shot425_leader').camera(bpy,'shot425_leader')
    if view.startswith(('shot424_','shot425_')):
        return coverage424_module(view).camera(bpy,view)
    from mathutils import Vector
    if view in {'abhay_front402','abhay_side402','abhay_oblique402'}:
        return horse402_module().camera(bpy,view)
    if view in ANATOMY386_VIEWS:
        import importlib.util
        spec=importlib.util.spec_from_file_location('mf_anatomy386_camera',Path(__file__).with_name('nihang_anatomy386.py'))
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        return module.camera(bpy,view)
    if view in WARHORSE384_VIEWS:
        return warhorse384_module().camera(bpy,view)
    if view in WARHORSE_VIEWS:
        return warhorse_module().camera(bpy,view)
    if view in {'horse_form_front374','horse_form_side374','horse_form_reverse374'}:
        scene=bpy.context.scene;frame=scene.frame_current;scene.frame_set(283);bpy.context.view_layer.update();rig=bpy.data.objects['horse.rig'];target=rig.matrix_world@Vector((0,0,1.6));rot=rig.matrix_world.to_quaternion();scene.frame_set(frame);bpy.context.view_layer.update()
        data=bpy.data.cameras.new('374 wholehorse form diagnostic');data.type='ORTHO';data.ortho_scale=4.8
        camera=bpy.data.objects.new(data.name,data);scene.collection.objects.link(camera)
        offset={'horse_form_front374':(0,-5,.6),'horse_form_side374':(5,0,.6),'horse_form_reverse374':(-4,-4,.6)}[view]
        camera.location=target+rot@Vector(offset);camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
        for label,offset,power in [('key',(3,-4,4),700),('fill',(-4,-2,2),450)]:
            light=bpy.data.lights.new('374 form diagnostic '+label,'AREA');light.energy=power;light.shape='DISK';light.size=4
            ob=bpy.data.objects.new(light.name,light);scene.collection.objects.link(ob);ob.location=target+rot@Vector(offset);ob.rotation_euler=(target-ob.location).to_track_quat('-Z','Y').to_euler()
        return camera
    if view in {'horse_reverse371','horse_phase367','horse_side367'}:
        scene=bpy.context.scene;frame=scene.frame_current;scene.frame_set(283);bpy.context.view_layer.update();rig=bpy.data.objects['horse.rig'];target=rig.matrix_world@Vector((0,0,1.6));rot=rig.matrix_world.to_quaternion();scene.frame_set(frame);bpy.context.view_layer.update()
        data=bpy.data.cameras.new('367 stable whole horse diagnostic');data.type='ORTHO';data.ortho_scale=4.8
        camera=bpy.data.objects.new(data.name,data);scene.collection.objects.link(camera);camera.location=target+rot@Vector((5,.1,.6) if view=='horse_side367' else (-4,-4,.6) if view=='horse_reverse371' else (4,-4,.6));camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler();return camera
    if view in {'flag363','flag363_reverse'}:
        flag=bpy.data.objects['MF363 physically solved tied pennant'];ev=flag.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=ev.to_mesh();target=sum((ev.matrix_world@v.co for v in mesh.vertices),Vector())/len(mesh.vertices);ev.to_mesh_clear();shaft=bpy.data.objects['LEADER spear world contact owner']
        data=bpy.data.cameras.new('363 cloth diagnostic');data.type='ORTHO';data.ortho_scale=1.2;camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera);camera.location=target+shaft.matrix_world.to_quaternion()@Vector(((-1 if view.endswith('reverse') else 1)*1.2,-.7,.1));camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler();return camera
    if view.endswith('_no_corrective'):
        for key in list(bpy.data.objects['horse'].data.shape_keys.key_blocks)[1:]:key.mute=True
        bpy.context.view_layer.update();view=view.removesuffix('_no_corrective')
    if view in {'horse_chest','horse_chest_side'}:
        rig=bpy.data.objects['horse.rig'];target=rig.matrix_world@(rig.pose.bones['neck'].head+Vector((0,.03,-.35)))
        head=rig.matrix_world@rig.pose.bones['head'].head;forward=head-target;forward.z=0;forward.normalize();side=Vector((-forward.y,forward.x,0))
        data=bpy.data.cameras.new('363 chest diagnostic');data.type='ORTHO';data.ortho_scale=1.65
        camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera)
        camera.location=target+(side*2.5 if view.endswith('_side') else forward*2+side*.7)+Vector((0,0,.12));camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler();return camera
    if view in {'leader_right_contact','leader_left_contact'}:
        rig=bpy.data.objects['MF coherent Nihang rig'];root=bpy.data.objects['mounted leader'];side='R' if view=='leader_right_contact' else 'L'
        target=rig.matrix_world@rig.pose.bones['finger3-1.'+side].head
        data=bpy.data.cameras.new('363 hand diagnostic');data.type='ORTHO';data.ortho_scale=.32
        camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera)
        camera.location=target+root.matrix_world.to_quaternion()@Vector((-.8 if side=='R' else .8,-1.4,.2));camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler();return camera
    if view in {'horse_head','horse_head_reverse'}:
        rig=bpy.data.objects['horse.rig'];bone=rig.pose.bones['head']
        target=rig.matrix_world@((bone.head+bone.tail)*.5)
        data=bpy.data.cameras.new('MF diagnostic camera temporary');data.type='ORTHO';data.ortho_scale=1.25
        camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera)
        camera.location=target+rig.matrix_world.to_quaternion()@Vector((-1.4 if view.endswith('_reverse') else 1.4,-1.8,.35));camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
        return camera
    if view.startswith('leader_face'):
        rig=bpy.data.objects['MF coherent Nihang rig'];root=bpy.data.objects['mounted leader']
        target=rig.matrix_world@((rig.pose.bones['eye.L'].head+rig.pose.bones['eye.R'].head)*.5)+Vector((0,0,.015))
        data=bpy.data.cameras.new('MF diagnostic camera temporary');data.type='ORTHO';data.ortho_scale=.48
        camera=bpy.data.objects.new('MF diagnostic camera temporary',data);bpy.context.scene.collection.objects.link(camera)
        offset={'leader_face':(.08,-1,.05),'leader_face_left':(.70,-1,.02),'leader_face_right':(-.70,-1,.02),'leader_face_profile':(1,-.08,.02)}[view]
        camera.location=target+root.matrix_world.to_quaternion()@Vector(offset);camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
        light=bpy.data.lights.new('353 face diagnostic fill','AREA');light.energy=35;light.shape='DISK';light.size=1.0
        obj=bpy.data.objects.new('353 face diagnostic fill',light);bpy.context.scene.collection.objects.link(obj)
        obj.location=camera.location+Vector((0,0,.2));obj.rotation_euler=(target-obj.location).to_track_quat('-Z','Y').to_euler()
        return camera
    if view in ANATOMY_VIEWS:
        return anatomy_control(bpy,view)
    if view=='leader_anatomy':
        for ob in bpy.data.objects:
            if ob.name.startswith(('MF coherent coat','MF coherent pants','MF coherent boots','MF coherent split chola','MF coherent waist wrap','MF coherent shoulder sash','MF347 chola')):
                ob.hide_render=True
        view='leader_reverse'
    if view=='leader_contact':
        rig=bpy.data.objects['MF coherent Nihang rig'];root=bpy.data.objects['mounted leader']
        target=rig.matrix_world@rig.pose.bones['finger3-1.L'].head
        data=bpy.data.cameras.new('MF diagnostic camera temporary');data.type='ORTHO';data.ortho_scale=.40
        camera=bpy.data.objects.new('MF diagnostic camera temporary',data);bpy.context.scene.collection.objects.link(camera)
        camera.location=target+root.matrix_world.to_quaternion()@Vector((.8,-1.4,.20))
        camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
        return camera
    if view.startswith('neutral_'):
        if bpy.context.scene.name!='MF neutral garment studio':raise ValueError('NEUTRAL_VIEW_SCENE')
        target=Vector((0,0,1.19))
        offset=Vector({'neutral_front':(0,-3,.07),'neutral_back':(0,3,.07),'neutral_side':(3,-.15,.07)}[view])
        data=bpy.data.cameras.new('MF diagnostic camera temporary')
        camera=bpy.data.objects.new('MF diagnostic camera temporary',data)
        bpy.context.scene.collection.objects.link(camera)
        camera.location=target+offset
        camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
        data.type='ORTHO';data.ortho_scale=1.22
        return camera
    leader=view.startswith('leader_')
    root=bpy.data.objects['mounted leader' if leader else 'FOOT WARRIOR 0']
    if not leader:
        # Diagnostic only: neighbours occluded the target's face and entire torso.
        # Production frames retain the complete ensemble unchanged.
        for other in bpy.data.objects:
            if other.name.startswith('FOOT WARRIOR ') and other!=root:
                for child in other.children_recursive:child.hide_render=True
    upper=next(o for o in root.children if o.name.startswith('320 articulated upper body'))
    head=next(o for o in upper.children if o.name.startswith('secondary adult head'))
    target=head.matrix_world.translation+Vector((0,0,-.22 if leader else -.35))
    facing=-1 if leader else 1
    if view.endswith('_reverse'):facing*=-1
    offset=root.matrix_world.to_quaternion()@Vector((.6,facing*1.9,.12))
    data=bpy.data.cameras.new('MF diagnostic camera temporary')
    camera=bpy.data.objects.new('MF diagnostic camera temporary',data)
    bpy.context.scene.collection.objects.link(camera)
    camera.location=target+offset
    camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
    data.lens=55
    return camera


def anatomy_control(bpy,view):
    """Temporary matched body-only controls. Never saved or a pose repair."""
    from mathutils import Vector, Matrix
    import math
    rig=bpy.data.objects['MF coherent Nihang rig']
    body=bpy.data.objects['MF coherent Nihang body']
    for ob in bpy.data.objects:
        if ob.type in {'MESH','CURVE','CURVES','LIGHT'}: ob.hide_render=ob!=body
    pose=view.split('_')[1]
    if pose=='linear':
        for mod in body.modifiers:
            if mod.type=='ARMATURE':mod.use_deform_preserve_volume=False
    if pose=='rest':rig.data.pose_position='REST'
    elif pose=='bend':
        rig.animation_data_clear()
        for pb in rig.pose.bones:pb.matrix_basis=Matrix.Identity(4)
        pb=rig.pose.bones['lowerarm01.L'];pb.rotation_mode='XYZ';pb.rotation_euler.x=math.radians(90)
    # Camera and illumination co-move with the rig, not with the tested arm.
    matrix=rig.matrix_world.copy();q=matrix.to_quaternion()
    target=matrix@Vector((0,0,1.37))
    for name,offset,power,size in [('key',(-1.4,-1.8,2.1),450,2.0),('fill',(1.2,1.2,1.6),350,2.0)]:
        light=bpy.data.lights.new('351 anatomy '+name,'AREA');light.energy=power;light.shape='DISK';light.size=size
        ob=bpy.data.objects.new(light.name,light);bpy.context.scene.collection.objects.link(ob)
        ob.location=target+q@Vector(offset);ob.rotation_euler=(target-ob.location).to_track_quat('-Z','Y').to_euler()
    data=bpy.data.cameras.new('MF diagnostic camera temporary');data.type='ORTHO';data.ortho_scale=1.40
    camera=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(camera)
    offset=(3,0,.12) if view.endswith('side') else (.12,-3 if view.endswith('front') else 3,.12)
    camera.location=target+q@Vector(offset)
    camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
    return camera


def anatomy_inventory(bpy):
    """Actual joint frames and ownership, not a pose-quality assertion."""
    rig=bpy.data.objects['MF coherent Nihang rig'];body=bpy.data.objects['MF coherent Nihang body']
    names=[n for n in rig.data.bones.keys() if n.startswith(('upperarm','lowerarm','clavicle','shoulder','wrist'))]
    bones={n:dict(parent=rig.data.bones[n].parent.name if rig.data.bones[n].parent else None,
        rest_head=list(rig.data.bones[n].head_local),rest_tail=list(rig.data.bones[n].tail_local),
        rest_matrix=[list(r) for r in rig.data.bones[n].matrix_local],
        pose_matrix=[list(r) for r in rig.pose.bones[n].matrix],
        basis=[list(r) for r in rig.pose.bones[n].matrix_basis],
        deform=rig.data.bones[n].use_deform) for n in names}
    weights={n:[] for n in names}
    for v in body.data.vertices:
        for g in v.groups:
            name=body.vertex_groups[g.group].name
            if name in weights and g.weight>.05: weights[name].append([*v.co,g.weight])
    return dict(bones=bones,weighted_vertices=weights,
        body_matrix=[list(r) for r in body.matrix_world],rig_matrix=[list(r) for r in rig.matrix_world],
        modifiers=[dict(name=m.name,type=m.type,render=m.show_render,
          preserve_volume=getattr(m,'use_deform_preserve_volume',None)) for m in body.modifiers])


def cast_inventory(bpy):
    """Read-only first supporting actors; inspect real owners before adapting."""
    from mathutils import Vector
    roots=[bpy.data.objects['mounted leader']]
    crowd=sorted([o for o in bpy.data.objects if o.name.startswith('FOOT WARRIOR ')],key=lambda o:o.name)
    if not crowd:raise ValueError('CAST_CROWD_MISSING')
    roots.append(crowd[0]);objects={};materials={}
    for root in roots:
        for obj in [root,*root.children_recursive]:
            row={'type':obj.type,'parent':obj.parent.name if obj.parent else None,'hidden':obj.hide_render,
                 'world':[[float(v) for v in r] for r in obj.matrix_world],
                 'local':[[float(v) for v in r] for r in obj.matrix_local]}
            if obj.type=='MESH':
                row.update(vertices=len(obj.data.vertices),polygons=len(obj.data.polygons),
                           smooth_polygons=sum(p.use_smooth for p in obj.data.polygons),
                           uv_layers=[u.name for u in obj.data.uv_layers],
                           shape_keys=len(obj.data.shape_keys.key_blocks) if obj.data.shape_keys else 0,
                           modifiers=[{'name':m.name,'type':m.type,'render':m.show_render} for m in obj.modifiers])
                points=[Vector(v) for v in obj.bound_box]
                row['local_bounds']={k:[fun(p[i] for p in points) for i in range(3)] for k,fun in [('min',min),('max',max)]}
            if obj.type=='CURVE':row.update(splines=len(obj.data.splines),bevel_depth=obj.data.bevel_depth)
            if obj.data and hasattr(obj.data,'materials'):
                row['materials']=[m.name if m else None for m in obj.data.materials]
                for mat in obj.data.materials:
                    if mat is None or mat.name in materials:continue
                    nodes={}
                    for n in mat.node_tree.nodes if mat.use_nodes else []:
                        inputs={}
                        for socket in n.inputs:
                            if not hasattr(socket,'default_value'):continue
                            value=socket.default_value
                            if isinstance(value,(str,bool,int,float)):inputs[socket.name]={'value':value,'linked':socket.is_linked}
                            elif hasattr(value,'__iter__'):inputs[socket.name]={'value':list(value),'linked':socket.is_linked}
                        nodes[n.name]={'type':n.bl_idname,'inputs':inputs}
                        if hasattr(n,'color_ramp'):nodes[n.name]['ramp']=[{'position':e.position,'color':list(e.color)} for e in n.color_ramp.elements]
                    materials[mat.name]={'nodes':nodes}
            objects[obj.name]=row
    return {'frame':bpy.context.scene.frame_current,'actors':[r.name for r in roots],
            'objects':objects,'materials':materials,'scope':'Actual supporting-actor ownership, topology counts, UVs, cached poses and material parameters; no mutation or appearance pass.'}


def rig_inventory(bpy):
    """Read-only ownership evidence. Never execute asset scripts or repair by inference."""
    rig = bpy.data.objects.get('horse.rig')
    if rig is None or rig.type != 'ARMATURE':
        raise ValueError('NIHANG_HORSE_RIG_MISSING')
    def vector(v): return [float(x) for x in v]
    def matrix(m): return [vector(row) for row in m]
    bones = {}
    for b in rig.pose.bones:
        constraints = []
        for c in b.constraints:
            row = {'name': c.name, 'type': c.type, 'influence': c.influence,
                   'mute': c.mute, 'valid': c.is_valid}
            for key in ('target', 'pole_target'):
                target = getattr(c, key, None)
                row[key] = target.name if target else None
            for key in ('subtarget', 'pole_subtarget', 'chain_count', 'pole_angle',
                        'use_stretch', 'owner_space', 'target_space', 'mix_mode'):
                if hasattr(c, key): row[key] = getattr(c, key)
            constraints.append(row)
        bones[b.name] = {'parent': b.parent.name if b.parent else None,
            'deform': b.bone.use_deform, 'head_rest': vector(b.bone.head_local),
            'tail_rest': vector(b.bone.tail_local), 'rest': matrix(b.bone.matrix_local),
            'head': vector(b.head), 'tail': vector(b.tail), 'matrix': matrix(b.matrix),
            'basis': matrix(b.matrix_basis), 'constraints': constraints,
            'properties': {k: v for k, v in b.items() if isinstance(v, (int, float, str, bool))}}
    drivers = []
    for owner in (rig, rig.data):
        ad = owner.animation_data
        for fc in ad.drivers if ad else []:
            d = fc.driver
            drivers.append({'owner': owner.name, 'owner_type': type(owner).__name__,
                'path': fc.data_path, 'index': fc.array_index, 'type': d.type,
                'valid': d.is_valid, 'expression': d.expression,
                'variables': [{'name': v.name, 'type': v.type,
                    'targets': [{'id': t.id.name if t.id else None, 'id_type': t.id_type,
                                 'data_path': t.data_path, 'bone_target': t.bone_target}
                                for t in v.targets]} for v in d.variables]})
    meshes = []
    for obj in bpy.data.objects:
        if obj.type != 'MESH': continue
        mods = [m for m in obj.modifiers if m.type == 'ARMATURE' and m.object == rig]
        if not mods: continue
        meshes.append({'name': obj.name, 'vertices': len(obj.data.vertices),
            'groups': [g.name for g in obj.vertex_groups],
            'modifiers': [{'name': m.name, 'type': m.type, 'viewport': m.show_viewport,
                           'render': m.show_render} for m in obj.modifiers]})
    # Bounded rest-space surface evidence for headstall placement. Bone tails
    # are control landmarks, not anatomical muzzle/eye locations.
    head_surface = {}
    horse = bpy.data.objects.get('horse')
    if horse is not None and horse.type == 'MESH':
        transform = rig.matrix_world.inverted() @ horse.matrix_world
        groups = {g.index:g.name for g in horse.vertex_groups}
        verts = [(v.index, transform @ v.co) for v in horse.data.vertices
                 if sum(g.weight for g in v.groups if groups.get(g.group) in
                        {'DEF-head','DEF-jaw'}) > .5]
        if verts:
            head_surface['bounds'] = [[min(p[k] for _,p in verts),max(p[k] for _,p in verts)] for k in range(3)]
            head_surface['vertex_count'] = len(verts)
            head_surface['sections'] = []
            lo,hi=head_surface['bounds'][1]
            for i in range(16):
                y=lo+(hi-lo)*(i+.5)/16
                points=[p for _,p in verts if abs(p.y-y)<(hi-lo)/32]
                if points:head_surface['sections'].append({'y':y,'count':len(points),
                    'x':[min(p.x for p in points),max(p.x for p in points)],
                    'z':[min(p.z for p in points),max(p.z for p in points)]})
            head_surface['materials']={}
            for index,mat in enumerate(horse.data.materials):
                ids={v for poly in horse.data.polygons if poly.material_index==index for v in poly.vertices}
                points=[p for v,p in verts if v in ids]
                if points:head_surface['materials'][str(index)]={'name':mat.name if mat else None,'count':len(points),
                    'bounds':[[min(p[k] for p in points),max(p[k] for p in points)] for k in range(3)]}
    head_center=rig.matrix_world@rig.pose.bones['DEF-head'].head
    nearby=[]
    for obj in bpy.context.scene.objects:
        if obj.type not in {'MESH','CURVE'} or obj.hide_render:continue
        from mathutils import Vector
        world=[obj.matrix_world@Vector(v) for v in obj.bound_box]
        lo=[min(v[k] for v in world) for k in range(3)];hi=[max(v[k] for v in world) for k in range(3)]
        distance=sum(max(lo[k]-head_center[k],0,head_center[k]-hi[k])**2 for k in range(3))**.5
        if distance>.65 and 'rein' not in obj.name.lower():continue
        row={'name':obj.name,'type':obj.type,'data':obj.data.name,'parent':obj.parent.name if obj.parent else None,
             'bbox_distance':distance,'materials':[{'name':slot.material.name if slot.material else None,'link':slot.link} for slot in obj.material_slots],
             'modifiers':[{'name':m.name,'type':m.type} for m in obj.modifiers]}
        if obj.type=='CURVE':
            row['splines']=[{'type':sp.type,'material_index':sp.material_index,'points':[vector(obj.matrix_world@Vector(p.co[:3])) for p in sp.points]} for sp in obj.data.splines if len(sp.points)<=20]
            row['shape_keys']=obj.data.shape_keys.name if obj.data.shape_keys else None
        nearby.append(row)
    return {'rig': rig.name, 'world': matrix(rig.matrix_world), 'bones': bones,
            'drivers': drivers, 'deformed_meshes': meshes,
            'head_surface_rest':head_surface,
            'near_head_visible_objects':nearby,
            'scope': 'Read-only horse controls, rest/evaluated joints, constraint ownership and driver target paths.'}


def digest_file(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def selected_state(bpy, frame):
    scene = bpy.context.scene
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    def matrix(m):
        return [[round(float(v), 6) for v in row] for row in m]
    result = {'frame': frame, 'objects': {}, 'camera': scene.camera.name if scene.camera else None,
              'object_count': len(bpy.data.objects)}
    if scene.name=='MF402 horse qualification studio':
        # Source-qualified standalone derivative. Old production objects and
        # invalid legacy drivers are intentionally absent, not waived.
        if not scene.camera:raise ValueError('HORSE402_CAMERA_MISSING')
        result.update(camera_matrix=matrix(scene.camera.matrix_world),camera_lens=scene.camera.data.lens,
                      horse402=horse402_module().inventory(bpy),authored_meshes={})
        if result['horse402'] is None:raise ValueError('HORSE402_SOURCE_MISSING')
        return result
    # In the isolated neutral proof, production objects belong to another scene.
    # A fresh open leaves their unevaluated matrices at identity. Evaluate their
    # owning scene explicitly; never compare cached old matrices with identities.
    if scene.name in {'MF neutral garment studio','MF383 Warhorse studio','MF402 horse qualification studio'}:
        owners=[s for s in bpy.data.scenes if s!=scene and all(n in s.objects for n in OBJECTS)]
        if len(owners)!=1:raise ValueError('NEUTRAL_SOURCE_SCENE_AMBIGUOUS')
        bpy.context.window.scene=owners[0];owners[0].frame_set(frame);bpy.context.view_layer.update()
    for name in OBJECTS:
        obj = bpy.data.objects.get(name)
        if obj is None:
            raise ValueError('NIHANG_REQUIRED_OBJECT_MISSING:' + name)
        result['objects'][name] = {'type': obj.type, 'world': matrix(obj.matrix_world),
            'parent': obj.parent.name if obj.parent else None}
        if obj.pose:
            result['objects'][name]['bones'] = {bone.name: {
                'matrix': matrix(bone.matrix), 'basis': matrix(bone.matrix_basis)}
                for bone in sorted(obj.pose.bones, key=lambda b: b.name)}
    if bpy.context.window.scene!=scene:
        bpy.context.window.scene=scene;scene.frame_set(frame);bpy.context.view_layer.update()
    if not scene.camera:
        raise ValueError('NIHANG_CAMERA_MISSING')
    result['camera_matrix'] = matrix(scene.camera.matrix_world)
    result['camera_lens'] = scene.camera.data.lens
    result['authored_meshes'] = {}
    for obj in bpy.data.objects:
        if obj.type == 'MESH' and (obj.name.startswith('MF Nihang ') or obj.get('mf_supporting_appearance')):
            geometry = {'vertices': [[round(float(x), 6) for x in v.co] for v in obj.data.vertices],
                        'faces': [list(p.vertices) for p in obj.data.polygons]}
            mats = []
            for mat in obj.data.materials:
                node = mat.node_tree.nodes.get('Principled BSDF') if mat and mat.use_nodes else None
                if node:
                    mats.append({'color': list(node.inputs['Base Color'].default_value),
                                 'roughness': node.inputs['Roughness'].default_value})
            result['authored_meshes'][obj.name] = {'geometry_hash': hashlib.sha256(
                json.dumps(geometry, sort_keys=True).encode()).hexdigest(),
                'vertices': len(obj.data.vertices), 'faces': len(obj.data.polygons), 'materials': mats}
    if bpy.data.objects.get('MF402 abhay rig'):
        result['horse402'] = horse402_module().inventory(bpy)
    if bpy.data.objects.get('MF383 Warhorse rig'):
        result['warhorse383'] = warhorse_module().inventory(bpy)
        result['warhorse384'] = warhorse384_module().inventory(bpy)
    return result


def script_diagnostics(bpy):
    """Inspect untrusted embedded code as DATA; never execute or register it.

    Autoexec warning alone is not a failed dependency. Only Blender's simple
    expression evaluator is admitted; Python namespace drivers stay blocked.
    """
    texts = []
    for item in bpy.data.texts:
        body = item.as_string()
        if len(body.encode()) > 256000:
            raise ValueError('NIHANG_EMBEDDED_TEXT_TOO_LARGE')
        texts.append({'name': item.name, 'use_module': bool(item.use_module),
                      'sha256': hashlib.sha256(body.encode()).hexdigest(), 'body': body})
    drivers = []
    # All animation-capable IDs, including shape keys and material node trees.
    visited = set()
    def inspect(item):
        if item.as_pointer() in visited:
            return
        visited.add(item.as_pointer())
        data = getattr(item, 'animation_data', None)
        for curve in data.drivers if data else []:
            d = curve.driver
            drivers.append({'owner': item.name, 'owner_type': type(item).__name__, 'users': item.users,
                'path': curve.data_path, 'index': curve.array_index,
                'type': d.type, 'expression': d.expression, 'valid': bool(d.is_valid),
                'simple': bool(d.is_simple_expression),
                'targets': [{'name': v.name, 'type': v.type, 'ids': [t.id.name if t.id else None for t in v.targets]}
                            for v in d.variables]})
        tree = getattr(item, 'node_tree', None)
        if tree: inspect(tree)
    for prop in bpy.data.bl_rna.properties:
        if prop.type == 'COLLECTION':
            for item in getattr(bpy.data, prop.identifier):
                if isinstance(item, bpy.types.ID): inspect(item)
    blocked = [d for d in drivers if d['users'] > 0 and
               (not d['valid'] or (d['type'] == 'SCRIPTED' and not d['simple']))]
    legacy = hashlib.sha256(json.dumps(blocked, sort_keys=True).encode()).hexdigest() == LEGACY_DRIVER_DEFECT
    return {'autoexec_warning': bool(bpy.app.autoexec_fail),
            'message': bpy.app.autoexec_fail_message, 'embedded_texts': texts, 'drivers': drivers,
            'blocked_drivers': [] if legacy else blocked,
            'known_source_defects': blocked if legacy else [],
            'rig_qualified': not blocked,
            'orphan_driver_count': sum(d['users'] == 0 for d in drivers)}


def dependency_relevant(collection, item, linked_ids=None):
    """A fully appended, unused library is input provenance, not a live link.

    Blender drops that orphan ID on save/reopen. Keep input provenance in the
    admitted source bindings; retain every actually used/fake-user library here.
    Other dependency collections are unchanged.
    """
    if collection!='libraries':return True
    if linked_ids is not None:
        return any(getattr(block,'library',None)==item for block in linked_ids)
    return item.users!=0 or item.use_fake_user


def dependencies(bpy, root):
    """Scoped external-file inventory; not complete simulation portability."""
    found = {}
    # Appending can leave nonzero weak provenance users on a library ID, even
    # though no data remains externally linked. Inventory actual linked IDs;
    # the admitted donor hash remains immutable input provenance separately.
    all_ids=list(bpy.data.user_map())
    for collection in ('images', 'libraries', 'cache_files', 'movieclips', 'sounds', 'fonts', 'volumes'):
        for item in getattr(bpy.data, collection):
            if not dependency_relevant(collection,item,all_ids):continue
            filename = getattr(item, 'filepath', '')
            if not filename or filename == '<builtin>' or getattr(item, 'packed_file', None):
                continue
            if collection == 'images' and item.source in {'GENERATED', 'VIEWER'}:
                continue
            resolved = Path(bpy.path.abspath(filename, library=getattr(item, 'library', None))).resolve()
            if not resolved.is_relative_to(root):
                raise ValueError('NIHANG_EXTERNAL_DEPENDENCY_OUTSIDE_ROOT:' + item.name)
            if resolved.suffix.lower() not in {'.png', '.jpg', '.jpeg', '.exr', '.hdr', '.tif', '.tiff', '.webp',
                    '.blend', '.abc', '.vdb', '.usd', '.usdc', '.ogg', '.wav', '.mp3', '.mp4', '.mov', '.bphys'}:
                raise ValueError('NIHANG_UNSUPPORTED_DEPENDENCY:' + item.name)
            if not resolved.is_file():
                raise ValueError('NIHANG_MISSING_DEPENDENCY:' + item.name)
            rel = str(resolved.relative_to(root))
            found[rel] = {'path': rel, 'sha256': digest_file(resolved)}
    return {'bindings': found, 'scope': 'Images, libraries, cache_files, clips, sounds, fonts, volumes; '
            'not arbitrary node paths or complete simulation-cache closure'}


def snapshot_frame463(recipe, loaded_frame, prepared_end=None):
    """Snapshot read-only463 sources at their loaded baseline, not a picture time.

    Requested frame/view/image content is unchanged. Legacy sources retain their
    existing behavior. A scoped cache cannot silently support later pictures.
    """
    if prepared_end is None or recipe['operation']!='nihang_frames':
        return recipe['frame']
    if prepared_end!=391 or not 252<=loaded_frame<=prepared_end:
        raise ValueError('FLAG463_SOURCE_CLOCK')
    frames=recipe.get('frames',[recipe['frame']])
    if any(not 252<=f<=prepared_end for f in frames):
        raise ValueError('FLAG463_PICTURE_OUTSIDE_PREPARED_CLOCK')
    return loaded_frame


def run(out, job):
    if job.get("recipe",{}).get("view") == "sikh_rider_head_study":
        from types import SimpleNamespace
        return rider_module().study(out,job,SimpleNamespace(script_diagnostics=script_diagnostics,dependencies=dependencies))
    import bpy
    recipe = validate(job['recipe'])
    parent = Path(job['parent_native']).resolve(strict=True)
    root = Path(job['repository_root']).resolve(strict=True)
    if parent == (out / 'scene.blend').resolve() or not parent.is_relative_to(root):
        raise ValueError('NIHANG_PARENT_BOUNDARY')
    bpy.ops.wm.open_mainfile(filepath=str(parent), load_ui=False, use_scripts=False)
    source_scene=bpy.context.scene
    rr=bpy.data.objects.get('MF coherent Nihang rig');source_form_use(rr.get('grip481_source_form_only') if rr else None,recipe,rr.get('connection519_verified_window') if rr else None,rr.get('connection521_diagnostic_only') if rr else None,rr.get('hoist530_diagnostic') if rr else None,rr.get('hoist530_pose_only') if rr else None,rr.get('flag530_current_pole') if rr else None)
    prepared=source_scene.get('flag463_valid_end') if source_scene.get('flag463_refreshed')==1 else None
    state = selected_state(bpy, snapshot_frame463(recipe,source_scene.frame_current,prepared))
    diagnostics = script_diagnostics(bpy)
    (out / 'script-diagnostics.json').write_text(json.dumps(diagnostics, indent=2) + '\n')
    if diagnostics['blocked_drivers']:
        raise ValueError('NIHANG_UNSAFE_OR_INVALID_DRIVER')
    deps = dependencies(bpy, root)
    (out / 'snapshot.json').write_text(json.dumps(state, sort_keys=True, indent=2) + '\n')
    (out / 'dependencies.json').write_text(json.dumps(deps, sort_keys=True, indent=2) + '\n')
    artifacts = ['snapshot.json', 'dependencies.json']
    if recipe['operation']=='nihang_cast_inspect':
        (out/'cast.json').write_text(json.dumps(cast_inventory(bpy),indent=2)+'\n')
        artifacts.append('cast.json')
    elif recipe['operation'] == 'nihang_rig_inspect':
        (out / 'rig.json').write_text(json.dumps(rig_inventory(bpy), indent=2) + '\n')
        artifacts.append('rig.json')
    elif recipe['operation'] == 'nihang_save':
        bpy.context.preferences.filepaths.save_version = 0
        # Remap relative external paths so relocation does not change their target.
        bpy.ops.wm.save_as_mainfile(filepath=str(out / 'scene.blend'), check_existing=False,
                                  compress=True, relative_remap=True)
        artifacts.append('scene.blend')
    else:
        scene = bpy.context.scene
        clip_rig=bpy.data.objects.get('MF coherent Nihang rig')
        motion_clip_use530(clip_rig.get('hoist530_motion_window') if clip_rig else None,recipe)
        coverage_view='shot425_leader' if recipe.get('view') in {'leader_fullrear455','connection519_drop_full'} else recipe.get('view','')
        coverage424=coverage_view.startswith(('shot424_','shot425_'))
        scene.render.engine = render_engine_for_view(recipe.get('view',''))
        if scene.render.engine=='BLENDER_EEVEE':scene.eevee.taa_render_samples=recipe['samples']
        scene.cycles.device = 'CPU'
        scene.cycles.samples = recipe['samples']
        scene.cycles.seed = 333
        # Reuse static render data within this serial chunk. This is not a new
        # render style; repeated327 image controls must still match exactly.
        scene.render.use_persistent_data = not coverage424
        scene.render.resolution_x = recipe['width']
        scene.render.resolution_y = recipe['height']
        scene.render.resolution_percentage = 100
        scene.render.image_settings.file_format = 'PNG'
        frames=recipe.get('frames',[recipe['frame']]);manifest=[]
        for frame in frames:
            scene.frame_set(frame);bpy.context.view_layer.update()
            view=recipe.get('view','production');original_camera=scene.camera
            temp=diagnostic_camera(bpy,view) if view!='production' else None
            if temp:scene.camera=temp
            bpy.context.view_layer.update()
            if recipe['operation']=='nihang_evidence517':
                import importlib.util
                spec=importlib.util.spec_from_file_location('mf_evidence517',Path(__file__).with_name('evidence517.py'))
                module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
                report=module.probe(bpy,scene,out)
                (out/'evidence517.json').write_text(json.dumps(report,indent=2)+'\n')
                artifacts.append('evidence517.json')
                artifacts.append('readback517.npz')
                if not report['frozen_after_restore']:
                    raise ValueError('EVIDENCE517_RESTORE_MISMATCH; retained evidence517.json')
            filename='frame.png' if frame==recipe['frame'] else f'frame-{frame:04d}.png'
            scene.render.filepath = str(out / filename)
            camera_matrix=[[float(v) for v in row] for row in scene.camera.matrix_world]
            coverage_landmarks=None
            if coverage424:
                coverage_landmarks=coverage424_module(coverage_view).landmarks(bpy,scene.camera)
            actual_ground524=None
            rig524=bpy.data.objects.get('MF coherent Nihang rig')
            if rig524 and rig524.get('connection519_verified_window')=='drop524-diagnostic-276:300':
                import importlib.util
                spec524=importlib.util.spec_from_file_location('mf_ground524_probe',Path(__file__).with_name('nihang_grip475_field.py'))
                ground524=importlib.util.module_from_spec(spec524);spec524.loader.exec_module(ground524)
                shaft524=bpy.data.objects['leader spear shaft'].evaluated_get(bpy.context.evaluated_depsgraph_get())
                mesh524=shaft524.to_mesh()
                try:cap524=min((shaft524.matrix_world@v.co for v in mesh524.vertices),key=lambda p:p.z)
                finally:shaft524.to_mesh_clear()
                z524=ground524.ground_owned(bpy,scene,cap524)
                actual_ground524=dict(point=list(cap524),ground_z=z524,clearance=float(cap524.z-z524),ground_owner=ground524.ground_owned.last_hit[1])
                if actual_ground524['clearance']<-.003:raise ValueError('DROP524_REOPENED_GROUND_PENETRATION')
            hidden524=[]
            if view=='connection519_drop_full':
                for ob in scene.objects:
                    if 'flag' in ob.name.lower() or 'pennant' in ob.name.lower():
                        hidden524.append((ob,ob.hide_render));ob.hide_render=True
            try:bpy.ops.render.render(write_still=True)
            finally:
                for ob,hidden in hidden524:ob.hide_render=hidden
                scene.camera=original_camera
                if temp:
                    data=temp.data;bpy.data.objects.remove(temp,do_unlink=True);bpy.data.cameras.remove(data)
                if view.startswith('hand433_') or view in {'rein441_R_A','rein441_R_B','rein441_R_edge'}:
                    import importlib.util
                    spec=importlib.util.spec_from_file_location('mf_hand433_cleanup',Path(__file__).with_name('nihang_hand433.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.cleanup(bpy)
                if view.startswith('horse_form_'):
                    for ob in list(bpy.data.objects):
                        if ob.name.startswith('374 form diagnostic '):
                            data=ob.data;bpy.data.objects.remove(ob,do_unlink=True);bpy.data.lights.remove(data)
                if view in GRIP482_VIEWS:
                    for ob in list(bpy.data.objects):
                        if ob.name.startswith('482 temporary inspection fill'):
                            data=ob.data;bpy.data.objects.remove(ob,do_unlink=True);bpy.data.lights.remove(data)
                if view in WRIST508_VIEWS:
                    for ob in list(bpy.data.objects):
                        if ob.name.startswith('508 fixed550thumb fill'):
                            data=ob.data;bpy.data.objects.remove(ob,do_unlink=True);bpy.data.lights.remove(data)
                if view.startswith('leader_face'):
                    for ob in list(bpy.data.objects):
                        if ob.name.startswith('353 face diagnostic fill'):
                            data=ob.data;bpy.data.objects.remove(ob,do_unlink=True);bpy.data.lights.remove(data)
            manifest.append({'frame':frame,'file':filename,'sha256':digest_file(out/filename),
                             'view':view,'camera_matrix':camera_matrix,
                             'engine':scene.render.engine,'samples':recipe['samples'],
                             'source_clock':playback_clock(scene)})
            if actual_ground524 is not None:manifest[-1]['actual_ground524']=actual_ground524
            if view in GRIP482_VIEWS:manifest[-1]['inspection482']=dict(**grip482_camera_spec(view),pose_unchanged=True,lighting='Temporary camera-side soft fill; inspection only, never saved to source')
            if view in GRIP481_VIEWS:manifest[-1]['native_grip_control481']=json.loads(bpy.data.objects['MF coherent Nihang rig']['grip481_control'])
            if coverage_landmarks is not None:manifest[-1]['coverage424']=coverage_landmarks
            if view in ANATOMY_VIEWS:
                manifest[-1]['anatomy']=anatomy_inventory(bpy)
                for ob in list(bpy.data.objects):
                    if ob.name.startswith('351 anatomy '):bpy.data.objects.remove(ob,do_unlink=True)
        if recipe['operation'] in {'nihang_frames','nihang_evidence517'}:
            (out/'frames.json').write_text(json.dumps(manifest,indent=2)+'\n')
            artifacts.append('frames.json')
        artifacts.append('frame.png')
    return artifacts
