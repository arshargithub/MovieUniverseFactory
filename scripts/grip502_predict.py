"""Fixed anatomical redistribution control predictions, not a contact optimizer."""
import json,math,numpy as np
from pathlib import Path
x=json.load(open('.runtime/factory-native/grip502-c503-inspectGrip/anatomy502.json'));B=x['posed_bones'];M=np.array(x['rig_world']);Mi=np.linalg.inv(M);P=np.array([v['world'] for v in x['posed']['vertices']]);old={n:np.array(b['matrix']) for n,b in B.items()};rest={n:np.array(b['rest']) for n,b in B.items()};base={n:np.array(b['basis']) for n,b in B.items()};across=rest['finger2-1.L'][:3,3]-rest['finger5-1.L'][:3,3];long=rest['finger3-1.L'][:3,3]-rest['wrist.L'][:3,3];palm=-np.cross(across,long);palm/=np.linalg.norm(palm);c=np.array([7.00996231722146,-28.971664576853552,5.45599365234375]);axis=np.array([0.,0.,1.]);radius=.01

def rot(a):
 c,s=math.cos(a),math.sin(a);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
controls=dict(root_led=dict(deltas=[20,-10,-20],thumb=20),root_led_mild=dict(deltas=[10,-10,-10],thumb=15),root_led_wrist=dict(deltas=[20,-10,-20],thumb=0,wrist=10))
rows=[]
for label,recipe in controls.items():
 new={n:m.copy() for n,m in old.items()}
 if recipe.get('wrist'):
  t=math.radians(recipe['wrist']);cw,sw=math.cos(t),math.sin(t);A=np.array([[cw,-sw,0],[sw,cw,0],[0,0,1.]])
  wr=(M@old['wrist.L'])[:3,3];T=np.eye(4);T[:3,:3]=A;T[:3,3]=wr-A@wr
  for n in new:new[n]=Mi@T@M@new[n]

 for i in range(1,6):
  for j in range(1,4):
   n=f'finger{i}-{j}.L';par=B[n]['parent'];delta=recipe['deltas'][j-1] if i>1 else recipe['thumb'] if j==3 else 0;sign=1 if np.cross(rest[n][:3,0],rest[n][:3,1])@palm>0 else -1
   new[n]=new[par]@np.linalg.inv(rest[par])@rest[n]@base[n]@rot(math.radians(delta)*sign)
 out=P.copy()
 for n in B:
  if n not in new:continue
  T=M@new[n]@np.linalg.inv(old[n])@Mi;trans=P@T[:3,:3].T+T[:3,3];weights=np.array([v['weights'].get(n,0) for v in x['posed']['vertices']]);out+=(trans-P)*weights[:,None]
 per={}
 for i in range(1,6):
  mask=np.array([sum(w for n,w in v['weights'].items() if n.startswith(f'finger{i}-') and n.endswith('.L'))>.55 for v in x['posed']['vertices']]);d=out[mask]-c;sd=np.linalg.norm(d-np.outer(d@axis,axis),axis=1)-radius;per[i]=dict(penetration_mm=max(0.,float(-sd.min()))*1000,near_gap_mm=float(np.abs(sd).min())*1000)
 rows.append(dict(control=label,recipe=recipe,predicted_contact=per))
Path('results/grip502-fist/PREDICTION.json').write_text(json.dumps(dict(controls=rows,limits='Evaluated-source weighted delta approximation; not native dual-quaternion result, art success or optimizer. Fixed full-hand anatomical redistribution hypothesis.'),indent=2)+'\n');print(rows)
