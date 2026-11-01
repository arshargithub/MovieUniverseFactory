import hashlib
import importlib.util
from pathlib import Path
import pytest

spec=importlib.util.spec_from_file_location('flag_coverage457',Path(__file__).parents[1]/'scripts/articulation457_coverage.py')
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)

def views(*names):
    return [dict(operation='nihang_frames',view=v,frames=[333] if i==0 else [303,314,333,343,367]) for i,v in enumerate(names)]

def test_actual391_wrong_method_is_rejected():
    with pytest.raises(ValueError,match='WHOLE_PENNANT'):
        h.require_flag_views(views('leader_left_chain434','leader_left_chain434_reverse','leader_fullrear455'))

def test_actual392_view_pattern_has_coverage_and_probe():
    h.require_flag_views(views('flag363','flag363','flag363_reverse','leader_fullrear455'))

@pytest.mark.parametrize('missing',['flag363_reverse','leader_fullrear455'])
def test_missing_revealing_context_is_rejected(missing):
    with pytest.raises(ValueError):h.require_flag_views(views(*[v for v in ['flag363','flag363_reverse','leader_fullrear455'] if v!=missing]))

def test_phase_batch_cannot_substitute_for_probe():
    r=views('flag363','flag363_reverse','leader_fullrear455');r[0]['frames']=[303,333]
    with pytest.raises(ValueError,match='PROBE_REQUIRED'):h.require_flag_views(r)

def test_probe_requires_bound_actual_inspection_receipt(tmp_path):
    p=tmp_path/'probe.png';p.write_bytes(b'local test binding, not visual evidence');b=dict(path='probe.png',sha256=hashlib.sha256(p.read_bytes()).hexdigest());r=dict(status='PASS_SCOPED_VIEW_COVERAGE',frame=333,image=b)
    h.require_probe(tmp_path,r,b)
    with pytest.raises(ValueError,match='INSPECTION'):h.require_probe(tmp_path,dict(r,status='PENDING'),b)
    p.write_bytes(b'changed')
    with pytest.raises(ValueError,match='STALE'):h.require_probe(tmp_path,r,b)
