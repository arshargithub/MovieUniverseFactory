"""Sample the exposed chin and mouth corners using the registered study and skin."""
from pathlib import Path
import json,sys
import numpy as np
from ctypes import CDLL,c_void_p
sys.path.insert(0,'results/sikh565-crown')
from boards import refs
d=Path('results/sikh567-wrap-and-twirl')
f=np.array(json.loads(next(Path('.runtime/factory-native').glob('*289-twirlreliefbase567-front/frames.json')).read_text())['frames'][0]['camera_matrix'])
mesh=np.load(next(Path('.runtime/factory-native').glob('*261-fitread567-dress/fit-readback.npz')))
scale=768/(3.82*1.15)
w=(mesh['skin']-f[:3,3])@f[:3,:3]*scale
points=np.ascontiguousarray(np.column_stack([384.+w[:,0],384.-w[:,1],w[:,2]]))
faces=np.ascontiguousarray(mesh['faces'].astype('i'))
depth=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i')
ptr=lambda a:a.ctypes.data_as(c_void_p)
CDLL('/private/tmp/mf567-fit.dylib').project(ptr(points),ptr(faces),len(faces),0,ptr(depth),ptr(ids),768,768)
im=np.array(refs()[0],dtype='f')/255.
np.savez_compressed(d/'perioral.npz',depth=depth[415:550,269:499],rgb=im[415:550,269:499])
