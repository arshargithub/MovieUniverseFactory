import numpy as np
import pytest

from movie_factory.adapters.blender.rider_bandolier577 import cut


def test_tensioned_band_keeps_its_cut_width_around_a_convex_shoulder():
    phi, theta = np.meshgrid(np.linspace(0, 2 * np.pi, 200), np.linspace(0, np.pi, 120))
    torso = np.column_stack((.24*(np.sin(theta)*np.cos(phi)).ravel(),
                             .16*(np.sin(theta)*np.sin(phi)).ravel(),
                             1.30+.32*np.cos(theta).ravel()))
    band = cut(torso)
    assert band.shape == (95,5,3)
    assert np.linalg.norm(band[:,-1]-band[:,0],axis=1) == pytest.approx(.062)
    # A strap doubling back across the crest can have perfect cut width.
    assert np.all(np.diff(band[:48,2,2]) > -.001)
    assert np.all(np.diff(band[48:,2,2]) < .001)
    assert band[0,2,1] < 0 < band[-1,2,1]
