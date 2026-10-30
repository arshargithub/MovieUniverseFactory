# Read-only geometric feasibility study. No native edits or anatomy qualification.
import json,numpy as np
from pathlib import Path
from scipy.optimize import differential_evolution
R=Path.cwd();q=json.loads((R/'.runtime/factory-native/leader429-c345-L_rest/hand433.json').read_text());v=json.loads((R/'.runtime/factory-native/leader429-c332-entry_inspect/leader429-inventory.json').read_text());row=next(x for x in v['samples'] if x['frame']==333);h=q['hands']['L'];rest=h['rest'];pose=h['samples'][3]['bones'];H=np.array(row['rig'])@np.array(pose['wrist.L']['matrix'])@np.linalg.inv(np.array(rest['wrist.L']['matrix']));c=next(x for x in q['spear_surface_controls'] if x['frame']==333);C=np.array(c['center']);axis=np.array(c['axis']);across=H[:3,:3]@h['axis_across'];across/=np.linalg.norm(across);palm=H[:3,:3]@(-np.array(h['candidate_normal_A']));palm/=np.linalg.norm(palm);long=H[:3,:3]@h['axis_longitudinal'];long-=axis*np.dot(long,axis);long/=np.linalg.norm(long);radial=palm-axis*np.dot(palm,axis);radial-=long*np.dot(radial,long);radial/=np.linalg.norm(radial)
def rot(z,a):return z*np.cos(a)+np.cross(across,z)*np.sin(a)+across*np.dot(across,z)*(1-np.cos(a))
results={}
for digit in range(2,6):
 names=[f'finger{digit}-{j}.L' for j in [1,2,3]];base=(H@np.r_[rest[names[0]]['head'],1])[:3];ds=[H[:3,:3]@(np.array(rest[n]['tail'])-rest[n]['head']) for n in names];sign=1 if np.dot(np.cross(across,ds[0]),palm)>0 else -1;station=C+axis*np.dot(base-C,axis);theta=np.deg2rad(145 if digit<4 else 135 if digit==4 else 115);target=station+(.018+.0065)*(long*np.cos(theta)+radial*np.sin(theta));u=np.linspace(0,1,15)
 def points(angles):
  ps=[base];total=0.
  for d,a in zip(ds,angles):total+=a;ps.append(ps[-1]+rot(d,sign*total))
  return np.asarray(ps)
 def stats(angles):
  ps=points(angles);samples=np.vstack([a[None,:]+u[:,None]*(b-a) for a,b in zip(ps[:-1],ps[1:])]);z=samples-C;t=z@axis;distance=np.linalg.norm(z-t[:,None]*axis,axis=1);return ps,distance
 def score(angles):
  ps,distance=stats(angles);pen=np.maximum((.0245-distance)*1000,0);gap=max(0,(distance.min()-.0245)*1000);return 500*np.mean(pen*pen)+1000*pen.max()**2+gap*gap*2+np.linalg.norm((ps[-1]-target)*1000)**2*.1
 out=differential_evolution(score,[(.45,1.7),(.05,1.55),(.02,1.)],seed=435+digit,maxiter=120,popsize=10,tol=1e-7,polish=True);ps,distance=stats(out.x);results[str(digit)]=dict(angles=out.x.tolist(),degrees=np.degrees(out.x).tolist(),score=float(out.fun),minimum_centerline_radius=float(distance.min()),assumed_capsule_radius=.0065,shaft_radius=.018,tip_target_error=float(np.linalg.norm(ps[-1]-target)),points=ps.tolist(),scope='Analytic bone-capsule feasibility only; actual deformed skin and thumb contact still require native proof.')
(R/'results/nihang431-grip/finger-fit-study435.json').write_text(json.dumps(results,indent=2));print({k:dict(degrees=[round(a,1) for a in z['degrees']],min_radius=round(z['minimum_centerline_radius'],4),tip_error=round(z['tip_target_error'],4)) for k,z in results.items()})
