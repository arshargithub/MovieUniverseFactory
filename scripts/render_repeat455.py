"""Calibrated diagnostic for this432x768EEVEEreview, not an artistic/source waiver."""
import numpy as np
MAX_CHANNEL_ERROR=1
MAX_CHANGED_PIXELS=64  # next power of2 above observed39; .0193%of331776pixels.
def metrics(a,b):
 a,b=np.asarray(a),np.asarray(b)
 if a.shape!=b.shape or a.ndim!=3:raise ValueError('REPEAT455_IMAGE_PROFILE')
 d=np.abs(a.astype(int)-b.astype(int));return dict(max_rgb=int(d.max()),different_pixels=int((d.max(axis=2)>0).sum()))
def accepted(m,*,source_exact,camera_delta,profile_exact):
 return bool(source_exact and profile_exact and camera_delta==0 and m['max_rgb']<=MAX_CHANNEL_ERROR and m['different_pixels']<=MAX_CHANGED_PIXELS)
