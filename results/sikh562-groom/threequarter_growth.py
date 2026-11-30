"""Register the approved painted portrait on eyes, nose and mouth for three-quarter hair direction."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as dist, gaussian_filter as blur
D=Path(__file__).resolve().parent
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import warp,similarity
src=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
anchors=np.array([(221,185),(269,185),(261,216),(250,248)])*1024/453
pos=warp(src,*similarity(anchors,[(416,335),(505,334),(478,400),(465,452)]))
def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)
mask=Image.new('L',pos.size)
outline=[(315,380),(343,397),(367,425),(383,432),(390,443),(409,450),(428,467),(449,477),(477,478),(491,464),(502,455),(519,465),(530,483),(544,509),(559,543),(560,576),(553,605),(541,632),(520,649),(494,669),(469,673),(444,664),(418,654),(391,642),(370,620),(350,605),(329,585),(314,554),(300,531),(292,501),(285,476),(286,445),(292,413)]
ImageDraw.Draw(mask).polygon(outline,fill=255)
a=np.asarray(pos,float);lum=a@np.array([.26,.56,.18]);inside=np.asarray(mask)>0
# Exclude skin, jacket and sky. The source's warm rim light should continue
# to come from the film lights in Blender.
known=inside&(lum<85)&((a[:,:,0]-a[:,:,2])<47)
idx=dist(~known,return_distances=False,return_indices=True)
co=lum[idx[0],idx[1]]
weight=ease(dist(inside)/14)
low=blur(co,4);broad=blur(co,24)
pig=np.clip(27+.34*(broad-25)+1.20*(low-broad)+1.06*(co-low),5,91)
rgb=np.stack([pig*1.03,pig,pig*.93,weight*255],axis=-1)
Image.fromarray(np.uint8(np.clip(rgb,0,255))).save(D/'threequarter-pigment.png')
dy,dx=np.gradient(blur(co,1.1));xx,xy,yy=[blur(x,3.2) for x in (dx*dx,dx*dy,dy*dy)]
angle=.5*np.arctan2(2*xy,xx-yy);c=np.cos(angle)
slope=np.clip(-np.sin(angle)/np.maximum(.33,c),-1.35,1.35)*np.hypot(xx-yy,2*xy)/(xx+yy+2)*weight
np.savez_compressed(D/'threequarter-directions.npz',slope=slope.astype('f'),coverage=weight.astype('f'))
