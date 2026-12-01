from fit_controls import *
from scipy.ndimage import gaussian_filter,grey_closing
from scipy.interpolate import PchipInterpolator
from ctypes import CDLL,c_void_p
g=np.load(next(Path('.runtime/factory-native').glob('*268-bias567-dress/worn-surface.npz')))['grid'].astype(float)
x,y,z=g.transpose(2,0,1);s=174.82
def ease(t):t=np.clip(t,0,1);return t*t*(3-2*t)
# A top-down depth map measures depressions between the physically highest
# portions of the crossed wrap. Close only the recessed vertex rings.
v=g.reshape(-1,3);q=np.ascontiguousarray(np.column_stack([384+s*v[:,0],384+s*v[:,1],s*v[:,2]]))
rr,cc=np.mgrid[:174,:320];a=(rr*320+cc).ravel();b=(rr*320+(cc+1)%320).ravel()
tri=np.stack([np.column_stack([a,b,b+320]),np.column_stack([a,b+320,a+320])],axis=1).reshape(-1,3).astype('i')
d=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i');ptr=lambda a:a.ctypes.data_as(c_void_p)
CDLL('/private/tmp/mf567-fit.dylib').project(ptr(q),ptr(tri),len(tri),0,ptr(d),ptr(ids),768,768)
d=np.maximum(d/s,.30);roof=gaussian_filter(grey_closing(d,size=(41,41)),5.0)
field=map_coordinates(roof,[384+s*y,384+s*x],order=1,mode='nearest')
top=ease((z-1.21)/.46)
shift=np.zeros_like(g);shift[:,:,2]+=top*np.clip(field-z,0,.19)
# Lean the dominant crest over the front edge. It can move in depth without
# changing the frontal width. Behind that crest the winding follows one sloping plane.
diam=ease((z-1.35)/.45);crest=np.exp(-((x-.14)/.68)**2-((y+.17)/.72)**2)
shift[:,:,1]-=.23*diam*crest
shift[:,:,2]-=.060*diam*ease((y+.02)/.42)
shift[:,:,2]+=.040*diam*np.exp(-((y+.44-.46*x)/.15)**2)
# Observe both registered projections and round only local undulations on the
# outside slope. Keep the single foremost directional crease.
a=np.arctan2(x,-(y+.08));light=ease((abs(a)-.80)/.63)*ease((z-.23)/.40)
r=np.hypot(x,y+.08);base=gaussian_filter(r,(4.8,4.5),mode=('nearest','wrap'))
dr=(base-r)*.92*light;shift[:,:,0]+=np.sin(a)*dr;shift[:,:,1]-=np.cos(a)*dr
t=np.linspace(0,1,78)
knots=np.array([[0,254,254,480],[.08,237,268,500],[.21,215,267,534],[.39,187,255,579],[.53,171,234,617],[.62,164,216,641],[.68,162,212,648],[.75,142,205,671],[.85,125,198,696],[.91,123,188,714],[.96,128,163,725],[1,138,152,737]],float)
tail=PchipInterpolator(knots[:,0],knots[:,1:],axis=0)(t)
np.savez_compressed(D/'crest-and-fall.npz',shift=shift.astype('f'),tail=tail.astype('f'))
