"""Exercise the true follicle path math on stored skin without running Blender or creating an asset."""
from pathlib import Path
from unittest.mock import MagicMock
import json,sys
import numpy as np
sys.path.insert(0,'src/movie_factory/adapters/blender')
from sikh_rider_twirl567 import smooth_path
from sikh_rider_liprelief567 import fit
p=Path('results/sikh567-wrap-and-twirl')
z=np.load(p/'profile-curl-surface.npz')['depth']
def skin(x,y):
    u=np.clip(x-266,0,z.shape[1]-1.01);v=np.clip(y-396,0,z.shape[0]-1.01)
    a=u.astype(int);b=v.astype(int);fu=u-a;fv=v-b
    return (1-fv)*((1-fu)*z[b,a]+fu*z[b,a+1])+fv*((1-fu)*z[b+1,a]+fu*z[b+1,a+1])
class Splines(list):
    def new(self,kind):
        self.append(kind)
        return cached
cached=MagicMock()
bpy=MagicMock();collection=Splines();bpy.data.curves.new.return_value.splines=collection
try:
    generated=fit(bpy,Path.cwd(),MagicMock(),MagicMock(),skin,lambda x,host:x,None,None,smooth_path,MagicMock(),
                  np.load(p/'lip-follicles.npz'),np.load(p/'twirl-triangulated.npz'),sys.argv[1])
except AssertionError as exc:
    import traceback
    tb=exc.__traceback__
    while tb.tb_next:tb=tb.tb_next
    print('Failure at',tb.tb_lineno,'successful splines',len(collection),'omissions',tb.tb_frame.f_locals.get('omitted'))
    raise
print('Valid paths submitted',generated)
