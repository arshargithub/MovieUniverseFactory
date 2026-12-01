from trace import *
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt,gaussian_filter1d, map_coordinates
p=np.array(refs()[1],float)
xs,ys=outline()
outer=[(534,160),(546,198),(552,242),(554,270),(551,293),(540,322),(520,367),(520,325),(502,282),(481,245),(465,223),(431,251),(401,282),(369,315),(330,351),(296,390),(269,420),(249,449),(243,473),(242,482),(225,469),(203,445),(185,427),(172,402),(155,362),(146,337),(146,317),(156,277),(161,247),(175,228)]
canvas=Image.new('L',(768,768));ImageDraw.Draw(canvas).polygon(list(zip(xs.tolist(),ys.tolist()))+outer,fill=255)
keep=np.array(canvas)>0
r,g,b=p.transpose(2,0,1)
# Sample only dark blue cloth or its near-black shadow, a safe distance inside its outline.
safe=(distance_transform_edt(keep)>3.4)&(((b>r*1.22+2)&(b>g*1.06+2)&(r<74)&(g<85))|((r<16)&(g<17)&(b>=r)))
idx=distance_transform_edt(~safe,return_distances=False,return_indices=True)
donor=p[idx[0],idx[1]].astype('uint8')
# The folds along the loose end use the cloth from its actual shoulderward path in the art.
yy=[493,510,530,550,570,590,610,627,642,663,682]
left=[254,234,213,197,180,172,166,165,165,147,133];right=[270,270,270,270,260,243,227,216,216,201,192]
t,u=np.mgrid[:512,:256];sy=500+t/511*175
lo=np.interp(sy,yy,left);hi=np.interp(sy,yy,right);sx=lo+(hi-lo)*(.05+.88*u/255)
strip=np.dstack([map_coordinates(ch,[sy,sx],order=1,mode='nearest') for ch in p.transpose(2,0,1)])
stripkeep=(strip[:,:,2]>=strip[:,:,0]*1.09)&(strip[:,:,0]<53)&(strip[:,:,1]<61)
ii=distance_transform_edt(~stripkeep,return_distances=False,return_indices=True)
strip=strip[ii[0],ii[1]].astype('uint8')
nat=np.array(view(236,'front','outline565'),float);dist=np.linalg.norm(nat-nat[:,10:11],axis=2)>22
l=gaussian_filter1d(dist.argmax(axis=1).astype(float),3)
rr=767-gaussian_filter1d(dist[:,::-1].argmax(axis=1).astype(float),3)
np.savez_compressed(d/'indigo-guide.npz',donor=donor,strip=strip,front_l=l,front_r=rr)
