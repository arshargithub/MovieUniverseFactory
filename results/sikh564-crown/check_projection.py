"""Read-only diffuse map check in the review camera, before launching a native worker."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import LinearNDInterpolator
from scipy.ndimage import map_coordinates
import sys
sys.path.insert(0,'results/sikh558-silhouette')
from overlay import REF,M,B,warp

d=Path('results/sikh564-crown')
g=np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy')
js,ks=np.indices(g.shape[:2]);keep=(ks>80)&(ks<240)
x,y,z=g.transpose(2,0,1)
s=768/(3.82*1.15)
u=384+s*(x+.000445)
v=384-s*((z-.06)*.999861+(y+.171191)*.016664)
lookup=LinearNDInterpolator(np.stack((u[keep],v[keep]),axis=1),np.stack((ks[keep]/320,1-js[keep]/174),axis=1))
Y,X=np.mgrid[44:248,389:588];q=lookup(X,Y);good=np.isfinite(q[:,:,0]);q=np.nan_to_num(q)
out=Image.new('RGB',(3*199,204))
out.paste(warp(REF,M,B).crop((389,44,588,248)),(0,0))
for i,name in enumerate(('registered-winding','winding-checked'),1):
    atlas=np.array(Image.open(d/(name+'.png')).convert('RGB')).astype(float)
    rgb=np.stack([map_coordinates(atlas[:,:,ch],[q[:,:,1]*(len(atlas)-1),q[:,:,0]*(atlas.shape[1]-1)],order=1) for ch in range(3)],axis=2)
    rgb[~good]=[150,150,150]
    out.paste(Image.fromarray(rgb.astype('uint8')),(i*199,0))
out.save(d/'projection-control.jpg',quality=98)
