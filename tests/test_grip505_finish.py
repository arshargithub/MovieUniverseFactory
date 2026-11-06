import numpy as np
from movie_factory.adapters.blender.nihang_grip_finish505 import weights
from movie_factory.adapters.blender import nihang_grip_fk482 as h

def test_wrist_weight_excludes_palm_and_meets_native_rim_without_step():
 assert np.array_equal(weights([-.05,-.026,-.025]),[0,0,0])
 assert np.array_equal(weights([0,.01]),[1,1])
 assert np.all(np.diff(weights(np.linspace(-.03,.01,101)))>=0)
 assert weights([-.025+1e-6])[0]<1e-7 and 1-weights([-1e-6])[0]<1e-7

def test_finish_is_closed_static_phase():
 assert h.validate(dict(kind=h.KIND,target='mounted leader',phase='surface_finish505'))
