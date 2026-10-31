"""Geometry evidence is bounded and ambiguity is not a clearance pass."""
from movie_factory.adapters.blender.nihang_hand433 import parity454


def test_consistent_parity_and_ambiguity():
    assert parity454([0,2,4]) is False
    assert parity454([1,3,5]) is True
    for counts in ([0,1,0],[-1,1,1],[1,1],[True,1,1]):
        assert parity454(counts) is None
