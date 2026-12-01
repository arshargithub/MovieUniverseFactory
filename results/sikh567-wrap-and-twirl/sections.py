"""Construct loft section guides from the registered front and painted quarter."""
from trace_front import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import distance_transform_edt, gaussian_filter
ref,portrait=refs()
r=np.asarray(ref,dtype=float);red,green,blue=r.transpose(2,0,1)
mask=(blue>red+4)&(blue>green+1)&(red<126)
y0,x0=np.mgrid[:768,:768];mask&=(x0>125)&(x0<590)&(y0>44)&(y0<460)
lab,num=label(mask);mask=lab==(np.bincount(lab.ravel())[1:].argmax()+1)
rows=np.arange(49.,520.)
def front(y):
    if y<55:return (347.,367.)
    xx=np.flatnonzero(mask[int(min(y,415))])
    return (xx[0],xx[-1]) if len(xx) else (344.,372.)
lr=np.array([front(y) for y in rows])
# Smooth source brush texture before revolving it into a silhouette.
L,R=[gaussian_filter1d(v.astype(float),3.3) for v in lr.T]
hp=np.array([91,94,98,103,112,130,155,185,220,252,278,300,320,340,360,385,405,427,445,462,470,480])
hl=np.array([419,385,368,345,325,291,244,211,183,161,155,151,147,147,155,167,174,185,204,219,231,240])
hr=np.array([455,470,478,485,503,517,535,545,552,555,556,557,552,549,541,529,513,492,465,436,416,392])
yart=rows+41*np.clip((300-rows)/246,0,1)
left=np.interp(yart,hp,hl);right=np.interp(yart,hp,hr)
co,si=.848048,.529919;s=174.82
rx=np.maximum(.035,(R-L)/(2*s));cx=((R+L)*.5-384)/s-.000445
center=(right+left)*.5
cy=(co*(cx+.000445)-(center-384)/s)/si-.1712
ry=np.sqrt(np.maximum(.02,((right-left)/(2*s))**2-(co*rx)**2))/si
cy=np.clip(gaussian_filter1d(cy,8),-.73,.36)
ry=np.clip(gaussian_filter1d(ry,7),.15,1.30)
np.savez(D/'sections.npz',py=rows,cx=cx,cy=cy,rx=rx,ry=ry)
def dye(img,side):
    a=np.array(img,float);r,g,b=a.transpose(2,0,1)
    if side=='front':mask=(b>r+3)&(b>g+2)&(r<131)&(y0<455)&(x0>145)&(x0<566)&(y0>49)
    else:
        # Restrict paint donors to the inner side of the traced silhouette;
        # a blue night sky is not indigo fabric.
        l=np.interp(y0,hp,hl);rr=np.interp(y0,hp,hr)
        mask=(b>r+3)&(b>g+1)&(r<121)&(y0>98)&(y0<461)&(x0>l+5)&(x0<rr-6)
    ij=distance_transform_edt(~mask,return_distances=False,return_indices=True)
    a=a[ij[0],ij[1]]
    return np.clip(.92*a+1,0,255).astype('uint8')
np.savez_compressed(D/'dyes.npz',front=dye(ref,'front'),hero=dye(portrait,'hero'))
