import numpy as np
import pytest

from movie_factory.adapters.blender import rider_pattern577 as coat


def test_armhole_has_a_single_unbroken_perimeter_for_the_sleeve():
    for _, center in coat.ARMS:
        ring = coat.rim(center)
        assert len(ring) == len(set(ring))
        assert all(
            abs(i - ii) + abs(j - jj) == 1
            for (i, j), (ii, jj) in zip(ring, ring[1:] + ring[:1])
        )


def test_smooth_shoulder_passes_through_measured_sections_without_a_bulge():
    rows = [0, .4, .63, .83, 1]
    widths = [.192, .18, .211, .223, .064]
    for row, width in zip(rows, widths):
        assert coat.profile(row, rows, widths) == pytest.approx(width)
    for a, b, wa, wb in zip(rows, rows[1:], widths, widths[1:]):
        result = [coat.profile(u, rows, widths) for u in np.linspace(a, b, 80)]
        assert min(result) >= min(wa, wb) - 1e-8
        assert max(result) <= max(wa, wb) + 1e-8
        assert np.all(np.diff(result) * np.sign(wb - wa) >= -1e-8)


def test_outer_wrap_exposes_the_entire_sleeve_root_but_has_closed_shoulders():
    from movie_factory.adapters.blender.rider_outer578 import side_opening
    for row in range(coat.LO, coat.HI+1):
        assert side_opening(row/coat.H) > coat.HALF/coat.N
    assert side_opening(.42) == side_opening(.95) == 0
