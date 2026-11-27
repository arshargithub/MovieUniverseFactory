import numpy as np
import pytest
from movie_factory.adapters.blender.sikh_crowd_reveal_face import lower_edge, OUTLINE, smooth
from movie_factory.adapters.blender import sikh_crowd
import json
from pathlib import Path

def test_contour_extends_underjaw_and_pins_cheek():
    x = np.repeat(np.linspace(429,466,180),20)
    target = np.interp(x,OUTLINE[:,0],OUTLINE[:,1])
    y = target-3-np.tile(np.linspace(0,12,20),180)
    cols,delta = lower_edge(x,y)
    assert np.all((delta[(cols>437)&(cols<458)]>2)&(delta[(cols>437)&(cols<458)]<5))
    assert smooth(-1)==0 and smooth(1.2)==1
    with pytest.raises(ValueError):
        lower_edge(x*.3,y)

def test_actor_scope():
    r=json.loads(Path('results/sikh-crowd-finish-ab-20261125/quiet-edge/step-recipe.json').read_text())
    r['edits'][0].update(target='FOOT WARRIOR 8',phase='fit_far_left_reveal_face')
    sikh_crowd.validate_edit(r)
    r['edits'][0]['target']='FOOT WARRIOR 0'
    with pytest.raises(ValueError):
        sikh_crowd.validate_edit(r)
