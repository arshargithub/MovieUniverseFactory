"""Fit the covered pose of the reviewed shoulder panel to its actual actor."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.ndimage import maximum_filter, gaussian_filter
from scipy.interpolate import PchipInterpolator
from scipy import sparse
from material_fit import fit, cloth_metric
from panel_checks import crossings
from fit_distance import form_hits
sys.path.insert(0,str(Path('results/sikh554-rider').resolve()))
from fabric import lookup, smooth
from sewn import obstacle

D=Path('results/sikh555-rider')
source=Path('.runtime/factory-native/sikh552-rider-face-turban-c81-templelayers-dress/patch-evidence.json')
proof=json.loads(source.read_text())
p=np.asarray(proof['cloth_controls']['Uncovered']).reshape(78,11,3)
skin=np.asarray(proof['facial_surface'])
old=np.asarray(proof['cloth_controls']['Cover tucked above left ear']).reshape(p.shape)


def form_sections(f):
    xyz=np.asarray(f['vertices'])
    tri=xyz[np.asarray([(face[0],face[k],face[k+1]) for face in f['faces'] for k in range(1,len(face)-1)])]
    profile=np.zeros_like(skin)
    angles=np.arange(176)*2*np.pi/176
    dx,dy=np.sin(angles),-np.cos(angles)
    for j in range(len(profile)):
        z=-3.34+j*.026
        cuts=tri[(tri[:,:,2].min(1)<z)&(tri[:,:,2].max(1)>z)]
        for points in cuts:
            a=points;b=np.roll(points,1,axis=0)
            hit=(a[:,2]<z)!=(b[:,2]<z)
            a=a[hit];b=b[hit]
            if len(a)!=2:continue
            xy=a[:,:2]+((z-a[:,2])/(b[:,2]-a[:,2]))[:,None]*(b[:,:2]-a[:,:2])
            (x,y),(ex,ey)=xy[0],xy[1]-xy[0]
            denom=dx*ey-dy*ex
            with np.errstate(divide='ignore',invalid='ignore'):
                r=(x*ey-y*ex)/denom;u=(x*dy-y*dx)/denom
            profile[j]=np.maximum(profile[j],np.where((u>=0)&(u<=1)&(r>0),r,0))
    return profile


form=form_sections(proof['fitting_form'])
surface=maximum_filter(np.maximum(skin,form),size=(3,3),mode=('nearest','wrap'))
t=np.r_[0,np.linalg.norm(np.diff(p[:,5],axis=0),axis=1).cumsum()]
t/=t[-1]
widths=np.c_[np.zeros(78),np.linalg.norm(np.diff(p,axis=1),axis=2).cumsum(1)]
w=widths/widths[:,-1,None]
root=np.arctan2(p[0,5,0],-p[0,5,1])
knots=[0,.11,.23,.34,.46,.56,.72,.85,1]
ang=PchipInterpolator(knots,[root,-1.68,-1.2,-.78,-.26,.16,.85,1.30,1.63])(t)
top=PchipInterpolator([0,.045,*knots[1:]],[-.49,-.64,-.44,-.17,-.015,.14,.19,.24,.29,.39])(t)
a=ang[:,None]+(.5-w)*.13*np.sin(np.pi*t)[:,None]+(1-w)*.43*smooth((t-.64)/.36)[:,None]
z=top[:,None]-(1-w)*widths[:,-1,None]*.908
r=lookup(surface,z,a)
r=np.maximum(r,.72+.37*np.exp(-(a/.85)**2))
r=gaussian_filter(r,(2.2,1.2))
r=np.maximum(lookup(surface,z,a)+.041,r+.053)
fold=.043*(1+np.sin(2*np.pi*(w*1.75+.63*t[:,None]+.09*np.sin(6*t[:,None]))))
r+=fold*smooth(t/.22)[:,None]
guide=np.stack((r*np.sin(a),-r*np.cos(a),z),axis=2)
atroot=smooth(t/.14)[:,None,None]
guide=guide*atroot+(guide+p[0]-guide[0])*(1-atroot)
guide[0]=p[0]
tip=np.array([1.041,.049,.36])
travel=smooth((t-.80)/.20)[:,None,None]*smooth((w-.73)/.27)[:,:,None]
guide+=travel*(tip-guide[-1,-1])
pins=np.zeros((78,11),bool);pins[0]=True;pins[-1,-1]=True
free=~pins.ravel()
grid=np.arange(p.shape[0]*p.shape[1]).reshape(p.shape[:2])
aa,bb,cc,dd=grid[:-1,:-1],grid[1:,:-1],grid[1:,1:],grid[:-1,1:]
tri=np.concatenate((np.stack((aa,bb,cc),-1).reshape(-1,3),np.stack((aa,cc,dd),-1).reshape(-1,3)))
rr=p.reshape(-1,3)[tri]
areas=np.linalg.norm(np.cross(rr[:,1]-rr[:,0],rr[:,2]-rr[:,0]),axis=1)
def unfolding(q):
    x,y,z=q.T;radius2=x*x+y*y
    alpha=np.arctan2(x,-y)
    alpha=np.where(alpha< -2.7,alpha+2*np.pi,alpha)
    av=alpha[tri];zv=z[tri]
    area=((av[:,1]-av[:,0])*(zv[:,2]-zv[:,0])-(zv[:,1]-zv[:,0])*(av[:,2]-av[:,0]))/areas
    ids=np.flatnonzero(area<.23)
    verts=tri[ids]
    da=(np.roll(zv[ids],-1,axis=1)-np.roll(zv[ids],1,axis=1))/areas[ids,None]
    dz=(np.roll(av[ids],1,axis=1)-np.roll(av[ids],-1,axis=1))/areas[ids,None]
    deriv=np.stack((-da*y[verts]/radius2[verts],da*x[verts]/radius2[verts],dz),axis=2)
    jj=sparse.coo_matrix((deriv.ravel(),(np.repeat(np.arange(len(ids)),9),(verts[:,:,None]*3+np.arange(3)).ravel())),shape=(len(ids),q.size)).tocsr()
    return jj,.23-area[ids]
def contact(q):
    J,v=obstacle(q,surface,.047,free)
    ja,va=unfolding(q)
    return sparse.vstack((J*10,ja)),np.r_[v*10,va]
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--resume');parser.add_argument('--output',default='face-fit-trial')
    args=parser.parse_args()
    start=np.load(D/(args.resume+'.npz'))['q'] if args.resume else guide
    stages=[(65,.21,.052,.032),(72,.13,.015,.022),(75,.067,.004,.011),(75,.028,.0007,.006),(90,.014,.00012,.004),(75,.005,.000015,.003)]
    q=fit(p,guide,pins,contact,stages,start)
    metric=cloth_metric(p,q);print('Metric',metric)
    print('Self crossings',len(crossings(q)[0]),'form rows',form_hits(q,proof['fitting_form']),flush=True)
    print('Corner',q[-3:,-1,:].round(3),'front sides',q[36,[0,10],:].round(3),flush=True)
    np.savez_compressed(D/(args.output+'.npz'),q=q.astype('f'),rest=p.astype('f'))
