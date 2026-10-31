"""Transfer a qualified static439 grasp using one pinned original action.

Consumes the qualified static native file. It restores the original action as
data, verifies that its target reconstructs the actual input hand, then invokes
the existing bounded439 transfer. No embedded text or external code is run.
"""
import hashlib
import importlib.util
from pathlib import Path
_spec=importlib.util.spec_from_file_location('mf_grasp440_base',Path(__file__).with_name('nihang_grasp439.py'))
base=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(base)

KIND='mounted_grasp440_transfer'
SOURCE=dict(path='.runtime/factory-native/leader429-c339-m2_source/scene.blend',sha256='04becba983c57d7a6696970bfbc20e7499b4a7b53420557db9aa3f1b6f54cab2')
GUARD_DEFINITION=dict(form=1e-5)

def validate(e):
    if e.get('kind')!=KIND or e.get('phase')!='transfer' or e.get('source')!=SOURCE:
        raise ValueError('GRASP440_EXACT_SOURCE_AND_TRANSFER')
    inner={k:v for k,v in e.items() if k!='source'};inner['kind']=base.KIND
    base.validate(inner)
    return e

def run(bpy,out,e):
    validate(e)
    scene=base.load('nihang_support').select_production_scene(bpy)
    rig=bpy.data.objects['MF coherent Nihang rig']
    if rig.get('grasp439_phase')!='static':raise ValueError('GRASP440_REQUIRES_STATIC_INPUT')
    failure=base.load('nihang_spear436').failure_tools();ctx=failure.native_context(out,__file__)
    root=Path(__file__).resolve().parents[4];source=root/SOURCE['path']
    if hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE['sha256']:
        raise ValueError('GRASP440_SOURCE_HASH')
    scene.frame_set(333);bpy.context.view_layer.update()
    qualified={p.name:p.matrix.copy() for p in rig.pose.bones}
    original_objects=set(bpy.data.objects)
    with bpy.data.libraries.load(str(source),link=False) as (available,loaded):
        if 'MF coherent Nihang rig' not in available.objects:raise ValueError('GRASP440_DONOR_OWNER')
        loaded.objects=['MF coherent Nihang rig']
    donor=loaded.objects[0]
    if not donor.animation_data or not donor.animation_data.action:raise ValueError('GRASP440_DONOR_ACTION')
    rig.animation_data_create();rig.animation_data.action=donor.animation_data.action
    if hasattr(donor.animation_data,'action_slot') and donor.animation_data.action_slot:
        rig.animation_data.action_slot=donor.animation_data.action_slot
    for p in rig.pose.bones:p.rotation_mode=donor.pose.bones[p.name].rotation_mode
    # Loaded objects are unlinked data dependencies, never scene actors. Retain
    # the referenced action but remove every newly imported object explicitly.
    for obj in set(bpy.data.objects)-original_objects:bpy.data.objects.remove(obj,do_unlink=True)
    scene.frame_set(332);scene.frame_set(333);bpy.context.view_layer.update()
    old={p.name:p.matrix.copy() for p in rig.pose.bones}
    inner={k:v for k,v in e.items() if k!='source'};inner['kind']=base.KIND
    desired,changed=base.pose(old,rig.data.bones,inner)
    worst=None
    for n in changed:worst=failure.maximum(worst,failure.matrix_error(desired[n],qualified[n],333,n))
    receipt=failure.write_guard(out,ctx,'GRASP440_SOURCE_FORM','source_action_restored',dict(form=dict(worst,threshold=1e-5,space='native matrix entries; qualified input versus original-action target')))
    failure.atomic_json(out/'grasp440-form-guard.json',receipt)
    if worst['value']>1e-5:raise ValueError('GRASP440_INPUT_FORM_MISMATCH')
    del rig['grasp439_phase']
    result=base.run(bpy,out,inner)
    failure.atomic_json(out/'grasp440.json',dict(source=SOURCE,input_form_guard=receipt,transfer=result,scope='Exact input static target checked before original-action temporal bake; actual phase anatomy/contact still require independent review.'))
    return dict(result,report='grasp440.json')
