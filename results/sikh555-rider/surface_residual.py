"""Estimate a single rest-space colour correction against both original fitting photographs."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image
folder=Path('.runtime/factory-native')
samples=folder/'sikh552-rider-face-turban-c133-pair133-dress'
source=json.loads((samples/'patch-evidence.json').read_text())['paired_nasal_support']
views=json.loads((samples/'snapshot.json').read_text())['Sikh rider head']['views']
def read(p):return np.asarray(Image.open(p).convert('RGB').resize((768,768),Image.Resampling.LANCZOS),float)/255
def ease(t):
    t=np.clip(t,0,1);return t*t*(3-2*t)
def sculpt(p):
    x,y,z=p.T
    wing=np.exp(-1.35*(((abs(x)-.132)/.060)**2+((y+1.130)/.073)**2+((z+.078)/.050)**2))
    central=np.exp(-1.20*((x/.094)**2+((y+1.232)/.125)**2+((z+.078)/.052)**2))
    delta=np.stack((np.tanh(x/.023)*(.015*central-.004*wing),-.022*central+.012*wing,.030*wing+.006*central),axis=1)
    delta[np.linalg.norm(delta,axis=1)<.00008]=0.
    return p+delta
def project(p,v):
    m=np.array(v['camera_world']);cam=(p-m[:3,3])@m[:3,:3]
    f=-768*v['focal_mm']/(36*cam[:,2])
    return 384+f*cam[:,0],384-f*cam[:,1]
def build(slug,cycle,dest):
    origin=np.array([-.35,-1.42,-.195]);step=.0065; shape=(110,73,63)
    num=np.zeros(shape);den=np.zeros(shape)
    lum=np.array([.2126,.7152,.0722])
    for view in views:
        key=view['source'];name=key[4:-4]
        ref=read(Path('.runtime/art-direction/sikh552-head/guides')/key)
        now=read(folder/f'sikh552-rider-face-turban-c{cycle}-{slug}-source-{name}-bare/frame.png')
        src=source[key];p=sculpt(np.asarray(src['xyz'],float).reshape(-1,3));norm=np.asarray(src['normals']).reshape(-1,3)
        x,y=project(p,view)
        def at(im):return map_coordinates(im,(y-.5,x-.5),order=1,mode='nearest')
        # Adapt the photographic lighting using the adjoining upper cheeks.
        # A single grade keeps the shadows and midtones in their relationship.
        a=(slice(304,347),slice(283,315)) if name=='oblique' else (slice(306,344),slice(325,342))
        target_luma=ref@lum;current_luma=now@lum
        scale=np.clip(np.median((current_luma[a]+.035)/(target_luma[a]+.035)),.92,1.26)
        target=at(gaussian_filter(target_luma,.65))*scale
        current=at(gaussian_filter(current_luma,.65))
        residual=2.85*np.log((target+.022)/(current+.022))
        residual=np.clip(residual,-1.75,1.35)
        direction=np.array(view['camera_world'])[:3,3]-p
        direction/=np.linalg.norm(direction,axis=1)[:,None]
        w=.2+.8*ease((norm*direction).sum(1)/.57)
        # All points come from the actually visible native surface. Smoothly
        # attenuate differences in cheeks and the tissue outside the nose.
        u,v=project(p,views[0])
        w*=ease((1.18-np.hypot((u-392)/55,(v-368)/29))/.30)
        idx=np.rint((p-origin)/step).astype(int)
        good=((idx>=0)&(idx<shape)).all(1)&np.isfinite(residual)
        inds=tuple(idx[good].T)
        np.add.at(num,inds,w[good]*residual[good]);np.add.at(den,inds,w[good])
    sn=gaussian_filter(num,1.45);sd=gaussian_filter(den,1.45)
    values=sn/np.maximum(sd,.00001)*ease(sd/.030)
    np.savez_compressed(dest,lower=origin,step=step,log_gain=np.int16(np.clip(values,-2,2)*13000))
if __name__=='__main__':
    build(sys.argv[1],int(sys.argv[2]),sys.argv[3])
