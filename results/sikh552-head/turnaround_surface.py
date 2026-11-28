"""Build fixed four-view material maps and radial lofts from the outfit turnaround.

Photo positions are calibrated to the native fit's eye height, ear axis and
profile depth. Each sleeve of the loft has a complete reverse surface. No
flat cards are used for either the beard mass or crown.
"""
from pathlib import Path
import hashlib
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.interpolate import PchipInterpolator

D=Path(".runtime/art-direction/sikh552-head/guides")
INPUT=D/"actor-turnaround.png"
# Image centers are the ear-plane origins (x,y), not the nose tips. A small
# yaw in the front source is visible as an offset between skull and nose.
CAM=[(-8,264,375,187),(90,286,375,184),(180,272,375,188),(-90,247,375,182)]
W=1536; H=688
def main_component(mask):
    group,n=ndi.label(mask)
    counts=np.bincount(group.ravel());counts[0]=0
    return group==np.argmax(counts)
def extend(rows,values,stations):
    good=np.isfinite(values)
    return np.interp(stations,rows[good],ndi.gaussian_filter1d(values[good],2.0))
def views(part):
    arr=np.array(Image.open(INPUT).convert('RGB'),dtype=float)
    data=[]
    for k,(ang,cx,cy,scale) in enumerate(CAM):
        im=arr[:,k*543:(k+1)*543]
        r,g,b=im.transpose(2,0,1)
        yy,xx=np.indices(r.shape)
        blue=(b>r*1.13+2)&(b>g*1.08+1)&(r<133)
        if part=="cloth":
            mask=main_component(ndi.binary_closing(blue,iterations=2))
            if k==0:mask |= (xx>175)&(xx<390)&(yy<240)&(yy>150)&(g>78)&(r>1.22*g)&(b<.71*g)
            if k==1:mask |= (xx<163)&(xx>68)&(yy<251)&(yy>175)&(g>65)&(r>1.22*g)&(b<.71*g)
            if k==3:mask |= (xx>335)&(xx<458)&(yy<248)&(yy>170)&(g>68)&(r>1.22*g)&(b<.71*g)
        else:
            # Root hair, moustache and beard. Preserve the lip break; omit the
            # eyebrows, nostrils, neutral backdrop and cream costume.
            mask=(r<104)&(g<88)&(b<85)&((r-g)<32)&((g-b)<22)&(b<r*1.09+2)&(yy>350)
            mask &= ~ndi.binary_dilation(blue,iterations=2)
            mask=main_component(ndi.binary_closing(mask,iterations=3)) if k!=2 else mask
        safe=ndi.binary_opening(mask,iterations=1)
        nearest=ndi.distance_transform_edt(~safe,return_distances=False,return_indices=True)
        rgb=im[nearest[0],nearest[1]]
        # Signed silhouette distance permits a narrow, physical feather.
        sdf=ndi.distance_transform_edt(mask)-ndi.distance_transform_edt(~mask)
        mins=np.where(mask,xx,9999).min(axis=1).astype(float);maxs=np.where(mask,xx,-9999).max(axis=1).astype(float)
        bad=maxs-mins<7;mins[bad]=np.nan;maxs[bad]=np.nan
        base=np.where(mask,yy,0).max(axis=0).astype(float);base[base==0]=np.nan
        zt=(cy-np.where(mask)[0].min())/scale
        zb=(cy-np.where(mask)[0].max())/scale
        data.append((np.deg2rad(ang),cx,cy,scale,rgb,sdf,mins,maxs,base,zt,zb))
    return data

def build(part):
    src=views(part)
    az=np.linspace(-np.pi,np.pi,W,endpoint=False)[None,:]
    v=np.linspace(0,1,H)[:,None]
    s,c=np.sin(az),np.cos(az)
    weights=[np.maximum(0,np.cos(az-a))**8 for a,*_ in src]
    zmax=1.90 if part=="cloth" else .12
    zmin=-.64 if part=="cloth" else -1.67
    def silhouette(z):
        sides=[]
        for a,x0,y0,k,rgb,sdf,left,right,lower,zt,zb in src:
            rows=y0-z*k
            lo=extend(np.arange(len(left)),left,rows)
            hi=extend(np.arange(len(right)),right,rows)
            sides.append(((hi-lo)/(2*k),((hi+lo)*.5-x0)/k))
        rx=(sides[0][0]+sides[2 if part=="cloth" else 0][0])*.5
        ox=(sides[0][1]-sides[2][1])*.5 if part=="cloth" else sides[0][1]-.12
        ry=(sides[1][0]+sides[3][0])*.5;oy=(sides[1][1]-sides[3][1])*.5
        if part=="cloth":
            ox=np.clip(ox,-.16,.12);oy=np.clip(oy,-.12,.20)
        return rx,ox,ry,oy
    if part=="cloth":
        low=np.zeros_like(az)
        for _ in range(3):
            rx,ox,ry,oy=silhouette(np.clip(low[0],-.05,.60))
            x=ox+rx*s;y=oy-ry*c
            bases=[]
            for a,x0,y0,k,rgb,sdf,left,right,lower,zt,zb in src:
                u=x0+k*(x*np.cos(a)+y*np.sin(a))
                base=extend(np.arange(len(lower)),lower,u.ravel()).reshape(u.shape)
                bases.append((y0-base)/k)
            low=sum(w*z for w,z in zip(weights,bases))/sum(weights)
        low=ndi.gaussian_filter1d(np.clip(low,zmin,.86),8,axis=1,mode="wrap")
        z=low+(zmax-low)*v
    else:z=np.broadcast_to(zmin+(zmax-zmin)*v,(H,W)).copy()
    rx,ox,ry,oy=silhouette(z.ravel());rx,ox,ry,oy=(q.reshape(z.shape) for q in [rx,ox,ry,oy])
    if part=="cloth":
        # Round the top of the bundle where the two profile photographs infer
        # slightly different peak heights. Close it continuously to one point.
        cap=np.clip((zmax-z)/.095,0,1)**.58
        rx*=cap;ry*=cap
    else:
        end=np.clip((z-zmin)/.085,0,1)**.56
        rx*=end;ry*=end
    x=ox+rx*s;y=oy-ry*c
    color=np.zeros((*z.shape,3));norm=np.zeros(z.shape);alpha=np.zeros(z.shape)
    for i,((a,x0,y0,k,rgb,sdf,left,right,lower,zt,zb),w) in enumerate(zip(src,weights)):
        u=x0+k*(x*np.cos(a)+y*np.sin(a));row=y0-k*z
        def sample(img):
            return ndi.map_coordinates(img,(row,u),order=1,mode="nearest")
        dist=sample(sdf)
        # Profile views govern the rear margin of the beard, where a direct
        # rear view can only see hairs past the neck.
        if part=="beard" and i==2:continue
        ww=w*np.clip((dist+9)/12,.015,1)
        if part=="beard" and i in (1,3):ww+=.30*np.maximum(0,-c)*np.maximum(0,np.cos(az-a))**2
        for j in range(3):color[:,:,j]+=ww*sample(rgb[:,:,j])
        norm+=ww
        if part=="beard":
            alpha+=w*np.clip((dist+1.2)/3.5,0,1)
    color/=np.maximum(norm[:,:,None],1e-7)
    if part=="beard":
        alpha/=np.maximum(sum(weights[i] for i in (0,1,3)),1e-7)
        alpha*=np.clip((c+.56)/.31,0,1)
        # At the mouth the frontal camera supplies the lip/moustache boundary.
        a,x0,y0,k,rgb,sdf,*rest=src[0]
        u=x0+k*(x*np.cos(a)+y*np.sin(a))
        front=ndi.map_coordinates(sdf,(y0-k*z,u),order=1,mode="nearest")
        use=np.clip((c-.52)/.32,0,1)*np.clip((z+.77)/.24,0,1)
        alpha=alpha*(1-use)+np.clip((front+1)/2.3,0,1)*use
    else:alpha[:]=1
    lum=np.mean(color,axis=2)/255
    lowpass=ndi.gaussian_filter(lum,(2.8,4),mode=("nearest","wrap"))
    broad=ndi.gaussian_filter(lum,(15,19),mode=("nearest","wrap"))
    detail=np.clip((lowpass-broad)*(.72 if part=="cloth" else .45),-.035,.035)
    x+=detail*s;y-=detail*c
    if part=="beard":
        # Coarse growth volume under the side curls rolls into the cheek;
        # authored geometry under the lips must stay in front of fitted skin.
        y-=.035*np.maximum(c,0)*np.clip((-z+.1)/.45,0,1)
    geometry=np.stack([x,y,z],axis=2)
    cols=np.linspace(0,W-1,321).round().astype(int)
    rows=np.linspace(0,H-1,175).round().astype(int)
    mesh=geometry[rows[:,None],cols].astype(np.float32)
    np.save(D/(part+"-loft.npy"),mesh,allow_pickle=False)
    pixels=np.dstack([color,255*alpha]);pixels=np.uint8(np.rint(np.clip(pixels,0,255)))
    Image.fromarray(pixels[::-1]).save(D/(part+"-atlas.png"))
    print(part,mesh.shape,mesh.min(axis=(0,1)),mesh.max(axis=(0,1)))
if __name__=="__main__":
    for part in ("cloth","beard"):build(part)
