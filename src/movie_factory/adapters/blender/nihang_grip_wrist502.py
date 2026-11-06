"""Pure bounded wrist-stump registration; never modifies the source fist or rig."""
import numpy as np

def register(vertices,cap,normal,target,target_normal,ring,axis_point,*,length=.055,radial=False):
 v=np.asarray(vertices,float);c=np.asarray(cap,float);n=np.asarray(normal,float);n=n/np.linalg.norm(n);t=np.asarray(target,float);m=np.asarray(target_normal,float);m=m/np.linalg.norm(m);ring=np.asarray(ring,float)
 if v.ndim!=2 or v.shape[1]!=3 or len(ring)<24 or not .04<=length<=.065:raise ValueError('GRIP502_WRIST_INPUT')
 cross=np.cross(n,m);dot=float(n@m);K=np.array([[0,-cross[2],cross[1]],[cross[2],0,-cross[0]],[-cross[1],cross[0],0]])
 if dot<-.95:raise ValueError('GRIP502_WRIST_REVERSE')
 rot=np.eye(3)+K+K@K/(1+dot)
 u=np.cross(m,[0,0,1.])
 if np.linalg.norm(u)<.1:u=np.cross(m,[1.,0,0])
 u/=np.linalg.norm(u);q=np.cross(m,u);basis=np.column_stack((u,q,m));source=(v-c)@rot.T@basis
 s=-(v-c)@n;cap_ids=(abs(s)<.004)&(np.linalg.norm(source[:,:2],axis=1)<.045)
 if cap_ids.sum()<100:raise ValueError('GRIP502_WRIST_CAP_COVERAGE')
 goal=(ring-t)@basis
 # Two measured cross-section axes; retain surface rather than invent a tube.
 sr=np.percentile(abs(source[cap_ids,:2]),97,axis=0);tr=np.percentile(abs(goal[:,:2]),97,axis=0);ratios=tr/sr
 angles=np.arctan2(goal[:,1],goal[:,0]);coverage=len(set(np.floor((angles+np.pi)/(2*np.pi)*16).astype(int)%16))
 if coverage<12 or np.min(tr)<.006 or np.max(tr)>.04 or np.min(ratios)<.35 or np.max(ratios)>1.8:raise ValueError('GRIP502_WRIST_RING_COVERAGE '+str((coverage,tr.tolist(),ratios.tolist())))
 B=basis@np.diag([*ratios,1.])@basis.T@rot
 # Smooth C1 taper, exactly zero before the actual fingers and shaft channel.
 x=np.clip(s/length,0,1);weight=1-3*x*x+2*x*x*x;delta=(v-c)@B.T+t-v
 protected=(s>=length)|(np.linalg.norm(v[:,:2]-np.asarray(axis_point)[:2],axis=1)<.033)
 weight[protected]=0;out=v+weight[:,None]*delta
 active=weight>0;grad=(-6*x+6*x*x)/length;grad[(s<=0)|(s>=length)|protected]=0
 J=np.eye(3)[None,:,:]+weight[:,None,None]*(B-np.eye(3))[None,:,:]+delta[:,:,None]*(grad[:,None]*(-n)[None,:])[:,None,:]
 det=np.linalg.det(J)
 radial_report=None
 if radial:
  def profile(xy,percentile):
   angle=np.arctan2(xy[:,1],xy[:,0]);radius=np.linalg.norm(xy,axis=1);bins=np.floor((angle+np.pi)/(2*np.pi)*32).astype(int)%32;centres=[];radii=[]
   for i in range(32):
    sample=radius[bins==i]
    if len(sample):centres.append(-np.pi+(i+.5)*2*np.pi/32);radii.append(float(np.percentile(sample,percentile)))
   if len(centres)<16:raise ValueError('GRIP502_WRIST_POLAR_COVERAGE')
   centres=np.array(centres);radii=np.array(radii);radii=(np.roll(radii,1)+2*radii+np.roll(radii,-1))/4
   return centres,radii
  sa,sr_profile=profile(source[cap_ids,:2],97);ta,tr_profile=profile(goal[:,:2],50);tr_profile-=.0015
  if min(tr_profile)<.005:raise ValueError('GRIP502_WRIST_POLAR_RADIUS')
  def periodic(theta,a,r):return np.interp(theta,np.r_[a[-1]-2*np.pi,a,a[0]+2*np.pi],np.r_[r[-1],r,r[0]])
  def mapping(points):
   coord=(points-c)@rot.T@basis;theta=np.arctan2(coord[:,1],coord[:,0]);ratio=periodic(theta,ta,tr_profile)/periodic(theta,sa,sr_profile)
   if min(ratio)<.3 or max(ratio)>2.:raise ValueError('GRIP502_WRIST_POLAR_SCALE')
   coord[:,:2]*=ratio[:,None];endpoint=coord@basis.T+t
   depth=-(points-c)@n;phase=np.clip(depth/length,0,1);w=1-3*phase*phase+2*phase*phase*phase;fixed=(depth>=length)|(np.linalg.norm(points[:,:2]-np.asarray(axis_point)[:2],axis=1)<.033);w[fixed]=0
   return points+w[:,None]*(endpoint-points)
  out=mapping(v);epsilon=.00001;J=np.empty((len(v),3,3))
  for j in range(3):
   step=np.zeros(3);step[j]=epsilon;J[:,:,j]=(mapping(v+step)-mapping(v-step))/(2*epsilon)
  det=np.linalg.det(J);radial_report=dict(source_bins=len(sa),native_bins=len(ta),inset_m=.0015,native_radius_range=[float(min(tr_profile)),float(max(tr_profile))],jacobian_method='Central finite difference of complete nonlinear protected map,10micrometre step')
 if not np.isfinite(out).all() or min(det)<.02 or np.max(np.linalg.norm(out-v,axis=1))>.09:raise ValueError('GRIP502_WRIST_FOLD '+str(float(min(det))))
 return out,dict(radial502=radial_report,cap=c.tolist(),target=t.tolist(),delta=(t-c).tolist(),rotation=rot.tolist(),cross_section_ratios=ratios.tolist(),ring_points=len(ring),angular_bins=coverage,affected=int(active.sum()),protected=int(protected.sum()),protected_max_displacement=float(np.max(np.linalg.norm(out[protected]-v[protected],axis=1))),minimum_jacobian=float(min(det)),max_displacement=float(np.max(np.linalg.norm(out-v,axis=1))),length=length,scope='Only source wrist stump changes; actual fist and contact vertices protected. Static, unbound; actual image review still required.')
