import numpy as np
from movie_factory.adapters.blender.sikh_crowd_reveal_groom import stroke

def test_supported_wing_sweeps_around_open_lip():
    for t in (.1,.5,.95):
        roots=[stroke(sign,t,0,0) for sign in [-1,1]]
        tips=[stroke(sign,t,1,0) for sign in [-1,1]]
        assert roots[0][0]<447.5<roots[1][0]
        assert tips[0][0]<roots[0][0]<roots[1][0]<tips[1][0]
        assert 712<roots[0][1]<714 and 717<tips[0][1]<723
        for sign in (-1,1):
            points=np.array([stroke(sign,t,v,0) for v in np.linspace(0,1,20)])
            assert np.all(np.diff(points[:,1])>0)
