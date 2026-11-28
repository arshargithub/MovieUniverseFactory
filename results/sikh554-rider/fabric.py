"""Tailor the panel in material space and settle it against measured actor surfaces."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares, minimize
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy import sparse
from scipy.sparse.linalg import spsolve
D=Path('results/sikh554-rider')
record=json.loads(Path('.runtime/factory-native/sikh552-rider-face-turban-c31-survey-dress/patch-evidence.json').read_text())
body=np.asarray(record['collider_surface']);hair=np.asarray(record['facial_surface'])
old=np.array(json.loads(Path('.runtime/factory-native/sikh552-rider-face-turban-c27-cascade-dress/patch-evidence.json').read_text())['cloth_controls']['Cover tucked above left ear']).reshape(78,11,3)
g=np.arange(858).reshape(78,11)
i=np.concatenate([g[:-1].flatten(),g[:,:-1].flatten(),g[:-1,:-1].flatten(),g[:-1,1:].flatten()])
j=np.concatenate([g[1:].flatten(),g[:,1:].flatten(),g[1:,1:].flatten(),g[1:,:-1].flatten()])
I=np.arange(len(i));A=sparse.coo_matrix((np.r_[-np.ones_like(i),np.ones_like(j)],(np.r_[I,I],np.r_[i,j])),shape=(len(i),858)).tocsr()
def smooth(t):return np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def lookup(field,z,a):
    ai=(a*176/(2*np.pi))%176;zi=np.clip((z+3.34)/.026,0,len(field)-1.00001)
    jj=ai.astype(int);ii=zi.astype(int);u=ai-jj;v=zi-ii
    return (1-v)*(field[ii,jj]*(1-u)+field[ii,(jj+1)%176]*u)+v*(field[ii+1,jj]*(1-u)+field[ii+1,(jj+1)%176]*u)
def project(p,field,margin):
    v=p.copy();x,y,z=v.T;r=np.maximum(.0001,np.hypot(x,y));a=np.arctan2(x,-y)
    surface=lookup(field,z,a);d=surface+margin-r
    v[:,0]+=np.maximum(0,d)*x/r;v[:,1]+=np.maximum(0,d)*y/r
    return v
def design_cover():
    # Fit a smooth top and bottom edge. Transverse pleats run from tuck to tuck.
    t=np.linspace(0,1,78);u=np.linspace(-.5,.5,11)
    wave=np.sin(np.pi*t)**.75
    mids=gaussian_filter1d(old.mean(1),3.,axis=0,mode='nearest')
    w=gaussian_filter1d(old[:,-1,2]-old[:,0,2],2.8,mode='nearest')+.23*wave
    z=mids[:,2,None]+w[:,None]*u[None,:]-.125*wave[:,None]
    a=np.arctan2(mids[:,0],-mids[:,1])
    r=lookup(np.maximum(hair,body),z,a[:,None])
    # Bridging the hollows between nose, upper lip and beard is a property of
    # tensioned cloth. Keep gentle longitudinal/diagonal folds along this span.
    r=gaussian_filter1d(r,3.5,axis=0,mode='nearest')
    r=gaussian_filter1d(r,1.7,axis=1,mode='nearest')
    safe=lookup(np.maximum(hair,body),z,a[:,None])
    r=np.maximum(r,safe+.028)
    r+=.018+.030*wave[:,None]*(1+np.sin(u[None,:]*10.8+.82*np.sin(t[:,None]*6.2)+1.25*t[:,None]))
    ideal=np.stack((r*np.sin(a[:,None]),-r*np.cos(a[:,None]),z),axis=2)
    mix=(smooth(t/.21)*smooth((1-t)/.17))[:,None,None]
    return old*(1-mix)+ideal*mix
cover=design_cover()
def lens(p):return np.linalg.norm(A@p.reshape(-1,3),axis=1)
rest=lens(cover);denom=np.maximum(rest,.016)
frac=np.r_[0,np.linalg.norm(np.diff(cover.mean(1),axis=0),axis=1).cumsum()];frac/=frac[-1]
def line(control,fracs):
    control=np.asarray(control);l=np.r_[0,np.linalg.norm(np.diff(control,axis=0),axis=1).cumsum()]
    curve=CubicSpline(l,control,axis=0,bc_type='natural');u=np.linspace(l[0],l[-1],1000);p=curve(u)
    arc=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
    return curve(np.interp(fracs,arc/arc[-1],u))
def design_loose():
    center=line([old[0].mean(0),[-.97,.11,-.45],[-1.05,.28,-.70],[-1.08,.38,-1.02],[-1.21,.39,-1.30],[-1.44,.32,-1.52],[-1.62,.05,-1.60],[-1.68,-.31,-1.74],[-1.60,-.56,-1.96],[-1.49,-.67,-2.26],[-1.35,-.72,-2.55],[-1.20,-.74,-2.91],[-1.12,-.74,-3.22]],frac)
    tangent=np.gradient(center,axis=0);tangent/=np.linalg.norm(tangent,axis=1)[:,None]
    # A soft widthwise fold lets the visible width narrow over the shoulder
    # while the material retains its full breadth.
    ang=np.arctan2(center[:,0],-center[:,1])
    baseN=np.stack((np.sin(ang),-np.cos(ang),np.zeros_like(ang)),axis=1)
    baseN-=np.sum(baseN*tangent,axis=1)[:,None]*tangent;baseN/=np.linalg.norm(baseN,axis=1)[:,None]
    X=np.cross(tangent,baseN);N=baseN
    drops=np.linspace(-.5,.5,11)
    wlen=np.linalg.norm(np.diff(cover,axis=1),axis=2)
    mid=.5*(drops[:-1]+drops[1:])
    angle=1.04*np.sin(mid[None,:]*11+.42*np.sin(frac[:,None]*5.4))+.30*np.cos(frac[:,None]*7.0)
    cross=X[:,None,:]*np.cos(angle)[:,:,None]+N[:,None,:]*np.sin(angle)[:,:,None]
    strands=np.concatenate((np.zeros((78,1,3)),np.cumsum(cross*wlen[:,:,None],axis=1)),axis=1)
    p=center[:,None,:]+strands-strands.mean(1)[:,None,:]
    # Narrow fixed attachment turns naturally into the main width.
    m=smooth(frac/.12)[:,None,None];p=old[0:1]*(1-m)+p*m
    return p
loose=design_loose()
def solve_pattern(target,initial,weight=.001,iterations=2600,field=body):
    # Projective relaxation is used to initialize the nonlinear elastic solve.
    fixed=cover[0];q=initial.reshape(-1,3).copy();q[:11]=fixed
    tgt=target.reshape(-1,3);weights=1/denom
    Ap=A.T@sparse.diags(weights)
    lap=(Ap@A).tocsc()
    w=.020;system=lap[11:,11:]+w*sparse.eye(847,format='csc')
    from scipy.sparse.linalg import factorized
    fn=factorized(system);pin=lap[11:,:11]@fixed
    for step in range(100):
        d=A@q;n=np.linalg.norm(d,axis=1);cor=Ap@(d*(rest/np.maximum(n,1e-12))[:,None])
        q[11:]=fn(cor[11:]+w*tgt[11:]-pin)
        q[11:]=project(q[11:],field,.023)
    bwt=.0005
    def val(x):
        q[11:]=x.reshape(-1,3);d=A@q;r=np.maximum(np.linalg.norm(d,axis=1),1e-10);err=(r-rest)/denom
        grad=A.T@(d*(err/(denom*r))[:,None])
        dev=q-tgt;energy=.5*(err@err+weight*(dev*dev).sum());grad+=weight*dev
        # Match smooth change in tangent while leaving the textile free to fold.
        gdev=dev.reshape(78,11,3)
        curve=np.diff(gdev,n=2,axis=0);energy+=.5*bwt*np.square(curve).sum()
        gs=grad.reshape(78,11,3);gs[:-2]+=bwt*curve;gs[1:-1]-=2*bwt*curve;gs[2:]+=bwt*curve
        x0,y,z=q.T;rad=np.maximum(np.hypot(x0,y),1e-5);an=np.arctan2(x0,-y);R=lookup(field,z,an);penetrate=np.minimum(rad-R-.023,0);penetrate[:11]=0
        if np.any(penetrate):
            factor=110.;energy+=.5*factor*(penetrate@penetrate)
            dz=(lookup(field,z+.006,an)-lookup(field,z-.006,an))/.012
            da=(lookup(field,z,an+.009)-lookup(field,z,an-.009))/.018
            grad+=factor*penetrate[:,None]*np.column_stack((x0/rad+da*y/rad**2,y/rad-da*x0/rad**2,-dz))
        return energy,grad[11:].ravel()
    sol=minimize(val,q[11:].ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=iterations,ftol=1e-14,gtol=1e-6,maxcor=9))
    out=np.vstack((fixed,sol.x.reshape(-1,3))).reshape(78,11,3);ratio=lens(out)/rest
    print('relax',sol.nit,ratio.min(),ratio.max(),np.quantile(abs(ratio-1),.99),np.max(np.abs(out-target)),flush=True)
    return out
if __name__=='__main__':
    p=solve_pattern(loose,loose,.045,1400)
    np.savez_compressed(D/'draped-test.npz',loose=p,covered=cover,guide=loose)
