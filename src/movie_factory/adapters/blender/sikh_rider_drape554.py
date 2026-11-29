"""Trusted native entry for the joined rider head, facial groom and cotton panel."""
import importlib.util,json
from pathlib import Path
def sibling(name):
    p=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def build(out,root,parent,control,h,phase):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    hair=sibling('sikh_rider_rootgroom')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('RIDER_DRIVER')
    head=bpy.data.objects['Sikh rider head'];beard=bpy.data.objects[hair.BASE];crown=bpy.data.objects[hair.CROWN]
    c27=root/'.runtime/factory-native/sikh552-rider-face-turban-c27-cascade-dress/scene.blend'
    if parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c130-tissue130-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'37a41d914aab6e7bc38fd9ceea71301a0a1d6a379f72644a0349a3b31ef2ef68')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').restore_cavity(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c127-nosesection127-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'0a15d754b4154f7404b590b13ed3e254543213860feb02d746cbeeb1af5c68d3')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').matte_wall(bpy,head,root,h,tissue_mask=True)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c126-alarwall126-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'bf7aebcb51a53b8e5d2dcd0c5798439794672b6caf6a55257ef30b27baef825d')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').contour_wall(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c126-alarwall126-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'bf7aebcb51a53b8e5d2dcd0c5798439794672b6caf6a55257ef30b27baef825d')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').matte_wall(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c126-alarwall126-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'bf7aebcb51a53b8e5d2dcd0c5798439794672b6caf6a55257ef30b27baef825d')
        info={'nasal_section':sibling('sikh_rider_nasal_pigment555').sample_wall(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c124-registeredalar124-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'5d858ab614491c18776eed7614d0afa0aec24f7aee3838a1ec6d5e087de98d4d')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').far_alar_wall(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c116-visibleboundary-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'0e01f02a24a1ada3cf7923d50bc517dcca871ee39947fd3514725c9c761f9be4')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').registered_form(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c105-sidewaves-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'611ebf74732c6059426519a800c0f76a2b2de1cd7e8ded475e7a99d18298270e')
        info={'pinna_registration':sibling('sikh_rider_pinna555').register_to_actor(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c103-alarpigment-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'6df90cb48f2d82311c5c0ba06c40df2704764708d88c0a2f35ed34d1369c149e')
        info=sibling('sikh_rider_lateral555').register(bpy,head,root,sibling('sikh_rider_beard555'),h)
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c100-roundedlocks-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'4475ef6d7aa07be70c04da23d8bb154d4184d8ee1a19b99acfd90c9f720849d8')
        info={'exposed_face_pigment':sibling('sikh_rider_nasal_pigment555').correct(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c76-lobuleoutline-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'9d2027ed2a7467bd42ffe571fcacb4a08d78b3d94d7cc01e6096d7f9173260ea')
        info=sibling('sikh_rider_underchin555').broaden(bpy,head,sibling('sikh_rider_beard555'))
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c45-chincoat-dress/scene.blend').resolve() and phase=='continuous_follicles':
        info=sibling('sikh_rider_sideburn555').groom(bpy,head,root,parent,h)
        info['auricle']=sibling('sikh_rider_auricle555').graft(bpy,head,root,h)
    elif parent==c27.resolve() and phase in ('groom_surface_flow','tapered_wave_groups','continuous_follicles'):
        h.checked(parent,'10a03b1f209feb59d493e5e956fbb916bf0ce21e9c0429d8b18d18c463830d50')
        beard_unit=sibling('sikh_rider_beard555')
        info=beard_unit.registered(bpy,head,root,h) if phase=='tapered_wave_groups' else beard_unit.transform(bpy,head,phase)
    elif phase in ('continuous_follicles','tapered_wave_groups','groom_surface_flow'):
        if parent!=(root/'.runtime/factory-native/sikh552-rider-face-turban-c21-cheek-dress/scene.blend').resolve():raise ValueError('SOURCE_IS_NOT_RETAINED_C21')
        h.checked(parent,'447a5175f08148379295378e8f2d23dfca4cd41746884a123954493aaa1c15eb')
        info=sibling('sikh_rider_fibre554').grow(bpy,head,beard,variant=('continuous_follicles','tapered_wave_groups','groom_surface_flow').index(phase))
    elif parent!=c27.resolve() and phase in ('cotton_material_path','garment_drape_finish','dressed_endpoint_review'):
        info=sibling('sikh_rider_tail555').fit(bpy,head,crown,root,parent,h,phase,sibling)
    else:
        info=sibling('sikh_rider_cotton554').apply(bpy,head,crown,root,parent,h,phase)
    bpy.context.view_layer.update()
    objects=[o for o in bpy.context.scene.objects if (o==head or o.name.startswith(('Beard |','Moustache |'))) and not o.hide_render]
    # An unqualified covered pose must not dictate the exposed actor's anatomy.
    # Keep its signed clearance for diagnosis. Enforce it on the actual cover.
    safe=hair.clearance(bpy,crown,objects,Vector,BVHTree,np,require_clear=phase=='garment_drape_finish')
    old=json.loads((parent.parent/'patch-evidence.json').read_text())
    for k in ('terminal','section','probe','plane_y'):
        info.setdefault(k,old[k])
    slices={}
    for key in crown.data.shape_keys.key_blocks:
        if key.name in ('Uncovered','Cover tucked above left ear'):
            port=int(crown.get('seam_start555',82));anchor=[key.data[port+j].co[:] for j in range(11)]
            slices[key.name]=anchor+[p.co[:] for p in list(key.data)[56175:]]
    info.update(phase=phase,cloth_controls=slices,central_hair_clearance=safe,registered_samples=2650)
    h.report(out,'patch-evidence.json',info);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),check_existing=False,compress=True)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
