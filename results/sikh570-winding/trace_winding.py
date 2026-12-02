"""Register the base course and brow opening to the frontal drawing in cloth coordinates."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.ndimage import gaussian_filter1d
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import refs
D=Path('results/sikh570-winding')
grid=np.load('results/sikh567-wrap-and-twirl/seated-volume.npz')['grid'].astype(float)+np.load('results/sikh568-rider/sewn-turns.npz')['delta']
cam=np.array(json.loads(next(Path('.runtime/factory-native').glob('*c307-meridians568-front/frames.json')).read_text())['frames'][0]['camera_matrix'])
j=np.arange(320)
def weight(center,radius):
    return np.exp(-((j-center)/radius)**4)
tip=np.zeros((320,3))
tip[:,0]=-.074*weight(86,22)+.041*weight(222,23)
tip[:,2]=.162*weight(86,22)-.110*weight(218,17)
tip[:,1]=-.055*(weight(86,22)+weight(218,19))
grid+=np.exp(-(np.arange(175)[:,None,None]/34)**2)*tip
q=(grid-cam[:3,3])@cam[:3,:3]*174.82
x=384+q[:,:,0];y=384-q[:,:,1]
rgb=np.asarray(refs()[0],float);r,g,b=rgb.transpose(2,0,1)
mask=(b>r+4)&(b>g+1)&(r<144)
v=mask[np.clip(y.round().astype(int),0,767),np.clip(x.round().astype(int),0,767)]
reach=np.min(np.where(v,np.arange(175)[:,None],175),axis=0)
reach=np.minimum(68,reach)*np.clip((j-90)/20,0,1)*np.clip((248-j)/23,0,1)
reach=gaussian_filter1d(reach,1.35,mode='wrap')
np.savez_compressed(D/'course.npz',tip=tip.astype('f'),start=reach.astype('f'))
print('centre rows',np.round(reach[100:230:10]))
