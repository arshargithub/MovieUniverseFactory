"""The actual worker protocol, not a hand-authored compatible receipt."""
import json
from pathlib import Path
import pytest
from movie_factory.native_admission import evidence517_outputs
from movie_factory.adapters.blender.nihang_control import validate

ROOT=Path(__file__).resolve().parents[1]

def test_closed_handler_outputs_match_actual_retained_worker_artifacts():
    recipe=validate(dict(operation='nihang_evidence517',frame=276,frames=[276],view='grip508_palmar',width=512,height=512,samples=4))
    names=evidence517_outputs(recipe)
    assert names==dict(frames='frames.json',ownership517='evidence517.json',dense517='readback517.npz')
    # The first actual successful worker exposed missing controller registration.
    # It is retained as a regression; not a fabricated native run.
    output=ROOT/'.runtime/factory-native/workflow517-c3-probe'
    if output.exists():
        actual=json.loads((output/'worker-status.json').read_text())
        assert actual['ok'] and set(names.values())<=set(actual['artifacts'])
        assert all((output/name).is_file() for name in names.values())

def test_other_operations_do_not_gain_supplemental_or_arbitrary_outputs():
    assert evidence517_outputs({'operation':'nihang_save'})=={}
    assert evidence517_outputs({'operation':'nihang_evidence517','output':'/unrelated/secret'})==dict(
        frames='frames.json',ownership517='evidence517.json',dense517='readback517.npz')

@pytest.mark.skipif(not (ROOT/'results/workflow517/native/c4/probe-run.json').exists(),reason='Actual local native proof not bundled in unit-only checkout')
def test_real_registered_producer_cannot_survive_writer_drift(monkeypatch):
    from movie_factory import production_knowledge as p,native_admission as native
    from movie_factory.qualification_support517 import verify_native
    path='results/workflow517/native/c4/probe-run.json';binding=dict(path=path,sha256=p.file_hash(ROOT/path))
    assert verify_native(ROOT,binding)['status']=='PASS'
    monkeypatch.setattr(native,'engine_digest',lambda:'changed-writer')
    with pytest.raises(ValueError,match='PRODUCER_CODE_CHANGED'):verify_native(ROOT,binding)
