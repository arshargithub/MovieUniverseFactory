"""Use the painting's actual crest breaks and nape cutbacks in a registered portrait."""
from trace import *
from PIL import Image
from scipy.ndimage import gaussian_filter1d
xs,top=outline()
# On the lit leading edge the dark painted trough lies inside the outside highlight.
art=np.asarray(refs()[1],float)
for i,x in enumerate(xs):
    if x<474:continue
    y=top[i];section=art[y-14:y+1,x]
    bright=np.where((section[:,0]>88)&(section[:,2]>99)&(section[:,2]-section[:,0]<64))[0]
    if len(bright):top[i]=y-14+bright[0]
top=gaussian_filter1d(top.astype(float),1.2)
coords=np.arange(768)
low=np.array([(276,156),(300,151),(320,147),(340,147),(360,155),(385,167),(405,174),(427,185),(445,204),(462,219),(470,231),(478,240)])
def image_profiles(frame):
    data=np.asarray(frame,float);dif=np.linalg.norm(data-data[:,10:11],axis=2)
    filled=dif>19
    return gaussian_filter1d(filled.argmax(axis=0).astype(float),1.6),gaussian_filter1d(filled.argmax(axis=1).astype(float),2)
u,v=image_profiles(view(235,'left','lap565'))
# Use the positive reference as the target only where its edges have been observed.
np.savez(d/'edges.npz',top_source=np.interp(coords,xs,top),top_native=u,
         rear_source=np.interp(coords,low[:,0],low[:,1]),rear_native=v)
