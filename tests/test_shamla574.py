"""Protect the material connection that was lost between the old wearing states."""
from pathlib import Path
import json

import numpy as np
import pytest
from movie_factory.adapters.blender import sikh_rider_loft as loft
from movie_factory.adapters.blender.sikh_rider_shamla574 import validated_panel


def test_fitting_pattern_has_one_attachment_and_a_full_width_free_edge():
    source = Path('results/sikh574-cloth/tucked-panel.json')
    data = json.loads(source.read_text())
    released, covered = validated_panel(data)
    np.testing.assert_array_equal(released[0], covered[0])
    for endpoint in (released, covered):
        breadth = np.linalg.norm(np.diff(endpoint[-1], axis=0), axis=1).sum()
        assert breadth == pytest.approx(2.05, abs=.015)
    data['covered'][0][4][1] += .05
    with pytest.raises(ValueError, match='ATTACHMENT'):
        validated_panel(data)


def test_fixed_panel_cannot_silently_shrink_at_the_tuck():
    data = json.loads(Path('results/sikh574-cloth/tucked-panel.json').read_text())
    row = np.asarray(data['covered'][-1])
    data['covered'][-1] = (row.mean(axis=0) + .08*(row-row.mean(axis=0))).tolist()
    with pytest.raises(ValueError, match='BREADTH'):
        validated_panel(data)
    loft.validate(dict(operation='nihang_patch', edits=[loft.PATTERN_EDIT], frame=310, width=768, height=768, samples=16))


def test_seated_fitting_uses_verified_pattern_and_body_faces():
    import hashlib
    from movie_factory.adapters.blender import sikh_rider_donor575 as donor
    from movie_factory.adapters.blender import sikh_rider_shamla574 as cloth

    panel = Path("results/sikh575-body/shoulder-pattern.json").read_bytes()
    topology = Path("results/sikh575-body/body-faces.json").read_bytes()
    assert hashlib.sha256(panel).hexdigest() == cloth.PANEL
    assert hashlib.sha256(topology).hexdigest() == donor.TOPOLOGY
    released, covered = validated_panel(json.loads(panel))
    np.testing.assert_array_equal(released[0], covered[0])
    assert len(json.loads(topology)) == 13378
