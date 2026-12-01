"""Recover the direction and relative pigment of long locks in the two real designs."""
from pathlib import Path
import sys,numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw
sys.path.insert(0,'results/sikh565-crown')
from boards import refs
fields={}
front,portrait=refs()
regions={
 'front':[(243,443),(278,449),(306,486),(339,490),(362,485),(386,483),(416,488),(432,490),(459,474),(483,450),(508,448),(508,549),(498,602),(485,634),(466,655),(435,676),(388,692),(351,683),(314,667),(287,640),(261,598),(243,551)],
 'left':[(282,441),(331,441),(375,468),(405,481),(435,481),(456,477),(480,475),(511,457),(529,451),(545,503),(553,552),(552,581),(542,608),(528,636),(509,651),(478,674),(446,679),(415,659),(377,636),(350,610),(325,579),(301,546),(286,505)]}
for key,im in [('front',front),('left',portrait)]:
    rgb=np.asarray(im,dtype=float)/255
    g=rgb@np.array([.299,.587,.114])
    gx=gaussian_filter(g,1.1,order=(0,1));gy=gaussian_filter(g,1.1,order=(1,0))
    ang=.5*np.arctan2(2*gaussian_filter(gx*gy,2.6),gaussian_filter(gx*gx-gy*gy,2.6))+np.pi*.5
    vx=np.cos(ang);vy=np.sin(ang);vx*=np.sign(vy);vy=np.abs(vy)
    sel=Image.new('L',(768,768));ImageDraw.Draw(sel).polygon(regions[key],fill=255)
    sl=np.s_[420:711,224:563]
    fields[key]=np.stack([vx[sl],vy[sl],g[sl],np.asarray(sel)[sl]/255.],axis=-1).astype('f')
np.savez_compressed(Path('results/sikh567-wrap-and-twirl')/'beard-flow-fields.npz',**fields)
