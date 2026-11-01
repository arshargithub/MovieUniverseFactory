import importlib.util
from pathlib import Path
import numpy as np
spec=importlib.util.spec_from_file_location('render_repeat455',Path(__file__).parents[1]/'scripts/render_repeat455.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def test_tiny_repeat_noise_cannot_hide_source_camera_or_meaningful_pixel_change():
 a=np.zeros((432,768,4),dtype=np.uint8);b=a.copy();b[0,0,0]=1;q=m.metrics(a,b);assert q==dict(max_rgb=1,different_pixels=1);assert m.accepted(q,source_exact=True,camera_delta=0,profile_exact=True)
 for kwargs in [dict(source_exact=False,camera_delta=0,profile_exact=True),dict(source_exact=True,camera_delta=.000001,profile_exact=True),dict(source_exact=True,camera_delta=0,profile_exact=False)]:assert not m.accepted(q,**kwargs)
 b[0,0,0]=2;assert not m.accepted(m.metrics(a,b),source_exact=True,camera_delta=0,profile_exact=True)
 b=a.copy();b[0,:65,0]=1;assert not m.accepted(m.metrics(a,b),source_exact=True,camera_delta=0,profile_exact=True)
