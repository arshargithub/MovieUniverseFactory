from copy import deepcopy

import pytest

from movie_factory.adapters.blender import nihang_patch, sikh_rider_head, sikh_rider_loft
from movie_factory.adapters.blender.sikh_rider_jacket576 import VIEWS


def test_seated_garment_requires_the_registered_recipe():
    request = dict(operation="nihang_patch", frame=310, edits=[sikh_rider_loft.JACKET_EDIT], **sikh_rider_head.PROFILE)
    assert nihang_patch.validate(request) == request
    substituted = deepcopy(request)
    substituted["edits"][0]["source"] = "another-garment.blend"
    with pytest.raises(ValueError):
        nihang_patch.validate(substituted)


def test_two_pose_studies_preserve_both_source_camera_frames():
    assert VIEWS[310][0] == 13
    assert VIEWS[311][0] == 208
    assert {VIEWS[312][0], VIEWS[315][0]} == {208}
