"""Estimate relative optical coverage; only density crosses into the live groom."""
from pathlib import Path
import runpy
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
c=runpy.run_path('results/sikh560-beard-audit/compare.py')
near=c['frame']('slope560',179,'profile').crop((145,59,633,713))
def channel(pic):
    return gaussian_filter(np.asarray(pic,dtype=float)[:,:,0],1.8)
source, base, dense=map(channel,(c['REF'],c['OLD'],near))
# Light levels differ across captures. Estimate the local skin level from the
# upper cheek, then estimate the fractional coverage for the added fine hair.
x=np.arange(488)
skin_ratio=np.interp(x,[110,140,160,180,210],[.9,.92,.84,.75,.72])
target=source*skin_ratio[None,:]
fraction=np.clip((base-target)/np.maximum(base-dense,12),.015,.98)
transmission=np.maximum(1-fraction,.02)
weight=np.clip(-np.log(transmission)/3.7,.015,.83)
np.save(Path('results/sikh560-beard-audit/density.npy'),weight[275:415,105:235].astype('f4'),allow_pickle=False)
