"""Separate silhouette, painted colour and studio lighting on the actual saved geometry."""
from fit_controls import *
from ctypes import CDLL,c_void_p
from PIL import ImageOps
s=174.82
num,slug=(int(sys.argv[1]),sys.argv[2]) if len(sys.argv)>2 else (267,'affine567')
root=next(Path('.runtime/factory-native').glob(f'*c{num}-{slug}-dress'))
v=np.load(sys.argv[4] if len(sys.argv)>4 else root/'worn-surface.npz')['grid'].astype(float);nr,nc=v.shape[:2]
skinread=np.load(next(Path('.runtime/factory-native').glob('*261-fitread567-dress/fit-readback.npz')))
rr,cc=np.mgrid[:nr-1,:nc];a=rr*nc+cc;b=rr*nc+(cc+1)%nc;a=a.ravel();b=b.ravel()
tri=np.stack([np.column_stack([a,b,b+nc]),np.column_stack([a,b+nc,a+nc])],axis=1).reshape(-1,3).astype('i')
routine=CDLL('/private/tmp/mf567-fit.dylib').project;ptr=lambda a:a.ctypes.data_as(c_void_p)
T=Image.open(sys.argv[3] if len(sys.argv)>3 else root/'angular-cotton.png' if num==267 else D/'visible-warp.png').convert('RGB');W,H=T.size;atlas=np.asarray(T)
def draw(k):
 cam=np.array(json.loads(next(Path('.runtime/factory-native').glob(f'*c266-radial567-{k}/frames.json')).read_text())['frames'][0]['camera_matrix'])
 def screen(p):
    q=(p-cam[:3,3])@cam[:3,:3]*s;q[:,0]+=384;q[:,1]=384-q[:,1];return np.ascontiguousarray(q)
 z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i');skin=screen(skinread['skin']);faces=skinread['faces'].astype('i')
 routine(ptr(skin),ptr(faces),len(faces),-2,ptr(z),ptr(ids),768,768)
 surf=screen(v.reshape(-1,3));routine(ptr(surf),ptr(tri),len(tri),0,ptr(z),ptr(ids),768,768)
 rr,cc=np.nonzero(ids>=0);fid=ids[rr,cc];t=tri[fid];p=surf[t];a=p[:,1,:2]-p[:,0,:2];b=p[:,2,:2]-p[:,0,:2];xy=np.column_stack([cc+.5,rr+.5])-p[:,0,:2]
 det=a[:,0]*b[:,1]-a[:,1]*b[:,0];u=(xy[:,0]*b[:,1]-xy[:,1]*b[:,0])/det;w=(a[:,0]*xy[:,1]-a[:,1]*xy[:,0])/det
 frac=np.column_stack([1-u-w,u,w]);spring=t%nc;spring=np.where((spring.max(axis=1)>nc-2)[:,None]&(spring<2),spring+nc,spring)
 tx=np.clip(((spring*frac).sum(axis=1)/nc*.8*W).astype(int),0,W-1);ty=np.clip(((1-((t//nc)*frac).sum(axis=1)/(nr-1))*H).astype(int),0,H-1)
 art=np.full((768,768,3),117,'uint8');art[rr,cc]=atlas[ty,tx]
 x=v.reshape(-1,3)[t];n=np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]);n/=np.maximum(1e-10,np.linalg.norm(n,axis=1,keepdims=True));light=abs(n@np.array([-.3,-.6,.7]));neutral=art.copy();neutral[rr,cc]=(85+110*light[:,None]).astype('uint8')
 return Image.fromarray(art),Image.fromarray(neutral)
if __name__=='__main__':
 for k in ['front','left','right','rear']:
    a,g=draw(k);tiles=[('Base pigment',a),('Geometry',g)]
    try:tiles.append(('Native',view(num,k,slug)))
    except FileNotFoundError:pass
    board(D/f'{Path(sys.argv[4]).stem if len(sys.argv)>4 else "pigment-vs-geometry"}-{num}-{k}.jpg',tiles,(112,30,640,499),320)
