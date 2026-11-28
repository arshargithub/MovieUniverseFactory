"""Reviewed numeric authoring vocabulary. Never executes recipe code or paths.

This is a transport, not a choreography algorithm or quality judge. Native
recipes and target names must additionally be admitted in the production plan.
"""
import json
import math
from pathlib import Path


def vector(value, size, bound):
    return (isinstance(value, list) and len(value) == size and
            all(type(x) in (int, float) and math.isfinite(x) and abs(x) <= bound for x in value))


def rider_module(dressed=False,loft=False):
    import importlib.util
    spec = importlib.util.spec_from_file_location('mf_sikh_rider_head', Path(__file__).with_name('sikh_rider_loft.py' if loft else ('sikh_rider_dress.py' if dressed else 'sikh_rider_head.py')))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate(recipe):
    if not isinstance(recipe, dict) or set(recipe) != {'operation', 'frame', 'width', 'height', 'samples', 'edits'}:
        raise ValueError('PATCH_FIELDS')
    for key, lo, hi in [('frame', 252, 441), ('width', 64, 1080), ('height', 64, 1920), ('samples', 1, 32)]:
        if type(recipe[key]) is not int or not lo <= recipe[key] <= hi:
            raise ValueError('PATCH_BOUND:' + key)
    if recipe['operation'] != 'nihang_patch' or not isinstance(recipe['edits'], list) or not 1 <= len(recipe['edits']) <= 4096:
        raise ValueError('PATCH_OPERATION_OR_COUNT')
    for edit in recipe['edits']:
        if not isinstance(edit, dict): raise ValueError('PATCH_EDIT')
        kind = edit.get('kind')
        name = edit.get('target')
        if not isinstance(name, str) or not name or len(name) > 128 or any(c in name for c in '/\\\n'):
            raise ValueError('PATCH_TARGET')
        if kind == 'sikh_rider_surface_loft':
            rider_module(loft=True).validate(recipe)
        elif kind == 'sikh_rider_dressed_head':
            rider_module(dressed=True).validate(recipe)
        elif kind == 'sikh_rider_facebuilder_fit':
            rider_module().validate_fit(recipe)
        elif kind == 'mounted_connection519':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_connection519',Path(__file__).with_name('nihang_connection519.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_grip_fk482':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_fk482',Path(__file__).with_name('nihang_grip_fk482.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_powergrip481':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_power481',Path(__file__).with_name('nihang_powergrip481.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_grip479':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grip479',Path(__file__).with_name('nihang_grip479.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_grip475_field':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_field475',Path(__file__).with_name('nihang_grip475_field.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_thumb477':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_thumb477',Path(__file__).with_name('nihang_thumb477.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_thumb475':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_thumb475',Path(__file__).with_name('nihang_thumb475.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_grip475':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grip475',Path(__file__).with_name('nihang_grip475.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_grip474':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grip474',Path(__file__).with_name('nihang_grip474.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_spear471':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear471',Path(__file__).with_name('nihang_spear471.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_spear469':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear469',Path(__file__).with_name('nihang_spear469.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_rein466':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_rein466',Path(__file__).with_name('nihang_rein466.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_arms463':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_arms463',Path(__file__).with_name('nihang_arms463.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind in {'mounted_lift457','mounted_flag457_refresh'}:
            import importlib.util
            file='nihang_lift457.py' if kind=='mounted_lift457' else 'nihang_flag457.py'
            spec=importlib.util.spec_from_file_location('mf_articulation457',Path(__file__).with_name(file));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_wrist457':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_wrist457',Path(__file__).with_name('nihang_wrist457.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_flag455_refresh':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_flag455',Path(__file__).with_name('nihang_flag455.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_spear455_station':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_station455',Path(__file__).with_name('nihang_spear455.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate_station(edit)
        elif kind == 'mounted_spear455_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear455',Path(__file__).with_name('nihang_spear455.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_rein_transition454_repair':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_repair454',Path(__file__).with_name('nihang_repair454.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_hand454_transition_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_transition454',Path(__file__).with_name('nihang_transition454.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_right_support454':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_support454',Path(__file__).with_name('nihang_support454.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_rein441_pose':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_rein441_validate',Path(__file__).with_name('nihang_rein441.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_grasp440_transfer':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grasp440_validate',Path(__file__).with_name('nihang_grasp440.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_grasp439_pose':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grasp439_validate',Path(__file__).with_name('nihang_grasp439.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_spear436_skinfit':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear436_validate',Path(__file__).with_name('nihang_spear436.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_spear435_fingers':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear435_validate',Path(__file__).with_name('nihang_spear435.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_spear434_alignment':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear434_validate',Path(__file__).with_name('nihang_spear434.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_hand433_control':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_hand433',Path(__file__).with_name('nihang_hand433.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_leader432_balance':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_balance432',Path(__file__).with_name('nihang_balance432.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_leader431_plant':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_plant431',Path(__file__).with_name('nihang_plant431.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_leader429_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_leader429',Path(__file__).with_name('nihang_leader429.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind in {'mounted_tail426_inspect','mounted_tail426_build'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_tail426',Path(__file__).with_name('nihang_tail426.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind in {'mounted_anatomy389_contour','mounted_anatomy389_skinning','mounted_anatomy387_owner_target','mounted_anatomy388_corrective_control','mounted_upperarm387_rigid','mounted_anatomy387_static_control','mounted_anatomy387_static_target','mounted_articulation387_calibrated','mounted_articulation387','mounted_anatomy386_export','mounted_anatomy386_target','mounted_anatomy386_reference','mounted_anatomy386_clay','mounted_anatomy386_raw_control','mounted_anatomy386_rest','mounted_anatomy386_form','mounted_anatomy386_pectoral','mounted_anatomy386_connected','mounted_anatomy386_weights','mounted_anatomy386_weights_core','mounted_anatomy386_bind_preserve','mounted_anatomy386_bind_core','mounted_anatomy386_rigid_support','mounted_anatomy386_dominant_support','mounted_anatomy386_muscle_contract'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_anatomy386',Path(__file__).with_name('nihang_anatomy386.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'warhorse_surface384','warhorse_headblend384','warhorse_headrebuild384','warhorse_headgraft384'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_warhorse384',Path(__file__).with_name('warhorse384.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind=='mounted_causal409_export':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_causal409',Path(__file__).with_name('horse_causal409.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'abhay_import402','abhay_retarget402','abhay_retarget_aim404'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_horse402',Path(__file__).with_name('horse402.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'warhorse_import383','warhorse_retarget383','warhorse_ground383'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_warhorse383',Path(__file__).with_name('warhorse383.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'mounted_forequarter381','mounted_forequarter381_donor_inspect','mounted_forequarter381_data'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_forequarter381',Path(__file__).with_name('nihang_forequarter381.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'mounted_horse_chest380','mounted_horse_chest380_coat'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_chest380',Path(__file__).with_name('nihang_chest380.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_horse_chest379':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_chest379',Path(__file__).with_name('nihang_chest379.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_horse_cache376':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_cache376',Path(__file__).with_name('nihang_cache376.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_horse_multiform376':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_multiform376',Path(__file__).with_name('nihang_multiform376.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'mounted_horse_pose376_inspect','mounted_horse_pose376_correct'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_pose376',Path(__file__).with_name('nihang_pose376.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_horse_corrective375':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_corrective375',Path(__file__).with_name('nihang_corrective375.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_horse_deform375_weights':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_weight375',Path(__file__).with_name('nihang_weights375.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_horse_deform375_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_deform375',Path(__file__).with_name('nihang_deform375.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'mounted_horseform374_sculpt','mounted_horseform374_contact'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_sculpt374',Path(__file__).with_name('nihang_sculpt374.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_horseform374_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_form374',Path(__file__).with_name('nihang_form374.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_padcontact369':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_pad369',Path(__file__).with_name('nihang_padcontact369.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'mounted_crest372','mounted_crest372_contact'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_crest372',Path(__file__).with_name('nihang_crest372.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind in {'mounted_landing373','mounted_landing373_contact'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_landing373',Path(__file__).with_name('nihang_landing373.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_apex371':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_apex371',Path(__file__).with_name('nihang_apex371.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_prep367':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_prep367',Path(__file__).with_name('nihang_prep367.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(edit)
        elif kind == 'mounted_prepaudit367':
            if set(edit)!={'kind','target'} or name!='mounted leader':raise ValueError('PREP367_AUDIT_FIELDS')
        elif kind == 'repair_bbone_targets':
            if set(edit) != {'kind','target'} or name != 'horse.rig':
                raise ValueError('PATCH_REPAIR_FIELDS')
        elif kind=='neutral_garment_proof':
            if set(edit)!={'kind','target','phase'} or name!='mounted leader' or edit['phase'] not in {'neutral','bend'}:
                raise ValueError('PATCH_NEUTRAL_FIELDS')
        elif kind=='neutral_actor_transfer':
            if set(edit)!={'kind','target','phase'} or name!='mounted leader' or edit['phase'] not in {'leader','near_crowd'}:
                raise ValueError('PATCH_TRANSFER_FIELDS')
        elif kind in {'coherent_actor','coherent_refit','mounted_finish345','mounted_cloth345','mounted_whole347','mounted_anatomy351','mounted_arm352','mounted_cloth352','mounted_cloth352_refine','mounted_waist353','mounted_waist353_attach','mounted_tack358','mounted_rein358','mounted_coat357','mounted_fabric357','mounted_trim357','mounted_surface357','mounted_groom357','mounted_beard357','mounted_tack354','mounted_face354','mounted_form354','mounted_finish353','mounted_motion353','mounted_integrate353','mounted_gesture353'}:
            if set(edit)!={'kind','target'} or name!='mounted leader':raise ValueError('PATCH_ACTOR_FIELDS')
        elif kind in {'mounted_flagcontrol363','mounted_flag363','mounted_chest363','mounted_performance363','mounted_thumb363','mounted_fist363','mounted_repair363','mounted_grip363','mounted_hand363','mounted_audit363','mounted_finish362','mounted_layers361','mounted_look361','mounted_rein361','mounted_rein361_audit','mounted_beard361'}:
            if set(edit)!={'kind','target'} or name!='mounted leader':raise ValueError('PATCH_ACTOR_FIELDS')
        elif kind=='supporting_look':
            if set(edit)!={'kind','target'} or name!='mounted leader':raise ValueError('PATCH_LOOK_FIELDS')
        elif kind=='supporting_finish':
            if set(edit)!={'kind','target'} or name!='mounted leader':raise ValueError('PATCH_FINISH_FIELDS')
        elif kind == 'supported_motion':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_motion',Path(__file__).with_name('nihang_motion.py'))
            motion=importlib.util.module_from_spec(spec);spec.loader.exec_module(motion)
            motion.validate(edit)
        elif kind == 'supported_pose':
            if set(edit) != {'kind','target','frame','pitch','hip_back','hip_drop','neck_pitch','poll_pitch'} or name != 'horse.rig':
                raise ValueError('PATCH_SUPPORT_FIELDS')
            if type(edit['frame']) is not int or not 252 <= edit['frame'] <= 441:
                raise ValueError('PATCH_SUPPORT_FRAME')
            for key, lo, hi in [('pitch',-1.1,-.3),('hip_back',-.2,.4),('hip_drop',0,.45),('neck_pitch',-.4,.8),('poll_pitch',0,1.2)]:
                if type(edit[key]) not in (int,float) or not math.isfinite(edit[key]) or not lo<=edit[key]<=hi:
                    raise ValueError('PATCH_SUPPORT_BOUND:'+key)
        elif kind == 'mounted_pivot416':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_pivot416',Path(__file__).with_name('horse_pivot416.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            m.validate(edit)
        elif kind == 'mounted_original_material417':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_material417_validate',Path(__file__).with_name('original_material417.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_manual412_field':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_manual412_validate',Path(__file__).with_name('horse_manual412.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'mounted_forward412_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_forward412_validate',Path(__file__).with_name('horse_forward412.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.validate(edit)
        elif kind == 'bone_pose':
            if set(edit) != {'kind', 'target', 'bone', 'frame', 'quaternion'} or name != 'horse.rig':
                raise ValueError('PATCH_BONE_FIELDS')
            if not isinstance(edit['bone'], str) or not edit['bone'] or len(edit['bone']) > 128:
                raise ValueError('PATCH_BONE')
            q = edit['quaternion']
            if (type(edit['frame']) is not int or not 252 <= edit['frame'] <= 441 or
                not vector(q, 4, 1) or abs(sum(x*x for x in q) - 1) > 1e-5):
                raise ValueError('PATCH_POSE_BOUND')
        elif kind == 'mesh':
            if set(edit) != {'kind', 'target', 'vertices', 'faces', 'color', 'roughness'} or not name.startswith('MF Nihang '):
                raise ValueError('PATCH_MESH_FIELDS')
            verts, faces = edit['vertices'], edit['faces']
            if not isinstance(verts, list) or not 3 <= len(verts) <= 10000 or not all(vector(v, 3, 1000) for v in verts):
                raise ValueError('PATCH_VERTICES')
            if not isinstance(faces, list) or not 1 <= len(faces) <= 10000:
                raise ValueError('PATCH_FACES')
            if any(not isinstance(f, list) or not 3 <= len(f) <= 4 or len(set(f)) != len(f) or
                   any(type(i) is not int or not 0 <= i < len(verts) for i in f) for f in faces):
                raise ValueError('PATCH_FACE_INDEX')
            if not vector(edit['color'], 4, 1) or min(edit['color']) < 0:
                raise ValueError('PATCH_COLOR')
            if type(edit['roughness']) not in (int, float) or not 0 <= edit['roughness'] <= 1:
                raise ValueError('PATCH_ROUGHNESS')
        else:
            raise ValueError('PATCH_UNKNOWN_KIND')
    return recipe


def apply(bpy, recipe,diagnostic_dir=None):
    # Preflight the entire patch before mutation. A mesh operation creates a new
    # named derivative; it cannot overwrite an accepted existing object.
    names = set()
    for edit in recipe['edits']:
        if edit['kind'] in {'mounted_connection519','mounted_grip_fk482','mounted_powergrip481','mounted_grip479','mounted_grip475_field','mounted_thumb477','mounted_thumb475','mounted_grip475','mounted_grip474','mounted_spear471','mounted_spear469','mounted_rein466','mounted_arms463','mounted_lift457','mounted_flag457_refresh','mounted_wrist457','mounted_flag455_refresh','mounted_spear455_station','mounted_spear455_inspect','mounted_rein_transition454_repair','mounted_hand454_transition_inspect','mounted_right_support454','mounted_rein441_pose','mounted_grasp440_transfer','mounted_grasp439_pose','mounted_spear436_skinfit','mounted_spear435_fingers','mounted_spear434_alignment','mounted_hand433_control','mounted_leader432_balance','mounted_leader431_plant','mounted_leader429_inspect','mounted_tail426_inspect','mounted_tail426_build','mounted_causal409_export','mounted_forward412_inspect','mounted_manual412_field','mounted_pivot416','mounted_original_material417'}:
            if bpy.data.objects.get('horse') is None or bpy.data.objects.get('horse.rig') is None:raise ValueError('CAUSAL409_OWNERS')
        elif edit['kind'] in {'mounted_anatomy389_contour','mounted_anatomy389_skinning','mounted_anatomy387_owner_target','mounted_anatomy388_corrective_control','mounted_upperarm387_rigid','mounted_anatomy387_static_control','mounted_anatomy387_static_target','mounted_articulation387_calibrated','mounted_articulation387','mounted_anatomy386_export','mounted_anatomy386_target','mounted_anatomy386_reference','mounted_anatomy386_clay','mounted_anatomy386_raw_control','mounted_anatomy386_rest','mounted_anatomy386_form','mounted_anatomy386_pectoral','mounted_anatomy386_connected','mounted_anatomy386_weights','mounted_anatomy386_weights_core','mounted_anatomy386_bind_preserve','mounted_anatomy386_bind_core','mounted_anatomy386_rigid_support','mounted_anatomy386_dominant_support','mounted_anatomy386_muscle_contract','mounted_forequarter381','mounted_forequarter381_donor_inspect','mounted_forequarter381_data','mounted_horse_chest380','mounted_horse_chest380_coat','mounted_horse_chest379','mounted_horseform374_inspect','mounted_horseform374_sculpt','mounted_horseform374_contact','mounted_horse_deform375_inspect','mounted_horse_deform375_weights','mounted_horse_corrective375','mounted_horse_pose376_inspect','mounted_horse_pose376_correct','mounted_horse_multiform376','mounted_horse_cache376'}:
            if bpy.data.objects.get('horse') is None:raise ValueError('FORM374_SOURCE_OWNER')
        elif edit['kind']=='mounted_padcontact369':
            if bpy.data.objects.get('horse') is None or bpy.data.objects.get('fitted saddle blanket292') is None:raise ValueError('PAD369_OWNERS')
        elif edit['kind'] in {'mounted_landing373','mounted_landing373_contact','mounted_crest372','mounted_crest372_contact','mounted_apex371','mounted_prep367','mounted_prepaudit367'}:
            if bpy.data.objects.get('horse.rig') is None or bpy.data.objects.get('MF coherent Nihang rig') is None:raise ValueError('PREP367_OWNERS')
        elif edit['kind'] in {'mounted_flagcontrol363','mounted_flag363','mounted_chest363','mounted_performance363','mounted_thumb363','mounted_fist363','mounted_repair363','mounted_grip363','mounted_hand363','mounted_audit363','mounted_finish362','mounted_layers361','mounted_look361','mounted_rein361','mounted_rein361_audit','mounted_beard361'}:
            if bpy.data.objects.get('MF coherent Nihang rig') is None or bpy.data.objects.get('horse.rig') is None:
                raise ValueError('PATCH_361_OWNERS')
        elif edit['kind'] in {'neutral_garment_proof','neutral_actor_transfer'}:
            if bpy.data.objects.get('mounted leader') is None:raise ValueError('PATCH_NEUTRAL_OWNER')
        elif edit['kind'] in {'supporting_look','supporting_finish','coherent_actor','coherent_refit','mounted_finish345','mounted_cloth345','mounted_whole347','mounted_anatomy351','mounted_arm352','mounted_cloth352','mounted_cloth352_refine','mounted_waist353','mounted_waist353_attach','mounted_tack358','mounted_rein358','mounted_coat357','mounted_fabric357','mounted_trim357','mounted_surface357','mounted_groom357','mounted_beard357','mounted_tack354','mounted_face354','mounted_form354','mounted_finish353','mounted_motion353','mounted_integrate353','mounted_gesture353'}:
            if bpy.data.objects.get('mounted leader') is None or bpy.data.objects.get('fitted saddle blanket292') is None:
                raise ValueError('PATCH_LOOK_OBJECTS')
        elif edit['kind'] in {'repair_bbone_targets','supported_pose','supported_motion'}:
            if bpy.data.objects.get('horse.rig') is None or bpy.data.objects.get('HORSE hind support pivot') is None:
                raise ValueError('PATCH_SUPPORT_OBJECTS')
        elif edit['kind'] == 'bone_pose':
            obj = bpy.data.objects.get(edit['target'])
            if obj is None or not obj.pose or edit['bone'] not in obj.pose.bones:
                raise ValueError('PATCH_BONE_MISSING')
        else:
            if edit['target'] in bpy.data.objects or edit['target'] in names:
                raise ValueError('PATCH_EXISTING_MESH')
            names.add(edit['target'])
    support_evidence=[]
    for edit in recipe['edits']:
        if edit['kind'] == 'mounted_connection519':
            module=__import__('importlib.util',fromlist=['util'])
            spec=module.spec_from_file_location('mf_connection519',Path(__file__).with_name('nihang_connection519.py'));worker=module.module_from_spec(spec);spec.loader.exec_module(worker)
            control_module=__import__('importlib.util',fromlist=['util'])
            spec=control_module.spec_from_file_location('mf_connection519_loader',Path(__file__).with_name('nihang_grip_fk482.py'));helper=control_module.module_from_spec(spec);spec.loader.exec_module(helper)
            support_evidence.append({'connection519':worker.run(bpy,diagnostic_dir,edit,helper.load)});continue
        if edit['kind'] == 'mounted_grip_fk482':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_fk482_run',Path(__file__).with_name('nihang_grip_fk482.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.support_evidence_name='fk482';support_evidence.append({'fk482':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_powergrip481':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_power481_run',Path(__file__).with_name('nihang_powergrip481.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'power481':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_grip479':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grip479_run',Path(__file__).with_name('nihang_grip479.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'grip479':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_grip475_field':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_field475_run',Path(__file__).with_name('nihang_grip475_field.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'field475':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_thumb477':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_thumb477_run',Path(__file__).with_name('nihang_thumb477.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'thumb477':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_thumb475':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_thumb475_run',Path(__file__).with_name('nihang_thumb475.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'thumb475':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_grip475':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grip475_run',Path(__file__).with_name('nihang_grip475.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'grip475':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_grip474':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grip474_run',Path(__file__).with_name('nihang_grip474.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'grip474':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_spear471':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear471_run',Path(__file__).with_name('nihang_spear471.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'spear471':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_spear469':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear469_run',Path(__file__).with_name('nihang_spear469.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'spear469':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_rein466':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_rein466_run',Path(__file__).with_name('nihang_rein466.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'rein466':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] == 'mounted_arms463':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_arms463_run',Path(__file__).with_name('nihang_arms463.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'arms463':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_lift457','mounted_flag457_refresh'}:
            import importlib.util
            file='nihang_lift457.py' if edit['kind']=='mounted_lift457' else 'nihang_flag457.py'
            spec=importlib.util.spec_from_file_location('mf_articulation457_run',Path(__file__).with_name(file));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'articulation457':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_wrist457':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_wrist457_run',Path(__file__).with_name('nihang_wrist457.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'wrist457':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_flag455_refresh':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_flag455_run',Path(__file__).with_name('nihang_flag455.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'flag455':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_spear455_station':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_station455_run',Path(__file__).with_name('nihang_spear455.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'station455':m.station(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_spear455_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear455_run',Path(__file__).with_name('nihang_spear455.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'spear455':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_rein_transition454_repair':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_repair454_run',Path(__file__).with_name('nihang_repair454.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'repair454':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_hand454_transition_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_transition454_run',Path(__file__).with_name('nihang_transition454.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'transition454':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_right_support454':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_support454_run',Path(__file__).with_name('nihang_support454.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'support454':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_rein441_pose':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_rein441_run',Path(__file__).with_name('nihang_rein441.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'rein441':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_grasp440_transfer':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grasp440_run',Path(__file__).with_name('nihang_grasp440.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'grasp440':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_grasp439_pose':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_grasp439_run',Path(__file__).with_name('nihang_grasp439.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'grasp439':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_spear436_skinfit':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear436_run',Path(__file__).with_name('nihang_spear436.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'skin436':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_spear435_fingers':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear435_run',Path(__file__).with_name('nihang_spear435.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'spear435':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_spear434_alignment':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_spear434_run',Path(__file__).with_name('nihang_spear434.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'spear434':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_hand433_control':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_hand433',Path(__file__).with_name('nihang_hand433.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'hand433':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_leader432_balance':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_balance432',Path(__file__).with_name('nihang_balance432.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'balance432':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_leader431_plant':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_plant431',Path(__file__).with_name('nihang_plant431.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'plant431':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_leader429_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_leader429',Path(__file__).with_name('nihang_leader429.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'leader429':m.inspect(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_tail426_inspect','mounted_tail426_build'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_tail426',Path(__file__).with_name('nihang_tail426.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'tail426':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_anatomy389_contour','mounted_anatomy389_skinning','mounted_anatomy387_owner_target','mounted_anatomy388_corrective_control','mounted_upperarm387_rigid','mounted_anatomy387_static_control','mounted_anatomy387_static_target','mounted_articulation387_calibrated','mounted_articulation387','mounted_anatomy386_export','mounted_anatomy386_target','mounted_anatomy386_reference','mounted_anatomy386_clay','mounted_anatomy386_raw_control','mounted_anatomy386_rest','mounted_anatomy386_form','mounted_anatomy386_pectoral','mounted_anatomy386_connected','mounted_anatomy386_weights','mounted_anatomy386_weights_core','mounted_anatomy386_bind_preserve','mounted_anatomy386_bind_core','mounted_anatomy386_rigid_support','mounted_anatomy386_dominant_support','mounted_anatomy386_muscle_contract'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_anatomy386',Path(__file__).with_name('nihang_anatomy386.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'anatomy386':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'warhorse_surface384','warhorse_headblend384','warhorse_headrebuild384','warhorse_headgraft384'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_warhorse384',Path(__file__).with_name('warhorse384.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'warhorse384':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_pivot416':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_pivot416',Path(__file__).with_name('horse_pivot416.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            support_evidence.append({'pivot416':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_original_material417':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_material417',Path(__file__).with_name('original_material417.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'material417':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_manual412_field':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_manual412',Path(__file__).with_name('horse_manual412.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);support_evidence.append({'manual412':m.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_forward412_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_forward412',Path(__file__).with_name('horse_forward412.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            support_evidence.append({'forward412':m.inspect(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_causal409_export':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_causal409',Path(__file__).with_name('horse_causal409.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'causal409':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'abhay_import402','abhay_retarget402','abhay_retarget_aim404'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_horse402',Path(__file__).with_name('horse402.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'horse402':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'warhorse_import383','warhorse_retarget383','warhorse_ground383'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_warhorse383',Path(__file__).with_name('warhorse383.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'warhorse383':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_forequarter381','mounted_forequarter381_donor_inspect','mounted_forequarter381_data'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_forequarter381',Path(__file__).with_name('nihang_forequarter381.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'forequarter381':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_horse_chest380','mounted_horse_chest380_coat'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_chest380',Path(__file__).with_name('nihang_chest380.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'chest380':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_horse_chest379':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_chest379',Path(__file__).with_name('nihang_chest379.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'chest379':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_horse_cache376':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_cache376',Path(__file__).with_name('nihang_cache376.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'cache376':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_horse_multiform376':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_multiform376',Path(__file__).with_name('nihang_multiform376.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'multiform376':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_horse_pose376_inspect','mounted_horse_pose376_correct'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_pose376',Path(__file__).with_name('nihang_pose376.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'pose376':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_horse_corrective375':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_corrective375',Path(__file__).with_name('nihang_corrective375.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'corrective375':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_horse_deform375_weights':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_weight375',Path(__file__).with_name('nihang_weights375.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'weights375':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_horse_deform375_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_deform375',Path(__file__).with_name('nihang_deform375.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'deform375':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_horseform374_sculpt','mounted_horseform374_contact'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_sculpt374',Path(__file__).with_name('nihang_sculpt374.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'sculpt374':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_horseform374_inspect':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_form374',Path(__file__).with_name('nihang_form374.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'form374':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_padcontact369':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_pad369',Path(__file__).with_name('nihang_padcontact369.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'padcontact369':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_crest372','mounted_crest372_contact'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_crest372',Path(__file__).with_name('nihang_crest372.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'crest372':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_landing373','mounted_landing373_contact'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_landing373',Path(__file__).with_name('nihang_landing373.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'landing373':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind']=='mounted_apex371':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_apex371',Path(__file__).with_name('nihang_apex371.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'apex371':module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_prep367','mounted_prepaudit367'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_prep367',Path(__file__).with_name('nihang_prep367.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({'prep367':module.audit(bpy,diagnostic_dir) if edit['kind']=='mounted_prepaudit367' else module.run(bpy,diagnostic_dir,edit)})
        elif edit['kind'] in {'mounted_flagcontrol363','mounted_flag363','mounted_chest363','mounted_performance363','mounted_thumb363','mounted_fist363','mounted_repair363','mounted_grip363','mounted_hand363','mounted_audit363','mounted_finish362','mounted_layers361','mounted_look361','mounted_rein361','mounted_rein361_audit','mounted_beard361'}:
            import importlib.util
            name='flag363' if edit['kind'] in {'mounted_flag363','mounted_flagcontrol363'} else 'chest363' if edit['kind']=='mounted_chest363' else 'performance363' if edit['kind']=='mounted_performance363' else 'thumb363' if edit['kind']=='mounted_thumb363' else 'fist363' if edit['kind']=='mounted_fist363' else 'repair363' if edit['kind']=='mounted_repair363' else 'grip363' if edit['kind']=='mounted_grip363' else 'hand363' if edit['kind']=='mounted_hand363' else 'audit363' if edit['kind']=='mounted_audit363' else 'finish362' if edit['kind']=='mounted_finish362' else 'look361' if edit['kind'] in {'mounted_look361','mounted_layers361'} else 'beard361' if edit['kind']=='mounted_beard361' else 'rein361'
            spec=importlib.util.spec_from_file_location('mf_nihang_'+name,Path(__file__).with_name('nihang_'+name+'.py'))
            module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            method=module.control if edit['kind']=='mounted_flagcontrol363' else module.inspect_layers if edit['kind']=='mounted_layers361' else module.audit if edit['kind']=='mounted_rein361_audit' else module.run
            support_evidence.append({name:method(bpy,diagnostic_dir)})
        elif edit['kind'] in {'mounted_tack358','mounted_rein358','mounted_coat357','mounted_fabric357','mounted_trim357','mounted_surface357','mounted_groom357','mounted_beard357','mounted_tack354','mounted_face354','mounted_form354','mounted_finish353','mounted_motion353','mounted_integrate353','mounted_gesture353'}:
            import importlib.util
            name=edit['kind'].removeprefix('mounted_')
            spec=importlib.util.spec_from_file_location('mf_nihang_'+name,Path(__file__).with_name('nihang_'+name+'.py'))
            module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            support_evidence.append({name:module.run(bpy,diagnostic_dir)})
        elif edit['kind'] in {'mounted_waist353','mounted_waist353_attach'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_waist353',Path(__file__).with_name('nihang_waist353.py'))
            waist=importlib.util.module_from_spec(spec);spec.loader.exec_module(waist)
            support_evidence.append({'waist353':(waist.attach if edit['kind']=='mounted_waist353_attach' else waist.run)(bpy,diagnostic_dir)})
        elif edit['kind'] in {'mounted_cloth352','mounted_cloth352_refine'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_cloth352',Path(__file__).with_name('nihang_cloth352.py'))
            cloth=importlib.util.module_from_spec(spec);spec.loader.exec_module(cloth)
            support_evidence.append({'cloth352':(cloth.refine if edit['kind']=='mounted_cloth352_refine' else cloth.run)(bpy,diagnostic_dir)})
        elif edit['kind']=='mounted_arm352':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_arm352',Path(__file__).with_name('nihang_arm352.py'))
            arm=importlib.util.module_from_spec(spec);spec.loader.exec_module(arm)
            support_evidence.append({'arm352':arm.run(bpy,diagnostic_dir)})
        elif edit['kind']=='mounted_anatomy351':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_anatomy351',Path(__file__).with_name('nihang_anatomy351.py'))
            anatomy=importlib.util.module_from_spec(spec);spec.loader.exec_module(anatomy)
            support_evidence.append({'anatomy351':anatomy.run(bpy,diagnostic_dir)})
        elif edit['kind']=='mounted_whole347':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_whole347',Path(__file__).with_name('nihang_whole347.py'))
            whole=importlib.util.module_from_spec(spec);spec.loader.exec_module(whole)
            support_evidence.append({'whole347':whole.run(bpy,diagnostic_dir)})
        elif edit['kind'] in {'mounted_finish345','mounted_cloth345'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_finish345',Path(__file__).with_name('nihang_finish345.py'))
            finish=importlib.util.module_from_spec(spec);spec.loader.exec_module(finish)
            support_evidence.append({'finish345':(finish.cloth if edit['kind']=='mounted_cloth345' else finish.run)(bpy,diagnostic_dir)})
        elif edit['kind']=='coherent_refit':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_refit',Path(__file__).with_name('nihang_refit.py'))
            refit=importlib.util.module_from_spec(spec);spec.loader.exec_module(refit)
            support_evidence.append({'refit':refit.run(bpy,diagnostic_dir)})
        elif edit['kind']=='coherent_actor':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_actor',Path(__file__).with_name('nihang_actor.py'))
            actor=importlib.util.module_from_spec(spec);spec.loader.exec_module(actor)
            support_evidence.append({'actor':actor.run(bpy,diagnostic_dir)})
        elif edit['kind']=='neutral_garment_proof':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_neutral',Path(__file__).with_name('nihang_neutral.py'))
            neutral=importlib.util.module_from_spec(spec);spec.loader.exec_module(neutral)
            support_evidence.append({'neutral':neutral.run(bpy,edit['phase'],diagnostic_dir)})
        elif edit['kind']=='neutral_actor_transfer':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_transfer',Path(__file__).with_name('nihang_transfer.py'))
            transfer=importlib.util.module_from_spec(spec);spec.loader.exec_module(transfer)
            support_evidence.append({'transfer':transfer.run(bpy,edit['phase'],diagnostic_dir)})
        elif edit['kind']=='supporting_look':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_look',Path(__file__).with_name('nihang_look.py'))
            look=importlib.util.module_from_spec(spec);spec.loader.exec_module(look)
            support_evidence.append({'look':look.run(bpy,diagnostic_dir)})
        elif edit['kind']=='supporting_finish':
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_finish',Path(__file__).with_name('nihang_finish.py'))
            finish=importlib.util.module_from_spec(spec);spec.loader.exec_module(finish)
            support_evidence.append({'finish':finish.run(bpy,diagnostic_dir)})
        elif edit['kind'] in {'repair_bbone_targets','supported_pose','supported_motion'}:
            import importlib.util
            spec=importlib.util.spec_from_file_location('mf_nihang_support',Path(__file__).with_name('nihang_support.py'))
            support=importlib.util.module_from_spec(spec);spec.loader.exec_module(support)
            if edit['kind']=='repair_bbone_targets':
                support_evidence.append({'repaired_targets':support.repair_bbone_targets(bpy)})
            elif edit['kind']=='supported_motion':
                spec=importlib.util.spec_from_file_location('mf_nihang_motion',Path(__file__).with_name('nihang_motion.py'))
                motion=importlib.util.module_from_spec(spec);spec.loader.exec_module(motion)
                support_evidence.append({'motion':motion.run(bpy,edit,support)})
            else:
                support_evidence.append({'frame':edit['frame'],'support':support.apply_pose(bpy,edit)})
        elif edit['kind'] == 'bone_pose':
            bpy.context.scene.frame_set(edit['frame'])
            pb = bpy.data.objects[edit['target']].pose.bones[edit['bone']]
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = edit['quaternion']
            pb.keyframe_insert(data_path='rotation_quaternion', frame=edit['frame'])
        else:
            mesh = bpy.data.meshes.new(edit['target'])
            mesh.from_pydata(edit['vertices'], [], edit['faces']); mesh.update()
            obj = bpy.data.objects.new(edit['target'], mesh)
            bpy.context.scene.collection.objects.link(obj)
            mat = bpy.data.materials.new(edit['target'] + ' material'); mat.use_nodes = True
            node = mat.node_tree.nodes.get('Principled BSDF')
            node.inputs['Base Color'].default_value = edit['color']
            node.inputs['Roughness'].default_value = edit['roughness']
            mesh.materials.append(mat)
    bpy.context.scene.frame_set(recipe['frame']); bpy.context.view_layer.update()
    return support_evidence


def run(out, job, control):
    import bpy
    recipe = validate(job['recipe'])
    if recipe['edits'][0]['kind'] == 'sikh_rider_surface_loft':
        return rider_module(loft=True).build(out,job,control,rider_module())
    if recipe['edits'][0]['kind'] == 'sikh_rider_dressed_head':
        return rider_module(dressed=True).build(out,job,control,rider_module())
    if recipe['edits'][0]['kind'] == 'sikh_rider_facebuilder_fit':
        return rider_module().fit(out, job, control)
    parent = Path(job['parent_native']).resolve(strict=True)
    root = Path(job['repository_root']).resolve(strict=True)
    if not parent.is_relative_to(root) or parent == (out / 'scene.blend').resolve():
        raise ValueError('PATCH_PARENT_BOUNDARY')
    bpy.ops.wm.open_mainfile(filepath=str(parent), load_ui=False, use_scripts=False)
    bpy.context.scene.frame_set(recipe['frame']); bpy.context.view_layer.update()
    diagnostics = control.script_diagnostics(bpy)
    if diagnostics['blocked_drivers']: raise ValueError('PATCH_UNSAFE_DRIVER')
    before = control.selected_state(bpy, recipe['frame'])
    support = apply(bpy, recipe,out)
    after = control.selected_state(bpy, recipe['frame'])
    diagnostics = control.script_diagnostics(bpy)
    if diagnostics['blocked_drivers']: raise ValueError('PATCH_INVALID_AFTER_REPAIR')
    for name, data in [('snapshot.json', after), ('script-diagnostics.json', diagnostics),
                       ('dependencies.json', control.dependencies(bpy, root)),
                       ('patch-evidence.json', {'before': before, 'after': after, 'recipe': recipe, 'support':support})]:
        (out / name).write_text(json.dumps(data, sort_keys=True, indent=2) + '\n')
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(out / 'scene.blend'), check_existing=False,
                              compress=True, relative_remap=True)
    return ['snapshot.json', 'script-diagnostics.json', 'dependencies.json', 'patch-evidence.json', 'scene.blend']
