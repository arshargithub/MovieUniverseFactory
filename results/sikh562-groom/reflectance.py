"""Extract reference hair variation and sparse growth without storing skin colour."""
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter
import numpy as np,sys
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import REF,M,B,warp,REF_Y,REF_L,REF_R
D=Path('results/sikh562-groom')
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def save(name,src,weight,clear):
 rgb=np.asarray(src,float);l=rgb@np.array([.28,.55,.17])
 # Separate variations between locks and fine shaft changes from wide lighting gradients.
 low=gaussian_filter(l,11);broad=gaussian_filter(l,38)
 corrected=np.clip(32+.75*(low-broad)+1.15*(l-low),5,98)
 # R contains sRGB-scale fibre darkness; evaluated as data in the native shader.
 value=corrected/100
 atlas=np.stack([value,np.clip(weight,0,1),np.clip(clear,0,1)],axis=2)
 Image.fromarray(np.uint8(np.round(255*atlas))).save(D/name)
r=np.asarray(warp(REF,M,B),float);Y,X=np.indices(r.shape[:2]);lo=np.interp(Y,REF_Y,REF_L);hi=np.interp(Y,REF_Y,REF_R)
wf=smooth((Y-485)/31)*smooth((X-lo+1)/10)*smooth((hi-X+1)/10)*smooth((691-Y)/12)
wf*=smooth((r[:,:,2]+59-r[:,:,0])/22)
save('pigment-front.png',r,wf,np.zeros_like(wf))
s=np.asarray(Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('RGB'),float)[:654,:488]
y,x=np.indices(s.shape[:2]);up=np.interp(x,[62,92,108,125,150,178,198,218,245],[417,410,403,374,345,317,284,297,369])
ws=smooth((x-20)/28)*smooth((249-x)/35)*smooth((y-up+2)/34)*smooth((625-y)/21)*smooth((93-gaussian_filter(s[:,:,0],4))/34)
skin=smooth((gaussian_filter(s[:,:,0],.72)-70)/45)*smooth((x-103)/17)*smooth((204-x)/11)*smooth((y-up+14)/12)*smooth((up+49-y)/15)
save('pigment-side.png',s,ws,skin)
