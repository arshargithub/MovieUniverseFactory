"""Prepared input clock coverage; physical/visual cloth still needs native proof."""
import pytest
from movie_factory.adapters.blender import nihang_flag363 as solver, nihang_flag457 as refresh


def test_legacy_clock_and_current_prepared_horizon():
    assert solver.clock_frames()==list(range(230,419))
    frames=solver.clock_frames(391)
    assert frames==list(range(230,392))
    assert set(range(252,392))<=set(frames)
    assert 391-367==24  # Original picture out plus one-second post-roll.
    assert not set(range(392,419))&set(frames)


@pytest.mark.parametrize('end',[367,390,392,419,True,391.0])
def test_unknown_or_insufficient_horizons_rejected(end):
    with pytest.raises(ValueError,match='CLOCK_SCOPE'):solver.clock_frames(end)


def test_only_qualified463_source_uses_shorter_horizon():
    assert refresh.solver_end({})==418
    assert refresh.solver_end({'arms463_phase':'hoist','arms463_source':refresh.SOURCE463_SHA})==418
    assert refresh.solver_end({'arms463_phase':'transfer','arms463_source':'wrong'})==418
    assert refresh.solver_end({'arms463_phase':'transfer','arms463_source':refresh.SOURCE463_SHA})==391


def test_clock_choice_does_not_change_physical_settings(monkeypatch):
    calls=[]
    monkeypatch.setattr(solver,'_solve',lambda *a,**kw:calls.append(kw))
    solver.run(None,None)
    solver.run(None,None,final_frame=391)
    old,new=calls
    assert old.pop('final_frame')==418 and new.pop('final_frame')==391
    assert old==new==dict(wind_strength=3.,collisions=True,self_collision=True,
                         reinforced=False,mesh_collider=True)
