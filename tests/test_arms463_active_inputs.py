import runpy
from pathlib import Path
select=runpy.run_path(str(Path(__file__).resolve().parents[1]/'scripts/arms463_active_inputs.py'))['selection']

def test_only_unreferenced_native_blobs_leave_active_packet():
    b={'source_bindings':{'old':{'path':'old.blend','sha256':'o'},'parent':{'path':'parent.blend','sha256':'p'},'rule':{'path':'core.md','sha256':'r'},'control':{'path':'control.blend','sha256':'c'}},'references':[{'binding':{'path':'control.blend','sha256':'c'}}],'operations':[{'native_parent':{'path':'parent.blend','sha256':'p'}}]};inputs={v['path']:v['sha256'] for v in b['source_bindings'].values()};s=select(b,inputs)
    assert set(s['source_bindings'])=={'old'} and set(s['knowledge_inputs'])=={'old.blend'}
    assert set(b['source_bindings'])=={'old','parent','rule','control'}  # No mutation/deletion.


def test_frozen_domain_strings_and_original_lineage_remain_active():
    baseline='.runtime/factory-native/leader457-c392-source457/scene.blend';b={'source_bindings':{'a':{'path':baseline,'sha256':'s'},'b':{'path':'protected.blend','sha256':'p'}},'frozen':['protected.blend']};s=select(b,{baseline:'s','protected.blend':'p'});assert not s['source_bindings'] and not s['knowledge_inputs']


def test_nested_binding_groups_are_not_mistaken_for_root_archive():
    b={'source_bindings':{'a':{'path':'nested.blend','sha256':'n'}},'required':{'source_bindings':{'actual':{'path':'nested.blend','sha256':'n'}}}};assert not select(b,{'nested.blend':'n'})['knowledge_inputs']


def test_new_actual_parent_is_kept_before_operations_are_rebuilt():
    b={'source_bindings':{'new':{'path':'new-parent.blend','sha256':'n'}}};assert not select(b,{'new-parent.blend':'n'},['new-parent.blend'])['knowledge_inputs']
