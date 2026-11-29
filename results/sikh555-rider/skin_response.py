"""Recover local skin reflectance from the two original likeness studies and rendered swatches."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
root=Path('.runtime/factory-native'); dest=Path('results/sikh555-rider')
levels=np.array([[.11,.042,.020],[.34,.155,.080],[.67,.36,.205]])
def read(path):
    return np.asarray(Image.open(path).convert('RGB').resize((768,768),Image.Resampling.LANCZOS),float)/255
def recover(view,continuous=False):
    src=read(Path('.runtime/art-direction/sikh552-head/guides')/f'fit-{view}.png')
    prefix=('c133-pair133' if view=='front' else 'c131-sill131')
    worn=read(root/f'sikh552-rider-face-turban-{prefix}-source-{view}-bare/frame.png')
    x0,y0,x1,y1=(303,291,479,423) if view=='front' else (143,284,322,423)
    y,x=np.indices(src.shape[:2])
    if view=='front':
        annulus=((x>320)&(x<340)|(x>440)&(x<465))&(y>305)&(y<363)
    else:
        annulus=(x>272)&(x<305)&(y>299)&(y<341)
    gain=np.clip(np.median((worn[annulus]+.025)/(src[annulus]+.025),axis=0),.82,1.35)
    target=(src+.025)*gain-.025
    swatches=np.stack([read(root/f'sikh552-rider-face-turban-c134-skinresponse134-skin-target-{view}-{n}/frame.png') for n in ('shadow','mid','light')])
    a,b,c=[gaussian_filter(s,(.85,.85,0)) for s in swatches]
    left=(target-a)/np.maximum(.025,b-a);right=(target-b)/np.maximum(.025,c-b)
    loglevels=np.log(levels)
    logval=np.where(target<=b,loglevels[0]+left*(loglevels[1]-loglevels[0]),loglevels[1]+right*(loglevels[2]-loglevels[1]))
    val=np.clip(np.exp(np.clip(logval,-6,1)),[.025,.012,.006],[.91,.65,.43])
    if continuous:
        weights=np.array([.2126,.7152,.0722])
        aa,bb,cc=[v@weights for v in (a,b,c)]; goal=target@weights
        # Keep the outer jaw/cheek feather on the measured complexion. All three
        # channels use the same calibrated mix in local logarithmic reflectance.
        lower=np.clip((goal-aa)/np.maximum(5/255,bb-aa),-.72,1.)
        upper=np.clip((goal-bb)/np.maximum(5/255,cc-bb),0,1.48)
        t=np.where(goal<=bb,lower,1+upper)
        val=np.exp(loglevels[0]+np.minimum(t,1)[:,:,None]*(loglevels[1]-loglevels[0])+np.maximum(t-1,0)[:,:,None]*(loglevels[2]-loglevels[1]))
        val=np.minimum(val,[.99,.6,.34])
    # Control single-pixel synthesis noise and preserve variation in the photographed tissue.
    base=gaussian_filter(val,(1.05,1.05,0))
    val=base*np.clip((val+.014)/(base+.014),.88,1.14)
    return np.uint16(np.clip(val[y0:y1,x0:x1],0,1)*65535+.5),[x0,y0,x1,y1]
if __name__=='__main__':
    both={}
    import sys
    continuous='--continuous' in sys.argv
    for view in ('front','oblique'):
        both[view],both[view+'_region']=recover(view,continuous)
    np.savez_compressed(dest/('paired-skin-curve.npz' if continuous else 'paired-skin-reflectance.npz'),**both)
