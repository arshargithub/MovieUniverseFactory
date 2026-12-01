"""Compare the actual angular course breaks and temple silhouettes in both native cameras."""
from trace import outline
from sources import d, refs, view
from scipy.ndimage import gaussian_filter1d
import numpy as np

axis=np.arange(768)
curves=np.load(d/'edges.npz')
payload=dict(top=curves['top_source'],rear=curves['rear_source'])
for key,side in [('left',1),('right',-1)]:
    a=np.asarray(view(238,key,'indigo565'),float)
    if side<0:a=a[:,::-1]
    mask=np.linalg.norm(a-a[:,10:11],axis=2)>19
    payload[key]=gaussian_filter1d(mask.argmax(axis=0).astype(float),1.8)
    payload[key+'_rear']=gaussian_filter1d(mask.argmax(axis=1).astype(float),1.6)
np.savez(d/'ridge-guide.npz',**payload)
