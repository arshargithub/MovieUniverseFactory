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
# Converge both lower wraps to the traced temple points in the frontal
# camera. Extend the fit toward the nape so the return does not hang below
# either point. The front brow and the hanging panel below the tuck stay fixed.
rim=(grid[0]-cam[:3,3])@cam[:3,:3]*174.82
screen=np.column_stack([384+rim[:,0],384-rim[:,1]])
for cols,control,centre,radius in [
    ([40,60,80,92,100,110],[(256,455),(230,452),(226,451),(228,451),(233,436),(248,404)],80,36),
    ([194,205,216,228,242,255],[(488,342),(496,391),(502,420),(505,430),(506,426),(509,417)],226,31)]:
    goal=np.column_stack([np.interp(j,cols,[v[k] for v in control]) for k in (0,1)])
    delta=goal-screen
    delta[:,0]=np.clip(delta[:,0],-30,26)
    delta[:,1]=np.clip(delta[:,1],-40,28)
    blend=weight(centre,radius)*np.clip((j-cols[0])/8,0,1)*np.clip((cols[-1]-j)/8,0,1)
    tip[:,0]=tip[:,0]*(1-blend)+blend*delta[:,0]/174.82
    tip[:,2]=tip[:,2]*(1-blend)-blend*delta[:,1]/174.82
grid+=np.exp(-(np.arange(175)[:,None,None]/34)**2)*tip
q=(grid-cam[:3,3])@cam[:3,:3]*174.82
x=384+q[:,:,0];y=384-q[:,:,1]
rgb=np.asarray(refs()[0],float);r,g,b=rgb.transpose(2,0,1)
mask=(b>r+4)&(b>g+1)&(r<144)
v=mask[np.clip(y.round().astype(int),0,767),np.clip(x.round().astype(int),0,767)]
reach=np.min(np.where(v,np.arange(175)[:,None],175),axis=0)
reach=np.minimum(68,reach)*np.clip((j-90)/20,0,1)*np.clip((248-j)/23,0,1)
reach=gaussian_filter1d(reach,1.35,mode='wrap')
np.savez_compressed(D/'final-course.npz',tip=tip.astype('f'),start=reach.astype('f'))
print('centre rows',np.round(reach[100:230:10]))
