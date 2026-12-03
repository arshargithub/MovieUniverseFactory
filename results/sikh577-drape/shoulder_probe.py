"""Trace a visible sleeve defect back to the coarse donor faces in a matched camera."""
from pathlib import Path
import json,sys
import numpy as np
from PIL import Image,ImageDraw
n=int(sys.argv[1]);base=Path('.runtime/factory-native')/f'sikh552-rider-face-turban-c{n}-drape577-dress'
d=Path('results/sikh577-drape')/f'c{n}';d.mkdir(exist_ok=True)
def read(path):return json.loads(path.read_text())
pr=read(base/'patch-evidence.json')['details']['shoulder_probe_208']
rig=np.array(pr['matrix'])
posed=np.array([v['posed'] for v in pr['vertices']]);rest=np.array([v['rest'] for v in pr['vertices']])
rear=base.parent/(base.name[:-5]+'rear')
camera_source=rear if (rear/'frames.json').exists() else base.parent/'sikh552-rider-face-turban-c349-drape577-rear'
camera=np.array(read(camera_source/'frames.json')['frames'][0]['camera_matrix'])
project=np.linalg.inv(camera)@rig
p=posed@project[:3,:3].T+project[:3,3];depth=-p[:,2]
xy=np.column_stack((384+768*58/36*p[:,0]/depth,384-768*58/36*p[:,1]/depth))
im=Image.open(rear/'frame.png').convert('RGB') if (rear/'frame.png').exists() else Image.new('RGB',(768,768));draw=ImageDraw.Draw(im)
faces=[]
src=next(Path('.runtime/art-direction/sikh576-jacket/boho-top').glob('*.obj'))
for l in src.read_text().splitlines():
 if l.startswith('f '):faces.append([int(s.split('/')[0])-1 for s in l.split()[1:]])
triangles=np.array([(row[0],row[i],row[i+1]) for row in faces for i in range(1,len(row)-1)])
A,B,C=np.swapaxes(xy[triangles],0,1)
ac=A-C;bc=B-C;den=ac[:,0]*bc[:,1]-ac[:,1]*bc[:,0]
def nearest(x,y):
    delta=np.array([x,y])-C
    safe=np.where(abs(den)>1.e-6,den,1)
    u=(delta[:,0]*bc[:,1]-delta[:,1]*bc[:,0])/safe
    v=(ac[:,0]*delta[:,1]-ac[:,1]*delta[:,0])/safe
    ids=np.where((u>=0)&(v>=0)&(u+v<=1)&(abs(den)>1.e-6))[0]
    hits=[]
    for i in ids:
        tri=triangles[i];w=np.array([u[i],v[i],1-u[i]-v[i]])/depth[tri];w/=w.sum()
        hits.append((float(depth[tri]@w),int(i),tri,w,den[i]))
    return sorted(hits,key=lambda r:r[0])
anchor=np.array(pr['joints']['upperarm01.R']['rest'])
result=[]
for y in range(365,471,7):
 for x in range(350,491,7):
  hits=nearest(x,y)
  if hits:
   depth_value,i,tri,w,det=hits[0];at=rest[tri].T@w
   rgb=(230,170,0) if at[0]>anchor[0] else (0,190,240)
   draw.ellipse((x-1,y-1,x+1,y+1),fill=rgb)
   result.append([x,y,round(depth_value,4),i,[round(f,4) for f in at],int(np.sign(det))])
im.crop((220,310,560,540)).resize((680,460)).save(d/'shoulder-face-map.jpg')
(d/'shoulder-rays.json').write_text(json.dumps(dict(joints=pr['joints'],rows=result),separators=(',',':')))
