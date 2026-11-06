"""Read-only skin-weight linearized controls; never native/art qualification."""
from pathlib import Path
import json,math
import numpy as np
x=json.load(open('.runtime/factory-native/grip501-c496-inspectGrip/hand501.json'));old=json.load(open('.runtime/factory-native/grip499-c482-gripTarget/power482.json'));B=x['bones'];M=np.array(x['rig_world']);Mi=np.linalg.inv(M);base={n:np.array(b['posed']) for n,b in B.items()};rest={n:np.array(b['rest_local']) for n,b in B.items()};basis={n:np.array(b['basis']) for n,b in B.items()};across=rest['finger2-1.L'][:3,3]-rest['finger5-1.L'][:3,3];across/=np.linalg.norm(across);long=rest['finger3-1.L'][:3,3]-rest['wrist.L'][:3,3];long/=np.linalg.norm(long);palm=-np.cross(across,long);palm/=np.linalg.norm(palm)
c=np.array(old['chosen']['joint_fit']['grip_centre']);axis=np.array([0.,0.,1.]);points=np.array([r['world'] for r in x['posed']]);rows=[]
def rotation(a):
 c,s=math.cos(a),math.sin(a);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
for label,pip,dip in [('retained',0,0),('terminal_open',0,-30),('redistributed',15,-30),('matched_neighbor_curve',10,-30)]:
 new={n:m.copy() for n,m in base.items()}
 for j,delta in [(2,pip),(3,dip)]:
  n=f'finger2-{j}.L';par=B[n]['parent'];sign=1 if np.cross(rest[n][:3,0],rest[n][:3,1])@palm>0 else -1
  new[n]=new[par]@np.linalg.inv(rest[par])@rest[n]@basis[n]@rotation(math.radians(delta)*sign)
 out=points.copy()
 for n in ['finger2-2.L','finger2-3.L']:
  T=M@new[n]@np.linalg.inv(base[n])@Mi;trans=points@T[:3,:3].T+T[:3,3];weights=np.array([r['weights'].get(n,0) for r in x['posed']]);out+=(trans-points)*weights[:,None]
 idx=np.array([sum(w for n,w in r['weights'].items() if n.startswith('finger2-'))>.55 for r in x['posed']]);d=out[idx]-c;sd=np.linalg.norm(d-np.outer(d@axis,axis),axis=1)-.010;rows.append(dict(control=label,index_penetration_mm=max(0.,float(-sd.min()))*1000,maximum_delta_mm=float(np.max(np.linalg.norm(out-points,axis=1)))*1000))
D=Path('results/grip501-form-diagnosis');(D/'PREDICTED499.json').write_text(json.dumps(dict(rows=rows,limits='Linearized skin-weight displacement on current evaluated surface; native uses dual-quaternion preserve-volume and mixed weights. This is a falsifier/prediction only; no native or visual qualification.'),indent=2)+'\n');print(rows)
