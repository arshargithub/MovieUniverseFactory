"""Read-only native-weight approximation for a bounded thumb pad roll."""
from pathlib import Path
import json,math,numpy as np
x=json.load(open('.runtime/factory-native/grip501-c496-inspectGrip/hand501.json'));q=json.load(open('.runtime/factory-native/grip499-c482-gripTarget/power482.json'))['chosen'];B=x['bones'];M=np.array(x['rig_world']);Mi=np.linalg.inv(M);base={n:np.array(b['posed']) for n,b in B.items()};r={n:np.array(b['rest_local']) for n,b in B.items()};basis={n:np.array(b['basis']) for n,b in B.items()};across=r['finger2-1.L'][:3,3]-r['finger5-1.L'][:3,3];across/=np.linalg.norm(across);long=r['finger3-1.L'][:3,3]-r['wrist.L'][:3,3];long/=np.linalg.norm(long);palm=-np.cross(across,long);palm/=np.linalg.norm(palm);points=np.array([v['world'] for v in x['posed']]);c=np.array(q['joint_fit']['grip_centre']);rows=[]
def rot(a,axis):
 c,s=math.cos(a),math.sin(a)
 return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]]) if axis=='X' else np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
for thumb in [0,10]:
 new={n:m.copy() for n,m in base.items()}
 for n,delta,axis in [('finger2-2.L',10,'X'),('finger2-3.L',-30,'X'),('finger1-3.L',thumb,'Y')]:
  par=B[n]['parent'];sgn=1 if axis=='Y' or np.cross(r[n][:3,0],r[n][:3,1])@palm>0 else -1;new[n]=new[par]@np.linalg.inv(r[par])@r[n]@basis[n]@rot(math.radians(delta)*sgn,axis)
 out=points.copy()
 for n in ['finger2-2.L','finger2-3.L','finger1-3.L']:
  T=M@new[n]@np.linalg.inv(base[n])@Mi;v=points@T[:3,:3].T+T[:3,3];weight=np.array([p['weights'].get(n,0) for p in x['posed']]);out+=(v-points)*weight[:,None]
 row=dict(thumb_roll_degrees=thumb)
 for i in [1,2]:
  sel=np.array([sum(w for n,w in p['weights'].items() if n.startswith(f'finger{i}-'))>.55 for p in x['posed']]);d=out[sel]-c;row[f'digit{i}_predicted_penetration_mm']=max(0.,float(- (np.linalg.norm(d[:,:2],axis=1)-.01).min()))*1000
 rows.append(row)
Path('results/grip501-form-diagnosis/THUMB_ROLL_PREDICTION.json').write_text(json.dumps(dict(rows=rows,method='Fixed10degree distal thumb roll toward index. Measured pad-normal misalignment37.62degrees supports direction; no broad search. Linearized skin only, native skin and actual visible form still veto.'),indent=2)+'\n');print(rows)
