"""Keep source preservation and rendered picture clocks distinct."""
import pytest
from movie_factory.adapters.blender.nihang_control import snapshot_frame463


def test_readonly_probe_preserves_loaded_source_frame_without_changing_picture():
    r=dict(operation='nihang_frames',frame=333,frames=[333])
    assert snapshot_frame463(r,303,391)==303
    assert r==dict(operation='nihang_frames',frame=333,frames=[333])


def test_legacy_and_save_behavior_stays_unchanged():
    assert snapshot_frame463(dict(operation='nihang_frames',frame=333),303)==333
    assert snapshot_frame463(dict(operation='nihang_save',frame=303),333,391)==303


@pytest.mark.parametrize('frame',[230,392,418])
def test_unqualified_picture_clock_rejected(frame):
    with pytest.raises(ValueError,match='PICTURE_OUTSIDE'):
        snapshot_frame463(dict(operation='nihang_frames',frame=333,frames=[frame]),303,391)


def test_bad_source_clock_is_not_waived():
    with pytest.raises(ValueError,match='SOURCE_CLOCK'):
        snapshot_frame463(dict(operation='nihang_frames',frame=333),418,391)
