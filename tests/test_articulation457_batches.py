import importlib.util
from pathlib import Path
import pytest
from movie_factory.adapters.blender.nihang_control import validate

spec=importlib.util.spec_from_file_location('batches457',Path(__file__).parents[1]/'scripts/articulation457_batches.py')
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)

def recipe(frames):
    return dict(operation='nihang_frames',frame=333,width=432,height=768,samples=4,view='leader_fullrear455',frames=frames)

def test_actual393_seventeen_frame_negative_control():
    with pytest.raises(ValueError,match='FRAME_SET'):validate(recipe([333,*range(276,292)]))

def test_full_range_with_control_fits_actual_native_contract():
    groups=h.batches()
    assert len(groups)==7
    assert sorted(set().union(*map(set,groups)))==list(range(276,368))
    noncontrols=[]
    for group in groups:
        validate(recipe(group))
        assert group[0]==333 and len(group)==len(set(group))<=16
        noncontrols.extend(f for f in group if f!=333)
    assert sorted(noncontrols)==[f for f in range(276,368) if f!=333]
