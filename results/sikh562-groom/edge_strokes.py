"""Trace the actual narrow, curling, free strokes in the two positive beard outlines."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as blur, grey_closing, distance_transform_edt as dist
from skimage.morphology import skeletonize, disk
from mouth import REF,M,B,warp
D=Path(__file__).resolve().parent
rng=np.random.default_rng(217562)
front=warp(REF,M,B);side=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('RGB').crop((0,0,488,654))
poly_front=[(235,440),(229,465),(231,495),(234,525),(242,555),(250,585),(259,600),(269,615),(280,630),(292,645),(306,660),(326,675),(347,684),(370,690),(386,692),(414,685),(444,675),(459,660),(473,645),(484,630),(492,615),(497,600),(499,585),(503,570),(509,555),(508,540),(506,525),(506,510),(507,480),(500,461),(498,440)]
poly_side=[(64,407),(54,427),(42,461),(41,485),(40,519),(40,551),(45,576),(54,595),(66,607),(80,613),(95,611),(110,604),(127,599),(145,590),(162,575),(180,555),(196,531),(215,501),(237,454),(239,408)]
def trace(pic,poly,side):
    a=np.array(pic.convert('L'),float)
    mask=Image.new('L',pic.size);ImageDraw.Draw(mask).polygon(poly,fill=255)
    inside=np.array(mask)>0;signed=dist(inside)-dist(~inside)
    y,x=np.indices(a.shape)
    band=(signed>-15)&(signed<31)&(y>(434 if side else 458))
    if side==1:band&=(x<212)
    if side==2:band&=(y<635)&((x<406)|(x>507))
    contrast=np.maximum(blur(a,1.4)-blur(a,.38),.61*(grey_closing(a,footprint=disk(3))-a))
    binary=band&(contrast>np.maximum(2.4,.065*(a+14)))&(a<128)
    sk=skeletonize(binary);pixels=set(zip(*np.nonzero(sk)));seen=set();results=[]
    def adj(p):
        return [(p[0]+y,p[1]+x) for y in (-1,0,1) for x in (-1,0,1) if (x or y) and (p[0]+y,p[1]+x) in pixels]
    def walk(p,q,done):
        path=[p,q];heading=np.array(q)-p
        for _ in range(58):
            near=[v for v in adj(q) if v not in done and v not in path]
            if not near:break
            dirs=np.asarray(near)-q
            score=dirs@heading/np.maximum(.1,np.linalg.norm(dirs,axis=1)*np.linalg.norm(heading))
            score+=np.array([min(15,contrast[v])*.006 for v in near])
            i=score.argmax()
            if score[i]<-.10:break
            old=q;q=near[i];path.append(q)
            heading=.48*heading+.52*(np.array(q)-old)
        return path
    # Prefer a real endpoint furthest from the dense body. At intersections
    # continue along the tangent, then use the counterpart branch if needed.
    ordered=sorted(pixels,key=lambda p:(len(adj(p))>1,signed[p]))
    for p in ordered:
        if p in seen or signed[p]>10:continue
        nb=[v for v in adj(p) if v not in seen]
        if not nb:continue
        path=walk(p,nb[0],seen)
        if len(nb)>1:
            rest=[v for v in nb[1:] if v not in path]
            if rest:path=walk(p,rest[0],set(path[1:])|seen)[:0:-1]+path
        if len(path)<7:continue
        d=np.array([signed[q] for q in path])
        if d.min()>5 or d.max()<-3:continue
        if d[:3].mean()<d[-3:].mean():path=path[::-1];d=d[::-1]
        yp,xp=np.array(path).T
        coords=np.stack([xp,yp],axis=1).astype(float)
        # Short occlusions at the dark body can truncate the photographed
        # centreline. Extend its root a few pixels inside its own silhouette.
        if d[0]<8:
            py,px=path[0];grad=np.array([signed[py,px+1]-signed[py,px-1],signed[py+1,px]-signed[py-1,px]])
            grad/=max(np.linalg.norm(grad),.2)
            start=coords[0]+grad*np.clip(10-d[0],0,16)
            coords=np.vstack([start,coords])
        if np.linalg.norm(coords[-1]-coords[0])<5 and d.max()<6:continue
        seen.update(path)
        length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(coords,axis=0),axis=1))]
        k=np.linspace(0,length[-1],26)
        pts=np.stack([np.interp(k,length,coords[:,i]) for i in (0,1)],axis=1)
        pts[1:-1]=.20*pts[:-2]+.6*pts[1:-1]+.2*pts[2:]
        tone=np.percentile(a[yp,xp],30)
        results.append((pts,[side,tone,np.clip(float(np.median(contrast[yp,xp]))/12,.6,1.65),float(d[-1])]))
    return results
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import similarity
src=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
m,b=similarity(np.array([(221,185),(269,185),(261,216),(250,248)])*1024/453,[(416,335),(505,334),(478,400),(465,452)])
oblique=warp(src,m,b)
poly_oblique=[(290,445),(287,474),(289,500),(297,520),(305,540),(316,560),(329,580),(341,600),(359,620),(378,640),(398,656),(430,671),(478,671),(493,663),(513,651),(529,624),(537,600),(546,578),(547,556),(544,531),(534,507),(524,480),(519,451)]
records=trace(front,poly_front,0)+trace(side,poly_side,1)+trace(oblique,poly_oblique,2)
paths=np.array([r[0] for r in records],'f');opts=np.array([r[1] for r in records],'f')
np.savez_compressed(D/'traced-free-strokes.npz',paths=paths,opts=opts)
proof=Image.new('RGB',(1030,314))
for k,(im,region) in enumerate([(front,(215,410,545,704)),(side,(10,334,260,628)),(oblique,(249,410,585,704))]):
    p=im.copy();draw=ImageDraw.Draw(p)
    for coords,op in records:
        if op[0]==k:draw.line([tuple(x) for x in coords],fill=(47,189,157),width=1)
    proof.paste(p.crop(region),(k*345,8))
proof.save(D/'reference-free-strokes.jpg',quality=95)
print([(int(k),int(sum(opts[:,0]==k))) for k in (0,1,2)])
