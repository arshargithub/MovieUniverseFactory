from trace_front import *
from PIL import ImageOps
art=[refs()[0],refs()[1],ImageOps.mirror(refs()[1])]
cur=[view(256,k,'back567') for k in ['front','left','right']]
def outline(im,kind,ref):
    a=np.array(im,float);r,g,b=a.transpose(2,0,1);yy,xx=np.mgrid[:768,:768]
    if ref and kind:
        # A manually traced guide excludes the blue sky of the original portrait.
        levels=np.array([278,300,320,340,360,385,405,427,445,462,470,480])
        lo=np.array([155,151,147,147,155,167,174,185,204,219,231,240]);hi=np.array([556,557,552,549,541,529,513,492,465,436,416,392])
        if kind==2:lo,hi=767-hi,767-lo
        return levels,lo,hi
    mask=(b>r+3)&(b>g+1)&(r<140)
    if not ref:mask&=(np.linalg.norm(a-a[:,10:11],axis=2)>17)
    mask&=(xx>107)&(xx<600)&(yy<480);labs,_=label(mask);mask=labs==(np.bincount(labs.ravel())[1:].argmax()+1)
    # Left and right silhouettes sometimes end at different heights. Local tracking
    # discards arbitrary jumps from one side of the face to the opposite side.
    levels=[];lo=[];hi=[]
    for y in np.arange(278,476):
        inds=np.flatnonzero(mask[y])
        if len(inds)<3:continue
        levels.append(y);lo.append(inds.min());hi.append(inds.max())
    return np.array(levels),np.array(lo),np.array(hi)
for k in range(3):
    for im,ref in [(art[k],True),(cur[k],False)]:
        a,l,r=outline(im,k,ref);print(k,ref,[(y,round(np.interp(y,a,l)),round(np.interp(y,a,r))) for y in [300,330,360,380,400,420,440,455,470]])
for k in range(3):
    tiles=[]
    for name,im in [('Reference',art[k]),('C256',cur[k])]:
        im=im.copy();ink=ImageDraw.Draw(im)
        for y in range(270,500,20):ink.line((100,y,610,y),fill='#68707c',width=1);ink.text((105,y-11),str(y))
        for x in range(130,600,25):ink.line((x,270,x,510),fill='#68707c');ink.text((x,503),str(x))
        tiles.append((name,im))
    board('/private/tmp/margin-'+str(k)+'.jpg',tiles,(100,235,617,526),500)
