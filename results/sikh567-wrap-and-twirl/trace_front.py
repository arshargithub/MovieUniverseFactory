"""Face-registered crown profiles; sample only the outside of the tied crown."""
from pathlib import Path
import sys,json
sys.path.insert(0,'results/sikh565-crown')
from boards import refs,view,board,Image,ImageDraw
import numpy as np
from scipy.ndimage import label,gaussian_filter1d,map_coordinates
D=Path('results/sikh567-wrap-and-twirl')
ORIGIN=np.array([384.,354.])
ANGLES=np.arange(-117.,118.)
R=np.arange(3.,392.,.5)
def silhouette(im,ref):
    a=np.asarray(im,float);r,g,b=a.transpose(2,0,1)
    if ref:
        mask=(b>r+4)&(b>g+1)&(r<126)
        mask[:,:110]=False;mask[:,635:]=False;mask[454:]=False
    else:
        mask=np.linalg.norm(a-a[:,10:11],axis=2)>21
        mask[:,:115]=False;mask[:,615:]=False
        mask[455:]=False
    labels,_=label(mask)
    mask=labels==(np.bincount(labels.ravel())[1:].argmax()+1)
    angle=np.deg2rad(ANGLES);x=ORIGIN[0]+np.sin(angle)[:,None]*R;y=ORIGIN[1]-np.cos(angle)[:,None]*R
    hits=map_coordinates(mask.astype(float),[y,x],order=0,mode='constant')
    return gaussian_filter1d(np.max(hits*R,axis=1),.95)
def coords(rad):
    t=np.deg2rad(ANGLES)
    return np.column_stack((ORIGIN[0]+rad*np.sin(t),ORIGIN[1]-rad*np.cos(t)))
def compare(n,slug):
    ref=refs()[0];candidate=view(n,'front',slug)
    goal=silhouette(ref,True);base=silhouette(candidate,False)
    if n==248 and not (D/'frontal-fit.npz').exists():np.savez(D/'frontal-fit.npz',angles=ANGLES,target=goal,native=base,origin=ORIGIN)
    visible=abs(ANGLES)<=101
    gold='#ffcd66';cyan='#5fffff'
    from temple_curves import profiles
    lower_ref,lower_actual=profiles(ref,True),profiles(candidate,False)
    def draw(im):
        d=ImageDraw.Draw(im)
        for a,c in [(goal,gold),(base,cyan)]:d.line(list(map(tuple,coords(a)[visible])),fill=c,width=2)
        for turns,c in [(lower_ref,gold),(lower_actual,cyan)]:
            for i,path in enumerate(turns):
                part=path[path[:,0]>=337]
                d.line([(x,y) for y,x in part[:,[0,1 if i==0 else 2]]],fill=c,width=2)
        return im
    plate=D/f'front-trace-{n}.jpg'
    board(plate,[('Frontal reference',ref),('Overlay · gold reference / cyan native',draw(Image.blend(ref,candidate,.5))),(f'Native C{n}',candidate)],(90,20,645,545),380)
    lines={}
    for nm,prof in [('reference',goal),('native',base)]:
        x,y=coords(prof)[visible].T;lines[nm]=dict(crest=round(float(y.min()),1),width=round(float(x.max()-x.min()),1),left=round(float(x.min()),1),right=round(float(x.max()),1))
    lines['temple_tips_px']={k:[[round(float(s[-1,1:].mean()),1),round(float(s[-1,0]),1)] for s in pp] for k,pp in [('reference',lower_ref),('native',lower_actual)]}
    lines['upper_arc_degrees']=[-101,101]
    lines['mean_abs_radial_px']=round(float(np.abs(goal-base)[visible].mean()),2)
    (D/f'front-metrics-{n}.json').write_text(json.dumps(lines,indent=2));print(lines)
if __name__=='__main__':compare(int(sys.argv[1]),sys.argv[2])
