"""Geometry evidence is bounded and ambiguity is not a clearance pass."""
from movie_factory.adapters.blender.nihang_hand433 import parity454


def test_consistent_parity_and_ambiguity():
    assert parity454([0,2,4]) is False
    assert parity454([1,3,5]) is True
    for counts in ([0,1,0],[-1,1,1],[1,1],[True,1,1]):
        assert parity454(counts) is None


def test_closed_oriented_winding_discriminates_inside_outside_and_unknown():
    from movie_factory.adapters.blender.nihang_hand433 import winding471
    v=[(-1,-1,-1),(-1,-1,1),(-1,1,-1),(-1,1,1),(1,-1,-1),(1,-1,1),(1,1,-1),(1,1,1)]
    faces=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    ts=[t for a,b,c,d in faces for t in [(a,b,c),(a,c,d)]]
    assert winding471(v,ts,(.13,.17,.19))['inside'] is True
    assert winding471(v,ts,(2,.2,.3))['inside'] is False
    assert winding471(v,[t[::-1] for t in ts],(.13,.17,.19))['inside'] is True
    assert winding471(v,ts,(-1,-1,-1))['inside'] is None
    assert winding471(v,ts[:-1],(.13,.17,.19))['inside'] is None
