"""Infer the upper crown section at each height from two registered outlines.

The frontal width and the position of the peak in the hero quarter together
locate that peak in depth. Holding the top of the old donor at the centre of
the scalp had made a smooth frontal trace compatible with a domed profile.
"""
from fit_controls import *
from scipy.ndimage import gaussian_filter
d=np.load(next(Path('.runtime/factory-native').glob('*270-crestfall567-dress/worn-surface.npz')))
g=d['grid'].astype(float);F,L,_,_=control();s=174.82;rows=np.arange(768)
def bounds(mask):
 ok=mask.sum(axis=1)>2;lo=mask.argmax(1);hi=767-mask[:,::-1].argmax(1)
 return [gaussian_filter1d(np.interp(rows,rows[ok],v[ok]),2.7) for v in [lo,hi]]
fl,fr=bounds(F);pl,pr=bounds(L)
# Align their maxima vertically. Both may place the highest pixel a couple
# of pixels apart, and the real cameras have a small elevation.
pl=np.interp(rows-2,rows,pl);pr=np.interp(rows-2,rows,pr)
dye=np.load(D/'turn-pigments.npz');profiles=[]
for i in [1,3]:
 lo,hi=dye['bounds'+str(i)];ya,yb=dye['span'+str(i)];pos=ya+np.clip((rows-54)/(486-54),0,1)*(yb-ya)
 profiles.append(np.interp(pos,np.arange(len(lo)),hi-lo)*.944/2)
xc=(fr+fl)/2-384;pc=(pr+pl)/2-384;rx=np.maximum(1,(fr-fl)/2);rp=np.maximum(1,(pr-pl)/2)
C,S=.848048,.529919
yc=(C*xc-pc)/S;ry=np.maximum(2,np.mean(profiles,axis=0))
ry=np.maximum(ry,(rp-C*rx)/S+1);rho=np.clip((C*C*rx**2+S*S*ry**2-rp**2)/(2*C*S*rx*ry),-.91,.91)
# Avoid a broad cap. The last loops converge on the traced forward crest.
a0=np.deg2rad(np.arange(320)/320*360-180);t=(np.arange(175)-56)/(174-56);t=np.clip(t,0,1)
low=g[56,:,2];top=.06+(384-54.3)/s
height=low+np.sin(np.pi*t[:,None]/2)**1.26*(top-low);py=384-s*(height-.06)
def at(q):return np.interp(py,rows,q)
shape=np.array([at(xc)+at(rx)*np.sin(a0),at(yc)+at(ry)*(at(rho)*np.sin(a0)-np.sqrt(1-at(rho)**2)*np.cos(a0))]).transpose(1,2,0)/s
shape[:,:,1]-=.1712
# Near the maximum use the common traced crest point, sharply turning into
# the leading cloth. This preserves a narrow folded return across the top.
tip=np.array([(374.5-384)/s,(C*(374.5-384)-(441-384))/S/s-.1712])
k=np.clip((py-54.3)/9,0,1);k=np.sin(np.pi*k/2)**.7
shape=tip+(shape-tip)*(.030+.970*k[:,:,None])
target=np.dstack((shape,height));w=np.clip((t-.0)/.32,0,1);w=w*w*(3-2*w)
delta=(target-g)*w[:,None,None]
# Soft relief along the existing high diagonals stops just below the tight
# terminal return. The directions come from the actual fitted material.
atlas=np.array(Image.open(D/'visible-warp.png'),float);H,W=atlas.shape[:2]
vv,uu=np.meshgrid(np.linspace(H-1,0,175),np.arange(320)/320*.8*W,indexing='ij')
l=atlas@[.24,.59,.17];shade=map_coordinates(l,[vv,uu],order=1)
small=gaussian_filter(shade,(1.7,1.25),mode=('nearest','wrap'));wide=gaussian_filter(shade,(10,5.5),mode=('nearest','wrap'))
gain=.026*np.tanh((small-wide)/7)*w[:,None]*np.sin(np.pi*t[:,None])
delta[:,:,0]+=np.sin(a0)*gain;delta[:,:,1]-=np.cos(a0)*gain
np.savez_compressed(D/'traced-crest-volume.npz',delta=delta.astype('f'))
print('Inferred crest xy',tip.round(3),'previous apex',g.reshape(-1,3)[g[:,:,2].argmax()].round(3))
