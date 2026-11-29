from pathlib import Path
import numpy as np
from PIL import Image
D=Path('results/sikh556-beard')
im=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
# Coordinates in the approved 800-pixel-wide turnaround; each table follows
# the outer visible hair, excluding collar, ear and background.
levels=[140,150,160,170,180,190,200,210,220,228,235,240,244,248,252,255]
bounds={
'front':([52,51,48,47,46,47,48,50,52,57,64,72,77,85,95,105],
         [158,157,158,159,160,160,158,157,155,152,148,143,138,131,119,108]),
'profile':([221,219,216,216,212,210,210,209,209,211,213,216,218,222,232,238],
           [294,296,300,302,302,299,295,290,283,279,273,266,259,249,236,238])}
def clip(a):return np.clip(a,0,1)
Y,X=np.indices((im.height,im.width));x=X*800/im.width;y=Y*800/im.width
px=np.asarray(im).astype(float)
value=px.max(axis=2);warm=px[:,:,0]-px[:,:,2]
for name,(left,right) in bounds.items():
    l=np.interp(y,levels,left);r=np.interp(y,levels,right);distance=np.minimum(x-l,r-x)
    if name=='front':
        top=177.5-21*clip((abs(x-106)-17)/30)
    else:
        top=175-19*clip((x-226)/50)
    inner=clip((distance-3)/5)*clip((y-top-5)/6)
    dark=clip((141-value)/70)*clip((72-warm)/37)
    mask=clip((distance+2.4)/3.3)*clip((y-top)/8)*clip((254-y)/3)*np.maximum(.97*inner,dark)
    if name=='front':
        mask*=1-clip((warm-31)/17)*clip((y-201)/10)*clip((20-distance)/9)
    else:
        mask*=1-clip((warm-37)/21)*clip((x-(r-16))/12)
    rgb=px.copy()
    # Decontaminate pale background behind individual edge hairs.
    rgb=np.minimum(rgb,72+105*inner[:,:,None]);rgb=np.uint8(np.clip(rgb,0,255))
    Image.fromarray(np.dstack((rgb,np.uint8(255*mask)))).crop((int(im.width*(.045 if name=='front' else .25)),int(im.height*.50),int(im.width*(.219 if name=='front' else .394)),im.height)).save(D/(name+'-volume.png'))
