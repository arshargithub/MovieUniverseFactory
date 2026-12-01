"""Fit shared garment control points to the observable projected contours."""
from fit_controls import *
from scipy import sparse
from scipy.sparse.linalg import lsqr
from scipy.ndimage import binary_erosion,distance_transform_edt,gaussian_filter
from scipy.spatial import cKDTree
import ctypes
D=Path('results/sikh567-wrap-and-twirl')
native=Path('.runtime/factory-native/sikh552-rider-face-turban-c261-fitread567-dress')
d=np.load(native/'fit-readback.npz');skin=d['skin'].astype(float);faces=d['faces'].astype('i')
raw_grid=d['grid'][:,:320].astype(float);base=raw_grid.copy()
for i in range(1,174):
    middle=(base[i-1]+base[i+1])/2
    err=np.linalg.norm(base[i]-middle,axis=1)
    bad=(err>.12)&(np.linalg.norm(base[i-1]-base[i+1],axis=1)<.16)
    base[i,bad]=middle[bad]
grid=base.copy();H,W=grid.shape[:2];s=768/(3.82*1.15)
controls=control();
# Suppress tiny holes in the source pigment mask around genuine folded edges.
from scipy.ndimage import binary_closing
controls=tuple(binary_fill_holes(binary_closing(v,iterations=3)) for v in controls)
views=['front','left','right','rear']
cameras=[np.array(json.loads((Path(f'.runtime/factory-native/sikh552-rider-face-turban-c260-outerturn567-{k}')/'frames.json').read_text())['frames'][0]['camera_matrix']) for k in views]
routine=ctypes.CDLL('/private/tmp/mf567-fit.dylib').project
ptr=lambda a:a.ctypes.data_as(ctypes.c_void_p)
r,c=np.mgrid[:H-1,:W];a=(r*W+c).ravel();b=(r*W+(c+1)%W).ravel()
tris=np.stack((np.column_stack((a,b,b+W)),np.column_stack((a,b+W,a+W))),axis=1).reshape(-1,3).astype('i')
cap=np.column_stack(((H-1)*W+np.arange(W),(H-1)*W+(np.arange(W)+1)%W,np.full(W,H*W))).astype('i')
tri=np.concatenate([tris,cap])
def screen(x,m):
    q=(x-m[:3,3])@m[:3,:3]*s;q[:,0]+=384;q[:,1]=384-q[:,1];return np.ascontiguousarray(q)
def draw(x,tt,z,ids,offset):
    routine(ptr(x),ptr(tt),len(tt),offset,ptr(z),ptr(ids),768,768)
layers=[]
for m in cameras:
    z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i');draw(screen(skin,m),faces,z,ids,-2);layers.append((z,ids))
def render(grid,j):
    p=np.vstack([grid.reshape(-1,3),grid[-1].mean(axis=0)]);z,ids=[v.copy() for v in layers[j]];draw(screen(p,cameras[j]),tri,z,ids,0)
    return ids
nr,nc=15,40;count=nr*nc
def weights(row,col):
    rr=np.minimum(row/(H-1)*(nr-1),nr-1.00001);cc=(col*nc/W)%nc
    i=rr.astype(int);j=cc.astype(int);u=rr-i;v=cc-j
    return np.array([i*nc+j,i*nc+(j+1)%nc,(i+1)*nc+j,(i+1)*nc+(j+1)%nc]).T,np.array([(1-u)*(1-v),(1-u)*v,u*(1-v),u*v]).T
gr,gc=np.mgrid[:H,:W];allidx,allw=weights(gr.ravel(),gc.ravel())
# Membrane regularisation couples neighbouring image constraints around the seam.
L=[];RR=[];CC=[]
for i in range(nr):
 for j in range(nc):
    own=i*nc+j
    for link,scale in [(i*nc+(j+1)%nc,.68),((i+1)*nc+j,.86)]:
        if link>=count:continue
        for dim in range(3):
            row=len(L)//2;L.extend([scale,-scale]);RR.extend([row,row]);CC.extend([3*own+dim,3*link+dim])
reg=sparse.coo_matrix((L,(RR,CC)),shape=(max(RR)+1,3*count)).tocsr()
I=sparse.eye(3*count)*.16
def boundary(mask):
    return mask & ~binary_erosion(mask)
def pairs(ids,ref,j):
    m=binary_fill_holes(ids>=0);edge=boundary(m)
    # Native visible triangle IDs are needed even around subpixel holes.
    ry,rx=np.nonzero(boundary(ref));cy,cx=np.nonzero(edge&(ids>=0))
    pr=np.column_stack((rx,ry));pc=np.column_stack((cx,cy))
    td=cKDTree(pr);cd=cKDTree(pc)
    _,a=td.query(pc);_,b=cd.query(pr)
    cur=np.vstack((pc[::3],pc[b[::3]]));goal=np.vstack((pr[a[::3]],pr[::3]))
    x,y=cur.T;fid=ids[y,x];f=np.minimum(fid//2,(H-2)*W+W-1);row=f//W;col=f%W
    if j==0:w=np.where(y<285,.73,1.55)*np.where(((abs(x-384)<100)&(y<337)),.18,1)
    elif j==1:w=np.where(x<310,1.78,.54)*np.where((y<200)&(x<315),.80,1)
    elif j==2:w=np.where((y>240)&((x<250)|(x>495)),.16,.005)
    else:w=np.where(y>310,.93,.28)
    shift=goal-cur;dist=np.linalg.norm(shift,axis=1)
    return row,col,shift,w,dist
def silhouette_metrics(gg):
    return [round(float(np.average(v[-1],weights=v[-2])),2) for j in range(4) for v in [pairs(render(gg,j),controls[j],j)]]
path=[];best=grid.copy();start=silhouette_metrics(grid);bestscore=sum(np.array(start)*[1.5,1.25,.12,.9])
angle=np.abs(np.arctan2(base[:,:,0],-(base[:,:,1]+.08)))
height=384-s*(.999861*(base[:,:,2]-.06)+.01666*(base[:,:,1]+.1712))
def ease(v):
 t=np.clip(v,0,1);return t*t*(3-2*t)
for step in range(15):
    blocks=[];rhs=[]
    for j,(m,ref) in enumerate(zip(cameras,controls)):
        ids=render(grid,j);r,c,delta,w,dist=pairs(ids,ref,j)
        ix,ws=weights(r+.5,c+.5)
        screen_basis=m[:3,:2].T.copy();screen_basis[1]*=-1
        for k in range(2):
            a=ws[:,:,None]*screen_basis[k][None,None,:]*w[:,None,None]
            cols=3*ix[:,:,None]+np.arange(3)
            mat=sparse.coo_matrix((a.ravel(),(np.repeat(np.arange(len(ix)),12),cols.ravel())),shape=(len(ix),3*count)).tocsr()
            blocks.append(mat);rhs.append(np.clip(delta[:,k],-12,12)*w/s)
    matrix=sparse.vstack([*blocks,reg,I]);b=np.concatenate([*rhs,np.zeros(reg.shape[0]+I.shape[0])])
    u=lsqr(matrix,b,atol=2e-5,btol=2e-5,iter_lim=180)[0].reshape(-1,3)
    delta=(u[allidx]*allw[:,:,None]).sum(axis=1).reshape(H,W,3)
    delta=gaussian_filter(delta,(1.35,2.15,0),mode=('nearest','wrap','nearest'))
    grid+=.72*delta
    # Distribute corrections over the neighbouring course. Prevent grazing-ray
    # correspondence from creating a sharp spike away from the positive outline.
    deformation=grid-base;deformation=gaussian_filter(deformation,(2.0,2.8,0),mode=('nearest','wrap','nearest'))
    lengths=np.linalg.norm(deformation,axis=2);deformation*=np.minimum(1,.34/np.maximum(lengths,.001))[:,:,None]
    # Fully preserve the worn forehead seam. Do not let the lower rim of the
    # opposite inferred guide change the established brow position.
    brow=(1-ease((angle-.52)/.35))*ease((height-155)/55)*(1-ease((height-318)/40))
    deformation*=1-brow[:,:,None]
    protect=(1-ease((height-240)/69))*.83
    deformation[:,:,0]*=1-protect;deformation[:,:,2]*=1-protect
    grid=base+deformation
    metrics=silhouette_metrics(grid);score=sum(np.array(metrics)*[1.5,1.25,.12,.9]);path.append(metrics)
    if score<bestscore:bestscore=score;best=grid.copy()
    print(step,metrics,flush=True)
out=D/'registered-shell.npz';np.savez_compressed(out,delta=(best-raw_grid).astype('f'))
(D/'fit-trajectory.json').write_text(json.dumps(dict(order=views,initial=start,iterations=path,best=silhouette_metrics(best),actual_native=False),indent=2))
for j,k in enumerate(views):
    image=Image.new('RGB',(768,768),'#293039');arr=np.array(image)
    for m,c in [(controls[j],[255,204,50]),(render(base,j)>=0,[255,101,108]),(render(best,j)>=0,[79,251,219])]:
        edge=boundary(binary_fill_holes(m));arr[edge]=c
    Image.fromarray(arr).crop((80,20,678,545)).save(D/f'fit-{k}.png')
