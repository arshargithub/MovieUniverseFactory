import runpy
from pathlib import Path
import pytest
attach=runpy.run_path(str(Path(__file__).resolve().parents[1]/'scripts/arms463_evidence.py'))['attach_cell']

def test_later_native_dependency_image_resolves_without_mutating_search_target():
    e={'first':{'binding':{'path':'other.png','sha256':'b'}},'declared':{'binding':{'path':'actual.png','sha256':'a'}}};c={'status':'FAIL','comparison463':{'candidate_binding':e['declared']['binding'],'observed':'Still wrong'}}
    attach(e,c);assert c['comparison463']['candidate_image']=='declared'
    assert c['status']=='FAIL' and c['comparison463']['observed']=='Still wrong'
    assert c['evidence']==['declared','native463']


def test_missing_image_is_not_substituted():
    c={'comparison463':{'candidate_binding':{'path':'missing.png','sha256':'x'}}}
    with pytest.raises(ValueError,match='missing'):attach({'other':{'binding':{'path':'other.png','sha256':'y'}}},c)
    assert 'candidate_binding' in c['comparison463']
