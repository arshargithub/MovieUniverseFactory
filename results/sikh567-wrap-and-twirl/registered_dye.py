from trace_front import *
from scipy.ndimage import gaussian_filter
d=np.load(next(Path('.runtime/factory-native').glob('*fitread567-dress/fit-readback.npz')))
g=d['grid'][:,:320]+np.load(D/'registered-shell.npz')['delta'];g=np.concatenate([g,g[:,:1]],axis=1)
a=np.array(Image.open(D/'hanging-cotton.png').convert('RGB'));H,W=a.shape[:2];M=4*W//5
dye=np.load(D/'dyes.npz');front=dye['front'].astype(float);hero=dye['hero'].astype(float)
back=np.load(D/'rear-dye.npz');rear=back['art'].astype(float)
def ease(v):t=np.clip(v,0,1);return t*t*(3-2*t)
def sample(q,x,y):return np.stack([map_coordinates(q[:,:,j],[y,x],order=1,mode='nearest') for j in range(3)],axis=-1)
for i in range(0,H,48):
 v,u=np.mgrid[i:min(i+48,H),:M];x,y,z=sample(g,u/(M-1)*320,(1-v/(H-1))*174).transpose(2,0,1);s=174.82
 theta=np.abs(np.arctan2(x,-(y+.08)))
 px=384+s*(x+.000445);py=384-s*(.999861*(z-.06)+.01666*(y+.1712))
 f=sample(front,px,py)
 hx=384+s*(.848048*(-np.abs(x)+.000445)-.529919*(y+.1712));hy=py+41*np.clip((300-py)/246,0,1)
 side=sample(hero,hx,hy);w=ease((theta-.45)/.34)[:,:,None]
 # Assign the interior of each turn to its corresponding source. Its colour
 # and creases must stay attached as the head rotates.
 s1=(1-w)*f*.75+w*side*.83
 bx=384-s*(x+.000445);by=384-s*(.999861*(z-.06)-.01666*(y+.1712));ny=back['ny'];sy=back['sy']
 sypos=np.interp(by,[ny[0],ny[-1]],[sy[0],sy[-1]])
 l=np.interp(by,ny,back['nl']);r=np.interp(by,ny,back['nr'])
 t=np.clip((bx-l)/np.maximum(3,r-l),.01,.99);sx=np.interp(sypos,sy,back['sl'])*(1-t)+np.interp(sypos,sy,back['sr'])*t
 w=ease((theta-1.56)/.49)[:,:,None];s2=(1-w)*s1+w*.79*sample(rear,sx,sypos)
 old=a[i:i+len(v),:M].astype(float);indigo=ease((old[:,:,2]-old[:,:,0]+3)/13)[:,:,None]
 a[i:i+len(v),:M]=np.round(old+(s2+.8-old)*indigo).clip(0,255)
Image.fromarray(a).save(D/'registered-cotton.png')
