"""Reconstruct a continuous envelope independently of contrast changes within cloth or hair."""
from turnaround_surface import D, views, CAM
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image
def prepare(part):
    src=views(part);height,width=600,1200
    a=np.linspace(-np.pi,np.pi,width)[None,:];s,c=np.sin(a),np.cos(a)
    v=np.linspace(0,1,height)[:,None]
    if part=="cloth":
        old=np.load(D/"cloth-loft.npy")
        floor=np.interp(a[0],np.linspace(-np.pi,np.pi,321),old[0,:,2]);z=floor+(1.955-floor)*v
        knots=[-.68,-.42,-.12,.16,.52,.82,1.13,1.40,1.62,1.78,1.89,1.955]
        radii=[.73,.83,.98,1.07,1.15,1.16,1.13,1.00,.82,.63,.36,.012]
        depth=[.79,.99,1.10,1.14,1.17,1.18,1.15,1.04,.86,.67,.40,.012]
        f=lambda values:PchipInterpolator(knots,values)(z.clip(min(knots),max(knots)))
        x=-.035+f(radii)*s;y=.085-f(depth)*c
    else:
        z=np.broadcast_to(-1.68+1.98*v,(height,width)).copy()
        knots=[-1.68,-1.60,-1.47,-1.29,-1.08,-.83,-.61,-.35,-.10,.30]
        f=lambda values:PchipInterpolator(knots,values)(z)
        x=.018+f([.05,.30,.46,.625,.716,.77,.79,.76,.71,.70])*s
        y=f([-.80,-.83,-.84,-.819,-.767,-.65,-.55,-.47,-.40,-.32])-f([.06,.26,.43,.54,.615,.703,.75,.77,.78,.77])*c
    clr=np.zeros((*z.shape,3));wt=np.zeros(z.shape);alpha=np.zeros(z.shape);an=np.zeros_like(wt)
    for i,(angle,cx,cy,scale,color,sdf,*_) in enumerate(src):
        if part=="beard" and i==2:continue
        u=cx+scale*(x*np.cos(angle)+y*np.sin(angle))
        row=cy-scale*z
        def sample(m):return map_coordinates(m,[row,u],order=1,mode="nearest")
        dist=sample(sdf)
        w=np.maximum(0,np.cos(a-angle))**6
        if part=="beard" and i in (1,3):w=w+.24*np.maximum(0,-c)*np.maximum(0,np.cos(a-angle))**2
        wcolor=w*np.clip((dist+10)/14,.005,1)
        for j in range(3):clr[:,:,j]+=wcolor*sample(color[:,:,j])
        wt+=wcolor
        alpha+=w*np.clip((dist+1.1)/3.5,0,1);an+=w
    clr/=np.maximum(wt[:,:,None],1e-7)
    if part=="beard":
        alpha/=np.maximum(an,1e-7);alpha*=np.clip((c+.55)/.28,0,1)
        # Only actual cheek / upper-lip hair may appear above the mouth.
        alpha*=np.clip((-.177+.39*abs(s)**1.9-z)/.055,0,1)
        # Softly varying hem reveals individual fibres without slicing inner curls.
        alpha*=np.clip((z+1.65-.035*np.cos(7*a)-.018*np.sin(15*a))/.09,0,1)
    else:alpha[:]=1
    lum=clr.mean(2)/255.
    detail=gaussian_filter(lum,(2.8,3.5),mode=("nearest","wrap"))-gaussian_filter(lum,(14,17),mode=("nearest","wrap"))
    relief=np.clip(detail*(.22 if part=="cloth" else .10),-.014,.014)
    x+=relief*s;y-=relief*c
    rgba=np.uint8(np.rint(np.clip(np.dstack([clr,255*alpha]),0,255)))
    Image.fromarray(rgba[::-1]).save(D/(part+"-smooth.png"))
    gg=np.stack((x,y,z),axis=2)
    ks=np.linspace(0,width-1,321).round().astype(int);js=np.linspace(0,height-1,175).round().astype(int)
    gg=gg[js[:,None],ks].astype(np.float32)
    gg[:,-1]=gg[:,0]
    np.save(D/(part+"-smooth.npy"),gg,allow_pickle=False)
if __name__=="__main__":
    for p in ("cloth","beard"):prepare(p)
