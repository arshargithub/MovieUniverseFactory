"""Extract central-mass contours of the actual frontal and lateral beard studies."""
import sys,json
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
from boards import *
from scipy.ndimage import gaussian_filter,median_filter,gaussian_filter1d
from PIL import ImageFont
folder=Path('results/sikh567-wrap-and-twirl')
cycle=287;slug='twirlrelief567'
front_ref=refs()[0];front_img=view(cycle,'front',slug)
turn=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
small=turn.resize((980,round(turn.height*980/turn.width)),Image.Resampling.LANCZOS)
side_ref=small.crop((245,0,489,327)).resize((488,654),Image.Resampling.LANCZOS)
side_img=view(cycle,'profile',slug).crop((145,59,633,713))
def envelope(im,kind,isref):
    a=np.asarray(im,dtype=float);r,g,b=a.transpose(2,0,1)
    mask=(r<88)&(g<79)&(b<79)&(b<r+7)
    ys=np.arange(478,722) if kind=='front' else np.arange(420,651)
    if kind=='front':
        # Exclude free blue cloth and the near-black neck shadow beneath the chin.
        mask[:,:238]=False;mask[:,526:]=False
        if not isref:
            y,x=np.indices(mask.shape)
            lo=np.interp(y.ravel(),[473,520,550,580,612,640,660,678,703],[260,246,250,256,265,281,295,304,322]).reshape(y.shape)
            mask[x<lo]=False
    else:
        mask[:,:13]=False;mask[:,252:]=False
    mass=gaussian_filter(mask.astype(float),1.45)>.49
    edges=[]
    for y in ys:
        x=np.flatnonzero(mass[y])
        edges.append([x.min(),x.max()] if len(x)>=3 else [np.nan,np.nan])
    edge=np.array(edges)
    good=np.isfinite(edge[:,0]);last=np.where(good)[0][-1]
    ys=ys[:last+1];edge=edge[:last+1]
    for j in (0,1):
        edge[:,j]=np.interp(ys,ys[np.isfinite(edge[:,j])],edge[np.isfinite(edge[:,j]),j])
        edge[:,j]=gaussian_filter1d(median_filter(edge[:,j],size=5),1.8)
    return np.column_stack((ys,edge))
data={};pairs=[]
for kind,images in [('front',(front_ref,front_img)),('side',(side_ref,side_img))]:
    for isref,im in zip((True,False),images):
        key=kind+('_source' if isref else '_native');e=envelope(im,kind,isref);data[key]=e
        pic=im.copy();d=ImageDraw.Draw(pic)
        for col in (1,2):d.line([(x,y) for y,x in e[:,[0,col]]],fill='#00dcad',width=1)
        pairs.append(pic.crop((175,392,578,750)) if kind=='front' else pic.crop((0,330,280,653)).resize((316,358)))
        print(key,e[::30].round().astype(int).tolist(),e[-1].round().tolist())
canvas=Image.new('RGB',(sum(a.width for a in pairs),358));x=0
for im in pairs:canvas.paste(im,(x,0));x+=im.width
canvas.save(folder/'dual-chin-contours.jpg',quality=95)
np.savez_compressed(folder/'dual-chin-contours.npz',**data)
