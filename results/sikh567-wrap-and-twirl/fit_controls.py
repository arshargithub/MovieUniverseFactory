from trace_front import *
from PIL import ImageOps
from scipy.ndimage import binary_fill_holes, binary_closing
from skimage.draw import polygon
Y,X=np.mgrid[:768,:768]
def blue(im):
    r,g,b=np.asarray(im,float).transpose(2,0,1)
    return (b>r+3)&(b>g+1)&(r<146)
def main(mask):
    labs,_=label(mask);return binary_fill_holes(labs==np.bincount(labs.ravel())[1:].argmax()+1)
def poly(coords):
    xx,yy=np.array(coords).T;m=np.zeros((768,768),bool);r,c=polygon(yy,xx,shape=m.shape);m[r,c]=True;return m
def control():
    front,hero=refs()
    f=main(blue(front)&(X>128)&(X<579)&(Y<462))
    f|=poly([(266,270),(374,181),(405,189),(475,268),(425,267),(382,268),(325,269)])
    # Trace the original hero down the outside AND back along the skin boundary.
    outer=[(417,94),(443,91),(466,97),(484,104),(500,118),(520,137),(537,168),(546,196),(552,222),(556,250),(556,281),(550,309),(541,337),(529,364),(514,392),(506,394),(507,375),(504,354),(499,337),(488,318)]
    brow=[(476,298),(451,283),(418,280),(386,283),(355,310),(331,337),(306,365),(289,390),(272,413),(267,432),(267,453),(263,475),(261,493)]
    back=[(249,489),(242,480),(230,477),(220,468),(204,461),(191,448),(178,432),(176,409),(166,397),(159,379),(151,368),(147,346),(147,327),(150,305),(149,281),(157,257),(166,231),(183,204),(204,184),(229,164),(257,143),(287,126),(322,112),(363,100),(392,97)]
    seed=np.array(outer+brow+back,float)
    # Registration preserves the source contact lines. Only the upper height
    # transitions to the now-governing frontal height.
    y=seed[:,1];seed[:,1]=np.where(y<300,300+(y-300)*(246/206),y)
    l=poly(seed)
    p=np.array(Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB'))[:,1086:1629]
    m=main(blue(p));yy,xx=np.nonzero(m);scale=404/(xx.max()-xx.min())
    rr=map_coordinates(m.astype(float),[(Y-55)/scale+yy.min(),(X-413)/scale+(xx.max()+xx.min())/2],order=0)>0
    # Mirror only for the broad character of the opposite flank. The actual
    # wearer is asymmetric; the original image and front/back constrain the solve.
    right=np.flip(l,axis=1);right=np.roll(right,-10,axis=1)
    return f,l,right,rr
