"""Recover the broad lock relief from the registered study after removing its general lighting."""
from pathlib import Path
from scipy.ndimage import gaussian_filter
import numpy as np,sys
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import REF,M,B,warp
a=np.asarray(warp(REF,M,B).convert('L'),float)
detail=gaussian_filter(a,3.8)-gaussian_filter(a,13)
detail=np.tanh(detail/11)
np.savez_compressed('results/sikh562-groom/wave-field.npz',relief=detail[::2,::2].astype('f'))
