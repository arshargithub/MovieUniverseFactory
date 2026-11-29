"""Prepare hair-only albedo and opacity from the two directional studies."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, distance_transform_edt

def prepare():
    src=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
    rgb=np.asarray(src,dtype=float);yy,xx=np.indices(rgb.shape[:2])*800/src.width
    lum=rgb@np.array([.23,.65,.12]);warm=rgb[:,:,0]-rgb[:,:,2]
    for name,x0,x1 in [('front',.045,.219),('profile',.25,.394)]:
        if name=='front':
            boundary=np.interp(xx,[49,55,62,73,82,91,101,108,118,124,133,141,151,155,161],[150,139,145,156,163,174,172,169,176,166,158,154,142,138,150])
        else:
            boundary=np.interp(xx,[210,220,225,231,239,244,254,265,275,285,292,298,305],[181,175,174,171,163,157,151,140,129,128,144,162,165])
        steep=np.clip((yy-boundary+.6)/3,0,1)
        inside=np.clip((78-lum)/36,0,1)*np.clip((40-warm)/23,0,1)
        alpha=steep*inside*np.clip((255-yy)/3,0,1)
        if name=='profile':
            # Stop on the skin ahead of the ear and under the throat.
            rear=np.interp(yy,[125,140,150,162,175,193,207,225,237,251],[286,288,291,297,301,296,287,275,259,239])
            alpha*=np.clip((rear-xx)/3,0,1)
        else:
            alpha*=np.clip((xx-46)/4,0,1)*np.clip((163-xx)/4,0,1)
        keep=(alpha>.65)&(lum<83)
        _,idx=distance_transform_edt(~keep,return_indices=True)
        tone=np.where(keep,lum,lum[tuple(idx)])
        tone=np.clip(10+.90*tone+.26*(tone-gaussian_filter(tone,3)),9,93)
        color=np.uint8(np.clip(tone[:,:,None]*[1.05,1,.95],0,255))
        out=Image.fromarray(np.dstack((color,np.uint8(alpha*255))))
        out.crop((int(src.width*x0),int(src.height*.5),int(src.width*x1),src.height)).save(Path(__file__).with_name(name+'-coat.png'))

if __name__=='__main__': prepare()
