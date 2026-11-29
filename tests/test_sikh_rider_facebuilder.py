from copy import deepcopy
import pytest

from movie_factory.adapters.blender import nihang_patch, nihang_control, sikh_rider_head as head

def test_only_the_two_fixed_sources_can_enter_facebuilder():
    recipe = dict(operation="nihang_patch", frame=310, edits=[head.EDIT], **head.PROFILE)
    assert nihang_patch.validate(recipe) == recipe
    for field, value in (("target","Some other mesh"),("path","/tmp/alternate"),("phase","unreviewed")):
        invalid=deepcopy(recipe)
        invalid["edits"][0][field]=value
        with pytest.raises(ValueError):
            nihang_patch.validate(invalid)
    invalid=deepcopy(recipe)
    invalid["edits"]*=2
    with pytest.raises(ValueError):
        nihang_patch.validate(invalid)

def test_only_registered_portrait_angles_are_renderable():
    recipe=dict(operation="nihang_render", frame=313, view=head.VIEW, **head.PROFILE)
    assert nihang_control.validate(recipe)==recipe
    for frame in (376,379,*head.NASAL_TARGETS):
        registered=dict(recipe,frame=frame)
        assert nihang_control.validate(registered)==registered
    for changes in ({"frame":368},{"frame":max(head.CHECK_VIEWS)+1},{"width":1},{"execute":"arbitrary"},{"operation":"nihang_frames"}):
        with pytest.raises(ValueError):
            nihang_control.validate(dict(recipe,**changes))

def test_fit_source_hashes_are_pinned(tmp_path):
    path=tmp_path/"fit.png"
    path.write_bytes(b"unreviewed")
    with pytest.raises(ValueError,match="SOURCE_CHANGED"):
        head.checked(path,head.GUIDES["fit-front.png"])

def test_dress_cannot_accept_an_external_donor_or_arbitrary_phase():
    from movie_factory.adapters.blender import sikh_rider_dress as dress
    recipe = dict(operation="nihang_patch", frame=310, edits=[dress.EDIT], **head.PROFILE)
    assert nihang_patch.validate(recipe)==recipe
    for field in ("path","source","phase"):
        r=deepcopy(recipe)
        r["edits"][0][field]="unregistered"
        with pytest.raises(ValueError):nihang_patch.validate(r)


def test_bound_rider_surface_phases_accept_no_paths_or_unplanned_views():
    from movie_factory.adapters.blender import sikh_rider_loft as loft
    for edit in (loft.EDIT,loft.FIT_EDIT,loft.SMOOTH_EDIT,loft.PORTRAIT_EDIT,loft.REVEAL_EDIT,loft.TUCK_EDIT,loft.CLEAR_EDIT,loft.LID_EDIT,loft.SKIN_EDIT,loft.BEARD_EDIT,loft.JAW_EDIT,loft.LOCKS_EDIT,*loft.GROOM_EDITS):
        recipe=dict(operation="nihang_patch",frame=310,edits=[edit],**head.PROFILE)
        assert nihang_patch.validate(recipe)==recipe
        for changes in (dict(phase="arbitrary"),dict(source="/tmp/other.blend")):
            with pytest.raises(ValueError):
                nihang_patch.validate(dict(recipe,edits=[dict(edit,**changes)]))
    for frame in head.CHECK_VIEWS:
        recipe=dict(operation="nihang_render",frame=frame,view=head.VIEW,**head.PROFILE)
        assert nihang_control.validate(recipe)==recipe
