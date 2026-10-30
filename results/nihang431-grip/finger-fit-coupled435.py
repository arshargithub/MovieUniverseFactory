# Keep shaft outside a conservative palmar envelope as well as digit capsules.
# Analytic feasibility only. Not native skin/contact or artistic qualification.
import json,numpy as np
from pathlib import Path
from scipy.optimize import differential_evolution,minimize
R=Path.cwd();q=json.loads((R/'.runtime/factory-native/leader429-c345-L_rest/hand433.json').read_text());v=json.loads((R/'.runtime/factory-native/leader429-c332-entry_inspect/leader429-inventory.json').read_text());row=next(x for x in v['samples'] if x['frame']==333);h=q['hands']['L'];rest=h['rest'];pose=h['samples'][3]['bones'];H=np.array(row['rig'])@np.array(pose['wrist.L']['matrix'])@np.linalg.inv(np.array(rest['wrist.L']['matrix']));c=next(x for x in q['spear_surface_controls'] if x['frame']==333);C=np.array(c['center']);axis=np.array(c['axis']);across=H[:3,:3]@h['axis_across'];across/=np.linalg.norm(across);palm=H[:3,:3]@(-np.array(h['candidate_normal_A']));palm/=np.linalg.norm(palm);long=H[:3,:3]@h['axis_longitudinal'];long-=axis*np.dot(long,axis);long/=np.linalg.norm(long);radial=palm-axis*np.dot(palm,axis);radial-=long*np.dot(radial,long);radial/=np.linalg.norm(radial);u=np.linspace(0,1,15);models={}
def rot(z,a):return z*np.cos(a)+np.cross(across,z)*np.sin(a)+across*np.dot(across,z)*(1-np.cos(a))
for digit in range(2,6):
 ns=[f'finger{digit}-{j}.L' for j in [1,2,3]];base=(H@np.r_[rest[ns[0]]['head'],1])[:3];ds=[H[:3,:3]@(np.array(rest[n]['tail'])-rest[n]['head']) for n in ns];sign=1 if np.dot(np.cross(across,ds[0]),palm)>0 else -1;station=C+axis*np.dot(base-C,axis);theta=np.deg2rad(140 if digit<4 else 130 if digit==4 else 115);target=station+.0255*(long*np.cos(theta)+radial*np.sin(theta));models[digit]=(base,ds,sign,target)
def stats(digit,angles,shift):
 base,ds,sign,target=models[digit];ps=[base+shift];total=0.
 for d,a in zip(ds,angles):total+=a;ps.append(ps[-1]+rot(d,sign*total))
 ps=np.asarray(ps);samples=np.vstack([a[None,:]+u[:,None]*(b-a) for a,b in zip(ps[:-1],ps[1:])]);z=samples-C;distance=np.linalg.norm(z-(z@axis)[:,None]*axis,axis=1);return ps,distance,target
def score(x):
 shift=long*x[0]+radial*x[1];total=.02*np.sum((x[:2]*1000)**2)
 for i,digit in enumerate(range(2,6)):
  angles=x[2+i*3:5+i*3];ps,ds,target=stats(digit,angles,shift);pen=np.maximum((.0255-ds)*1000,0);gap=max(0,(ds.min()-.0255)*1000);total+=500*np.mean(pen*pen)+1000*pen.max()**2+gap*gap*2+np.linalg.norm((ps[-1]-target)*1000)**2*.1+10*np.sum((angles-[1.2,1.05,.42])**2)
 return total
bounds=[(-.04,.015),(-.02,.004)]+[(.65,1.55),(.55,1.5),(.05,.95)]*4
out=differential_evolution(score,bounds,seed=435,maxiter=130,popsize=6,tol=1e-6,polish=True);x=out.x;shift=long*x[0]+radial*x[1];digits={}
for i,digit in enumerate(range(2,6)):
 a=x[2+i*3:5+i*3];ps,ds,target=stats(digit,a,shift);digits[str(digit)]=dict(angles=a.tolist(),degrees=np.degrees(a).tolist(),points=ps.tolist(),minimum_centerline_radius=float(ds.min()),tip_target_error=float(np.linalg.norm(ps[-1]-target)))
v=dict(score=float(out.fun),shift_longitudinal=float(x[0]),shift_palmar=float(x[1]),world_shift=shift.tolist(),digit_capsule_radius=.0075,shaft_radius=.018,digits=digits,scope='Analytic capsule feasibility only. Native skin, thumb opposition/self contact, source phase support and intended views still required; no successful grasp claim.');(R/'results/nihang431-grip/finger-fit-coupled435.json').write_text(json.dumps(v,indent=2));print({k:z for k,z in v.items() if k!='digits'});print({k:dict(degrees=[round(a,1) for a in z['degrees']],radius=round(z['minimum_centerline_radius'],4)) for k,z in digits.items()})
