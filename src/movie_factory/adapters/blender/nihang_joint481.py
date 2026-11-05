"""Bounded actual-skin joint grip fit. No external code, solver or provider.

Numerical search is a craft hypothesis, never a visual verdict. The source hand,
shaft and arm support positions remain native inputs; all samples are evaluated
by Blender's current modifier stack rather than a capsule skin approximation.
"""
import math
import numpy as np


FINGER450_PARAMETERS=[-0.950347263330129, -0.3922088212547531, 1.5843317621680364, 44.5587021273768, 70.27208912779479, 39.88432332642326, 2.283874009087543, 47.53150999037952, 71.53457254646058, 40.22011277836151, -0.2884326945358313, 43.20318641748428, 69.50081338558223, 39.45349952712786, 0.129872262461446, 46.57693016828621, 70.0478273210496, 40.14130113599016, -0.06424618065535796, -29.91579949197349, 5.880731283490202]

# Retained478 supported wrist and historical rejected pose controls.
FINGER497_SEED=[-0.950347263330129, -0.3922088212547531, 1.5843317621680364, 36.0, 61.458708113091284, 40.0, -14.924040225064251, 38.434693114969164, 76.81604306079176, 44.80339777388308, 0.2125667342722188, 35.405682718991464, 67.5247081432671, 36.68444728265792, -1.8308853968343026, 31.182832113388972, 54.03654613784555, 43.167422987235625, -3.8383729877534396, 10.351264572419012, 0.7167912565174793, 0.0, 0.933517727576102]
INDEX499_PIP=55.0
INDEX499_DIP=65.0
THUMB499_FIXED=[-13.59002055006356, -26.164486127569386, -58.02104226991291, 18.0, 8.0, 25.0]

def native_adduction_degrees(rest_rotation,target_direction):
 """Local-Z correction from spread rest direction toward a shared hand ray.

 This is articulation calibration, not a universal human grip angle. Preserve
 native roll and use only the direction projected into the bone local XY plane.
 """
 local=np.asarray(rest_rotation,float).T@np.asarray(target_direction,float)
 if np.linalg.norm(local[:2])<1e-8:raise ValueError('GRIP498_ADDUCTION_AXIS')
 angle=math.degrees(math.atan2(-local[0],local[1]))
 if abs(angle)>35:raise ValueError('GRIP498_ADDUCTION_RANGE')
 return angle

def enclosure_margins(path,centre,axis):
 """Signed projected bone-loop margins; necessary enclosure, not skin approval.

 The last edge closes MCP to tip as a palm-side proxy. Actual skin collision and
 images remain independent vetoes. An exterior tangent can have zero contact
 gap while failing this control by centimetres.
 """
 p=np.asarray(path,float);c=np.asarray(centre,float);n=np.asarray(axis,float);n=n/np.linalg.norm(n)
 p=p-c;p-=np.outer(p@n,n);edges=np.roll(p,-1,axis=0)-p
 area=float(np.sum(np.cross(p,np.roll(p,-1,axis=0))@n))
 if abs(area)<1e-10:raise ValueError('GRIP495_DEGENERATE_ENCLOSURE')
 return np.sign(area)*(np.cross(edges,-p)@n)/np.maximum(np.linalg.norm(edges,axis=1),1e-9)

def terminal_thumb_pad(points,path,pad_normal=None):
 """Exclude the IP-joint end: its proximity cannot prove distal-pad contact."""
 points=np.asarray(points,float);path=np.asarray(path,float);v=path[3]-path[2];length=float(np.linalg.norm(v))
 if length<1e-8:raise ValueError('THUMB494_ZERO_DISTAL')
 selected=points[((points-path[2])@(v/length))>=.55*length]
 if pad_normal is not None:
  normal=np.asarray(pad_normal,float);normal/=np.linalg.norm(normal);selected=selected[((selected-path[2])@normal)>.001]
 if len(selected)<3:raise ValueError('THUMB494_DISTAL_REGION_MISSING')
 return selected

def thumb_gesture_veto(path,axis):
 """A straight upward pointing thumb, not arbitrary root-to-tip height.

 A curled thumb may sit above its base when opposing the index. This surrogate
 cannot certify natural grasp anatomy; actual multi-view images remain required.
 """
 path=np.asarray(path,float);axis=np.asarray(axis,float);axis/=np.linalg.norm(axis)
 proximal=path[2]-path[1];distal=path[3]-path[2]
 proximal/=np.linalg.norm(proximal);distal/=np.linalg.norm(distal)
 return .04*max(0.,float(distal@axis)-.75)*max(0.,float(proximal@distal)-.85)

def project(x,lo,hi,norm_limit=28):
 x=np.clip(np.asarray(x,float),lo,hi);n=np.linalg.norm(x[:3])
 if n>norm_limit:x[:3]*=norm_limit/n
 if len(x)>=19:
  for k in range(4):
   j=3+k*4;pip=x[j+1];x[j]=np.clip(x[j],max(lo[j],.5*pip),min(hi[j],1.5*pip));x[j+2]=np.clip(x[j+2],max(lo[j+2],.4*pip),min(hi[j+2],.8*pip))
 return x


def bounded_lm(fun,x,lo,hi,iterations=14,progress=None,*,norm_limit=28):
 x=project(x,lo,hi,norm_limit);r=fun(x);cost=float(r@r);calls=1;history=[];damp=.01
 for it in range(iterations):
  cols=[]
  for j in range(len(x)):
   y=x.copy();y[j]+=.6;y=project(y,lo,hi,norm_limit);delta=y[j]-x[j]
   if abs(delta)<1e-8:
    y=x.copy();y[j]-=.6;y=project(y,lo,hi,norm_limit);delta=y[j]-x[j]
   cols.append(np.zeros_like(r) if abs(delta)<1e-8 else (fun(y)-r)/delta);calls+=1
  J=np.column_stack(cols);A=J.T@J;g=J.T@r;di=np.maximum(np.diag(A),1e-10)
  try:step=np.linalg.solve(A+np.diag(di*damp),-g)
  except np.linalg.LinAlgError:step=np.linalg.lstsq(A+np.diag(di*damp),-g,rcond=None)[0]
  cap=np.full(len(x),8.);cap[:3]=4.;step=np.clip(step,-cap,cap);accepted=False
  for alpha in (1.,.5,.25):
   y=project(x+alpha*step,lo,hi,norm_limit);rr=fun(y);calls+=1;cc=float(rr@rr)
   if cc<cost-1e-12:
    gain=cost-cc;x,r,cost=y,rr,cc;accepted=True;damp=max(.0001,damp*.5);break
  history.append(dict(iteration=it,cost=cost,accepted=accepted,parameters=x.tolist(),calls=calls))
  if progress:progress(history[-1])
  if not accepted:damp*=8
  if (accepted and gain<1e-10) or damp>10000:break
 return x,dict(cost=cost,history=history,calls=calls)


def basis_for_pose(rest,desired,parents):
 """Exact Blender pose basis relation; do not depend on stale parent updates."""
 out={}
 for n in desired:
  p=parents[n]
  out[n]=np.linalg.inv(rest[n])@rest[p]@np.linalg.inv(desired[p])@desired[n] if p else np.linalg.inv(rest[n])@desired[n]
 return out


def map_frame(rest,direction,palm,flex_axis):
 rest=np.asarray(rest,float);u=rest[:,1]/np.linalg.norm(rest[:,1]);p=np.asarray(palm,float);a=np.cross(u,p);a/=np.linalg.norm(a);b=np.cross(a,u);y=np.asarray(direction,float);y/=np.linalg.norm(y);n=np.asarray(flex_axis,float);n-=y*(n@y);n/=np.linalg.norm(n);z=np.cross(n,y)
 return np.column_stack([n,y,z])@np.column_stack([a,u,b]).T@rest


def shaft_seed(surfaces,axis,base,long,palm,radius,paths=None):
 """Bounded two-dimensional shaft placement against fixed actual skin samples.

 No native shape is approximated: the grid reuses one evaluated coherent fist.
 A seed is not contact approval; final native skin and images retain all vetoes.
 """
 axis=np.asarray(axis,float);axis/=np.linalg.norm(axis);base=np.asarray(base,float);long=np.asarray(long,float);palm=np.asarray(palm,float);best=None
 for a in np.arange(-30.,40.1,2.):
  for b in np.arange(-40. if paths is not None else -14.,34.1,2.):
   centre=base+long*a*.001+palm*b*.001;score=0.;worst=0.
   for key,points in surfaces.items():
    d=np.asarray(points,float)-centre;sd=np.linalg.norm(d-(d@axis)[:,None]*axis,axis=1)-radius;pen=max(0.,float(-sd.min()));gap=float(np.min(np.abs(sd)));score+=100*max(0.,pen-.001)**2+max(0.,gap-.003)**2;worst=max(worst,pen)
   if paths is not None:
    # A low collision score outside the fist is not a usable shaft seat.
    # Projected loop containment is necessary, not proof of skin contact.
    deficits=np.concatenate([np.minimum(enclosure_margins(path,centre,axis)-np.array([radius+.004]*3+[.003]),0) for path in paths.values()])
    score+=10000*float(deficits@deficits)
   score+=200*max(0.,worst-.002)**2+1e-9*(a*a+b*b)
   if best is None or score<best[0]:best=(score,float(a),float(b),worst)
 return dict(cost=best[0],long_mm=best[1],palm_mm=best[2],maximum_penetration=best[3],scope='Seed only; no geometry approximation, native or artistic qualification.')

def first_contact_angle(clearance, maximum, *, target=.0005, step=5.):
 """First bracket only; never jump through a colliding branch to a later fit."""
 start=float(clearance(0.))
 if not math.isfinite(start):raise ValueError('GRIP500_NONFINITE_CONTACT')
 if start<=target:return 0.,dict(start=start,final=start,bracket=False,initial_contact=True)
 lo=0.;last=start
 for upper in np.arange(step,maximum+step,step):
  hi=min(float(upper),float(maximum));value=float(clearance(hi))
  if not math.isfinite(value):raise ValueError('GRIP500_NONFINITE_CONTACT')
  if value<=target:
   for _ in range(8):
    mid=(lo+hi)/2;v=float(clearance(mid))
    if not math.isfinite(v):raise ValueError('GRIP500_NONFINITE_CONTACT')
    if v>target:lo=mid
    else:hi=mid
   final=float(clearance(lo));return lo,dict(start=start,final=final,bracket=True,initial_contact=False)
  lo=hi;last=value
 return float(maximum),dict(start=start,final=last,bracket=False,initial_contact=False)


def solve(bpy,h,rig,bones,M,base,changed,roots,lengths,native_dirs,curlaxes,palm,axis,centre,radius,skin,progress=None,*,native_thumb_rest=False,enclosing495=False):
 from mathutils import Matrix,Vector
 W=base['wrist.L']@bones['wrist.L'].matrix_local.inverted();wrist=M@base['wrist.L'].translation;aw=(M.to_3x3()@W.to_3x3()@(bones['finger2-1.L'].head_local-bones['finger5-1.L'].head_local)).normalized();pw=Vector(palm).normalized();lw=pw.cross(aw).normalized();basis=np.column_stack([pw,aw,lw]);az=np.asarray(axis);c=np.asarray(centre);
 # Canonical source-form pose: align the hand's knuckle axis with the shaft
 # and the hand-long direction with the nearly horizontal support forearm.
 across0=(bones['finger2-1.L'].head_local-bones['finger5-1.L'].head_local).normalized();long0=(bones['finger3-1.L'].head_local-bones['wrist.L'].head_local).normalized();long0=(long0-across0*long0.dot(across0)).normalized();srcA=(M.to_3x3()@W.to_3x3()@across0).normalized();srcL=(M.to_3x3()@W.to_3x3()@long0).normalized();srcL=(srcL-srcA*srcL.dot(srcA)).normalized();srcP=-srcA.cross(srcL).normalized();forearm=(wrist-M@base['lowerarm01.L'].translation).normalized();targetA=Vector(axis).normalized();targetL=(forearm-targetA*forearm.dot(targetA)).normalized();targetP=-targetA.cross(targetL).normalized();sourceF=Matrix((srcA,srcL,srcP)).transposed();targetF=Matrix((targetA,targetL,targetP)).transposed();Rbase=(targetF@sourceF.transposed()).to_4x4()
 def setpose(mats):
  for n in changed:
   b=bones[n];kw=dict(parent_matrix=mats[b.parent.name],parent_matrix_local=b.parent.matrix_local) if b.parent else {}
   rig.pose.bones[n].matrix_basis=b.convert_local_to_pose(mats[n],b.matrix_local,invert=True,**kw)
  bpy.context.view_layer.update()
 def orient(mats,name,a,b,T,flex=None):
  rr=(M.inverted()@T@M@W@bones[name].matrix_local).to_3x3();d=M.inverted().to_3x3()@(Vector(b)-Vector(a));rot=rr.col[1].normalized().rotation_difference(d.normalized()).to_matrix()@rr if flex is None else Matrix(map_frame(np.asarray(rr),list(d),list(M.inverted().to_3x3()@T.to_3x3()@pw),list(M.inverted().to_3x3()@Vector(flex))).tolist());v=rot.to_4x4();v.translation=M.inverted()@Vector(a);mats[name]=v
 # Native articulation is the positive446control; preserve true offsets/roll.
 palm_rest=-((bones['finger2-1.L'].head_local-bones['finger5-1.L'].head_local).normalized().cross((bones['finger3-1.L'].head_local-bones['wrist.L'].head_local).normalized())).normalized()
 adduction={i:native_adduction_degrees(np.asarray(bones[f'finger{i}-1.L'].matrix_local.to_3x3()),np.asarray(bones['finger3-1.L'].matrix_local.to_3x3().col[1])) for i in range(2,6)}
 native_sign={}
 for i in range(2,6):
  for k in range(1,4):
   b=bones[f'finger{i}-{k}.L'];axis0=b.matrix_local.to_3x3().col[0].normalized();dy=b.matrix_local.to_3x3().col[1].normalized();native_sign[(i,k)]=1 if axis0.cross(dy).dot(palm_rest)>0 else -1
 def pose(x):
  from mathutils import Quaternion
  rv=basis@np.radians(x[:3]);theta=float(np.linalg.norm(rv));R=(Matrix.Identity(4) if theta<1e-12 else Matrix.Rotation(theta,4,Vector(rv/theta)))@Rbase;T=Matrix.Translation(wrist)@R@Matrix.Translation(-wrist);A=M.inverted()@T@M;mats={n:v.copy() for n,v in base.items()};mats['wrist.L']=A@base['wrist.L'];paths={};scores={};nn={}
  for name in changed:
   if name=='wrist.L':continue
   b=bones[name];bb=Matrix.Identity(4)
   if enclosing495 and name in {'metacarpal3.L','metacarpal4.L'}:
    # A power grip cups the ulnar palm; finger-only flexion is insufficient
    # when the little finger is forced against the shaft. Native bone axes
    # determine the inward sign. This is a bounded craft test, not a new rig.
    axis0=b.matrix_local.to_3x3().col[0].normalized()
    dy=b.matrix_local.to_3x3().col[1].normalized()
    sign=1 if axis0.cross(dy).dot(palm_rest)>0 else -1
    cup=x[21 if name=='metacarpal3.L' else 22] if len(x)==23 else 0.
    bb=Quaternion((1,0,0),sign*math.radians(cup)).to_matrix().to_4x4()
   if name.startswith('finger'):
    i,k=map(int,name.split('.')[0].replace('finger','').split('-'))
    if i>1:
     angle=x[3+(i-2)*4+(k-1)];q=Quaternion((1,0,0),native_sign[(i,k)]*math.radians(angle))
     if k==1:q=Quaternion((0,0,1),math.radians(x[6+(i-2)*4]+(adduction[i] if enclosing495 else 0.)))@q
     bb=q.to_matrix().to_4x4()
    else:
     kw=dict(parent_matrix=base[b.parent.name],parent_matrix_local=b.parent.matrix_local) if b.parent else {};bb=b.convert_local_to_pose(base[name],b.matrix_local,invert=True,**kw)
   kw=dict(parent_matrix=mats[b.parent.name],parent_matrix_local=b.parent.matrix_local) if b.parent else {};mats[name]=b.convert_local_to_pose(bb,b.matrix_local,**kw)
  for i in range(2,6):
   ns=[f'finger{i}-{k}.L' for k in range(1,4)];p=np.asarray([list(M@mats[n].translation) for n in ns]+[list(M@(mats[ns[-1]]@Vector((0,bones[ns[-1]].length,0))))]);paths[i]=p;d=np.diff(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];checks=[]
   for k in (1,2):
    ax=(M.to_3x3()@mats[ns[k]].to_3x3().col[0]).normalized()*native_sign[(i,k+1)];cr=np.cross(d[k-1],d[k]);checks.append(float(cr@np.asarray(ax))/max(1e-9,float(np.linalg.norm(cr))))
   scores[i]=min(checks);nn[i]=(M.to_3x3()@mats[ns[0]].to_3x3().col[0]).normalized()
  rr={i:M@mats[f'finger{i}-1.L'].translation for i in range(1,6)}
  return mats,paths,scores,rr,nn,T
 keys=[str(i) for i in range(2,6)]+[f'distal{i}' for i in range(2,6)]+['palm481']
 def metrics(ss,paths):
  res=[];me=dict(penetration={},gaps={},distal_gaps={},palm_penetration=0.)
  for i in range(2,6):
   d=ss[str(i)]-c;sd=np.linalg.norm(d-(d@az)[:,None]*az,axis=1)-radius;res.extend(np.minimum(sd-.0005,0)/max(1,math.sqrt(len(sd))));res.extend(.8*np.minimum(np.sort(sd)[:8]-.0005,0));me['penetration'][i]=max(0.,float(-sd.min()))
   surface=sd[np.argsort(np.abs(sd))[:3]];res.extend(.35*surface);me['gaps'][i]=float(np.min(np.abs(sd)))
   p=paths[i];v=p[3]-p[2];v/=np.linalg.norm(v);pts=ss[f'distal{i}'];pts=pts[((pts-p[2])@v)>.45*lengths[i][2]]
   if len(pts)<3:raise ValueError('JOINT481_DISTAL_REGION')
   d=pts-c;ds=np.linalg.norm(d-(d@az)[:,None]*az,axis=1)-radius;me['distal_gaps'][i]=float(np.min(np.abs(ds)))
  d=ss['palm481']-c;ds=np.linalg.norm(d-(d@az)[:,None]*az,axis=1)-radius;res.extend(np.minimum(ds-.0005,0)/max(1,math.sqrt(len(ds))));me['palm_penetration']=max(0.,float(-ds.min()));pg=ds[np.argsort(np.abs(ds))[:3]];res.extend(.3*pg);me['palm_gap']=float(np.min(np.abs(ds)))
  return np.asarray(res),me
 x0=np.r_[np.zeros(3),np.tile([45.,70.,40.,0.],4),0.,0.];lo=np.r_[[-12.]*3,np.tile([30.,45.,20.,-10.],4),-30.,-14.];hi=np.r_[[12.]*3,np.tile([75.,100.,65.,10.],4),40.,34.]
 seed_mats,_,_,_,_,_=pose(x0);setpose(seed_mats);seed_palm=skin(['palm481'])['palm481'];zz=seed_palm@np.asarray(targetL);distal_palm=seed_palm[zz>=np.quantile(zz,.6)];cbase=np.mean(distal_palm,axis=0)+np.asarray(targetP)*(radius+.0005);cbase-=az*((cbase-np.asarray(centre))@az)
 seed=shaft_seed(skin([str(i) for i in range(2,6)]+['palm481']),az,cbase,targetL,targetP,radius);x0[19:21]=[seed['long_mm'],seed['palm_mm']]
 c0=np.asarray(centre).copy()
 def fun(x):
  nonlocal c
  c=cbase+np.asarray(targetL)*(x[19]*.001)+np.asarray(targetP)*(x[20]*.001)
  mats,paths,_,_,_,_=pose(x);setpose(mats);rr,me=metrics(skin(keys),paths);angles=x[3:19].reshape(4,4)[:,:3];reg=np.r_[.001*np.radians(x[:3]),.004*np.radians(x[3:19]-x0[3:19]),.004*np.radians(np.diff(angles,axis=0).ravel())]
  enc=np.concatenate([np.array([20.,20.,20.,40.])*np.minimum(enclosure_margins(paths[i],c,az)-np.array([radius+.004]*3+[.003]),0) for i in range(2,6)]) if enclosing495 else np.zeros(0)
  worst=40*np.maximum(np.array([me['palm_penetration'],*me['penetration'].values()])-.001,0) if enclosing495 else np.zeros(0)
  cup_prior=.002*np.radians(x[21:23]) if enclosing495 else np.zeros(0)
  compact=.025*np.radians(angles-np.array([60.,80.,45.])) if enclosing495 else np.zeros((0,3))
  spread=.015*np.radians(x[3:19].reshape(4,4)[:,3]) if enclosing495 else np.zeros(0)
  palm_seat=np.array([20.*max(0.,me['palm_gap']-.002)]) if enclosing495 else np.zeros(0)
  adjacency=np.array([4.*max(0.,float((paths[i][1]-paths[i+1][1])@az)-limit) for i,limit in [(2,.022),(3,.022),(4,.020)]]) if enclosing495 else np.zeros(0)
  return np.r_[rr,enc,worst,reg,cup_prior,compact.ravel(),spread,palm_seat,adjacency]
 x=np.asarray(FINGER450_PARAMETERS,float)
 if enclosing495:
  # Preserve the supported wrist exactly. Rejected four-finger/shaft placement
  # is a method assumption, not Director-approved anatomy.
  x0=np.asarray(FINGER497_SEED,float);lo[:3]=hi[:3]=x[:3]
  lo=np.r_[lo,0.,0.];hi=np.r_[hi,20.,25.]
  _,seedpaths,_,_,_,_=pose(x0);inside=np.mean(np.concatenate(list(seedpaths.values())),axis=0);delta=inside-cbase
  # Place shaft inside the compact starting hand, then solve actual skin contact.
  # Retain exact467 shaft placement and cupping as the starting point.
  # Isolated499DIP test: replay retained478, change only distal index flexion.
  x=x0.copy();x[4]=INDEX499_PIP;x[5]=INDEX499_DIP;v=fun(x)
  report=dict(cost=float(v@v),history=[],calls=1,native_adduction_degrees=adduction,scope_frozen='499index PIP/DIP only; exact478thumb/shaft/wrist/other fingers preserved')
  # Preserve the exact per-trial scope declared above.
 else:
  fun(x);report=dict(cost=float(fun(x)@fun(x)),history=[],calls=3,scope_frozen='450wrist/four-finger/shaft parameters retained; only thumb opposition changes')
 c=cbase+np.asarray(targetL)*(x[19]*.001)+np.asarray(targetP)*(x[20]*.001);centre=Vector(c);wanted,paths,scores,rr,nn,T=pose(x);setpose(wanted);_,me=metrics(skin(keys),paths);report.update(placement_seed=seed,parameters=x.tolist(),limits=dict(lo=lo.tolist(),hi=hi.tolist(),wrist_norm_degrees=28),actual=me,grip_centre=c.tolist(),source_centre=c0.tolist(),canonical_rotation=[list(v) for v in Rbase],scope='Canonical source-form native skin joint fit at276; no artistic or moving qualification. Craft angle bounds are not universal anatomy.')
 # Thumb-only native-joint opposition.450finger/wrist/shaft pose is frozen.
 seed={n:v.copy() for n,v in wanted.items()};thumbs=[f'finger1-{k}.L' for k in (1,2,3)];thumb_basis={};thumb_seed=np.zeros(6)
 for name in thumbs:
  b=bones[name];kw=dict(parent_matrix=seed[b.parent.name],parent_matrix_local=b.parent.matrix_local) if b.parent else {};inherited=b.convert_local_to_pose(seed[name],b.matrix_local,invert=True,**kw);thumb_basis[name]=Matrix.Identity(4) if native_thumb_rest else inherited
  if native_thumb_rest and name==thumbs[0]:
   # Use only the outside-branch direction of the prior metacarpal, not its
   # inherited axial roll or distal pose. Native roll remains the starting frame.
   q=Vector((0,1,0)).rotation_difference(inherited.to_3x3().col[1].normalized());thumb_seed[:3]=np.asarray(q.axis)*math.degrees(q.angle)
 thumb_pad_sign=1 if bones['finger1-3.L'].matrix_local.to_3x3().col[2].dot(palm_rest)>0 else -1
 def pad_normal(mats):return np.asarray((M.to_3x3()@mats[thumbs[-1]].to_3x3().col[2]).normalized())*thumb_pad_sign
 from mathutils import Quaternion
 def thumb_pose(v):
  mats={n:m.copy() for n,m in seed.items()}
  for j,name in enumerate(thumbs):
   b=bones[name]
   if j==0:
    rv=np.radians(v[:3]);tt=float(np.linalg.norm(rv));delta=Matrix.Identity(4) if tt<1e-12 else Matrix.Rotation(tt,4,Vector(rv/tt))
   elif j==1:delta=(Quaternion((0,0,1),math.radians(v[4]))@Quaternion((1,0,0),math.radians(v[3]))).to_matrix().to_4x4()
   else:delta=Quaternion((1,0,0),math.radians(v[5])).to_matrix().to_4x4()
   bb=thumb_basis[name]@delta;kw=dict(parent_matrix=mats[b.parent.name],parent_matrix_local=b.parent.matrix_local) if b.parent else {};mats[name]=b.convert_local_to_pose(bb,b.matrix_local,**kw)
  return mats
 indexskin=skin(['index'])['index'];gh=h.load('nihang_grip479')
 if native_thumb_rest:
  # Retained455contact control, now tested against actual terminal-pad contact.
  thumb_seed=np.asarray([-12.761228371130988,-24.357560463781713,-57.37065659375089,18.0,8.0,24.888569160042838])
 def thumb_metrics(v):
  mats=thumb_pose(v);setpose(mats);ss=skin(['1','thumbtip']);d=ss['1']-c;sd=np.linalg.norm(d-(d@az)[:,None]*az,axis=1)-radius;gap=gh.gap(ss['thumbtip'],indexskin);tp=np.asarray([list(M@mats[n].translation) for n in thumbs]+[list(M@(mats[thumbs[-1]]@Vector((0,bones[thumbs[-1]].length,0))))]);bone=max(0.,.013-gh.point_segment(Vector(tp[-1]),Vector(paths[2][1]),Vector(paths[2][2])));veto=gh.orientation_veto(Vector(tp[-1]),Vector(tp[0]),axis,rr[2],rr[5])
  if native_thumb_rest:veto['erect_thumb']=thumb_gesture_veto(tp,axis)
  padgap=gh.gap(terminal_thumb_pad(ss['thumbtip'],tp,pad_normal(mats) if enclosing495 else None),indexskin)
  return mats,tp,sd,gap,bone,veto,padgap
 def thumb_fun(v):
  mats,tp,sd,gap,bone,veto,padgap=thumb_metrics(v);reg=.0001*np.radians(v)
  # Positive craft target: cap the index middle phalanx, rather than merely
  # approaching any nearby skin point. This soft prior is not visual approval
  # or a universal anatomical angle. All contact/protection vetoes remain.
  cap_target=.5*(paths[2][1]+paths[2][2])+az*(.016 if enclosing495 else .013)
  placement=3.0*(tp[-1]-cap_target) if native_thumb_rest else np.zeros(3)
  safe_bone=max(0.,.014-gh.point_segment(Vector(tp[-1]),Vector(paths[2][1]),Vector(paths[2][2]))) if enclosing495 else bone
  orientation=np.zeros(0)
  if enclosing495:
   normal=pad_normal(mats);pad=terminal_thumb_pad(skin(['thumbtip'])['thumbtip'],tp,normal);direction=.5*(paths[2][1]+paths[2][2])-pad.mean(0);direction/=max(1e-9,np.linalg.norm(direction));orientation=np.array([.04*max(0.,.75-float(normal@direction))])
  return np.r_[orientation,np.minimum(np.sort(sd)[:12]-.0005,0)*2,np.repeat(max(0.,gap-.002),6),np.repeat(max(0.,padgap-.002),8),np.repeat(safe_bone*(8 if enclosing495 else 1),6),np.repeat(veto['erect_thumb'],6),placement,reg]
 span=85. if native_thumb_rest else 45.;thumb_norm=85. if native_thumb_rest else 28.
 if enclosing495:
  tv=np.asarray(THUMB499_FIXED,float);tr=dict(cost=None,history=[],calls=0,scope='Exact478thumb replay; no refit')
 else:
  tv,tr=bounded_lm(thumb_fun,thumb_seed,np.array([-span,-span,-span,18.,-8.,10.]),np.array([span,span,span,40.,8.,25.]),iterations=64,progress=progress,norm_limit=thumb_norm) 
 wanted,tp,sd,gap,bone,veto,padgap=thumb_metrics(tv);pen=max(0.,float(-sd.min()));tm=dict(penetration=pen,index_gap=gap,thumb_distal_pad_gap=padgap);route=dict(kind='Native thumb opposition only',parameters=tv.tolist(),fit=tr,frozen_fourfinger450=not enclosing495,seed=thumb_seed.tolist(),thumb_rotation_norm_limit=thumb_norm);setpose(wanted);ss=skin();quality=dict(palm_contact_gap=me['palm_gap'],shaft_penetration=max([pen,me['palm_penetration'],*me['penetration'].values()]),finger_surface_gap=max(me['gaps'].values()),index_gap=gap,thumb_distal_pad_gap=padgap,bone_overlap=bone,backward_curl=max(0.,.05-min(scores.values())),hand_horse_penetration=0.,**veto);result=dict(quality=quality,paths={str(k):v.tolist() for k,v in paths.items()},thumb=tp.tolist(),thumb_route=route,joint_fit=report,thumb_metrics=tm,curl_scores=scores)
 result['thumb_pad_native_sign']=thumb_pad_sign;result['thumb_pad_world_normal']=pad_normal(wanted).tolist()
 result['thumb_route']['articulation_origin']='native_rest494' if native_thumb_rest else 'inherited435'
 result['thumb_route']['qualification']='Unqualified contact fit; visible web, thumb/index separation and whole-hand anatomy require image review.'
 return wanted,result,[report]


def native_control(bpy,view):
 """Temporary native-local finger control. Only named diagnostic render views.

 No native save, action retarget or production hand replacement is performed.
 The renderer's process is disposable; the source blend remains untouched.
 """
 from mathutils import Matrix,Quaternion,Vector
 profile=view.split('_')[2]
 if profile not in {'open','compact','full'}:raise ValueError('JOINT481_CONTROL_PROFILE')
 scene=bpy.context.scene;rig=bpy.data.objects['MF coherent Nihang rig'];B=rig.data.bones;base={p.name:p.matrix.copy() for p in rig.pose.bones};W=base['wrist.L']@B['wrist.L'].matrix_local.inverted();M=rig.matrix_world.copy();across=(B['finger2-1.L'].head_local-B['finger5-1.L'].head_local).normalized();long=(B['finger3-1.L'].head_local-B['wrist.L'].head_local).normalized();palm=-across.cross(long).normalized();rig.animation_data_clear()
 angles={'open':[0,0,0],'compact':[45,70,40],'full':[65,85,45]}[profile];rows=[]
 for pb in rig.pose.bones:
  if pb.name.endswith('.L') and pb.name.startswith(('metacarpal','finger')):pb.matrix_basis=Matrix.Identity(4)
 for digit in range(2,6):
  for j,angle in enumerate(angles,1):
   name=f'finger{digit}-{j}.L';b=B[name];axis=b.matrix_local.to_3x3().col[0].normalized();direction=b.matrix_local.to_3x3().col[1].normalized();sign=1 if axis.cross(direction).dot(palm)>0 else -1;pb=rig.pose.bones[name];pb.rotation_mode='QUATERNION';pb.rotation_quaternion=Quaternion((1,0,0),sign*math.radians(angle));rows.append(dict(bone=name,native_axis='local X',degrees=sign*angle,palmar_alignment=float(axis.cross(direction).dot(palm))))
 # The old shaft is hidden only for this canonical hand-shape diagnostic.
 pole=bpy.data.objects['LEADER spear world contact owner']
 for ob in [pole,*pole.children_recursive]:ob.hide_render=True
 bpy.context.view_layer.update();wr=rig.matrix_world@rig.pose.bones['wrist.L'].head;el=rig.matrix_world@rig.pose.bones['lowerarm01.L'].head;aw=(M.to_3x3()@W.to_3x3()@across).normalized();D=(wr-el).normalized();ap=aw-D*aw.dot(D);up=Vector((0,0,1));up-=D*up.dot(D);roll=math.degrees(math.atan2(D.dot(ap.cross(up)),ap.dot(up)))
 diag=dict(profile=profile,frame=scene.frame_current,source='Native bone-local X quaternions after resetting hand descendants to true rest articulation; original wrist retained.',scope='Four-finger canonical flexion/roll control. Thumb is in native rest, shaft hidden, no production grip/contact or moving proof.',bone_controls=rows,source_wrist=list(wr),source_elbow=list(el),closest_axial_forearm_roll_degrees=roll,across_forearm_dot=float(aw.dot(D)),across_vertical_dot=float(aw.z),native_knuckles={str(i):list(M@rig.pose.bones[f'finger{i}-1.L'].head) for i in range(2,6)})
 rig['grip481_control']=__import__('json').dumps(diag);return diag
