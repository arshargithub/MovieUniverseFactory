"""Scientific orthographic cage projections from retained measured arrays.

No inferred old-pose result, Blender render, subdivision or repaired art.
"""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[2];O=R/'results/horse409'
with np.load(R/'.runtime/factory-native/sikh374-appearance-c124-inspect/horse-form374.npz',allow_pickle=False) as z:a={k:z[k].copy() for k in z.files}
with np.load(R/'.runtime/factory-native/sikh386-appearance-c193-source/anatomy386-source.npz',allow_pickle=False) as z:b={k:z[k].copy() for k in z.files}
W,H=480,390;FONT=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',16);SMALL=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',13)
raw=a['mesh'];faces=a['triangles'];inside=(raw[:,1]<-.1)&(raw[:,1]>-1.35)&(raw[:,2]>.7)&(raw[:,2]<1.95)&(abs(raw[:,0])<.36)
faces=faces[inside[faces].all(1)]
names=a['group_names'].tolist();weights=a['weights'];arm=weights[:,[i for i,n in enumerate(names) if n.startswith(('DEF-upper_arm','DEF-forearm','DEF-shoulder'))]].sum(1)
Y0,Y1,Z0,Z1=-1.35,-.05,.65,2.0

def panel(p,title,weighted=False):
 im=Image.new('RGB',(W,H),'#eff0f2');d=ImageDraw.Draw(im)
 xy=np.c_[(p[:,1]-Y0)/(Y1-Y0)*(W-32)+16,(Z1-p[:,2])/(Z1-Z0)*(H-67)+39]
 for tri in faces[np.argsort(p[faces,0].mean(1))]:
  pts=p[tri];normal=np.cross(pts[1]-pts[0],pts[2]-pts[0]);length=np.linalg.norm(normal)
  if length<1e-10:continue
  light=abs(float(normal@np.array([.8,-.35,.5])/length));shade=.45+.5*light
  if weighted:
   f=float(np.clip(arm[tri].mean(),0,1));color=np.array([52,118,184])*(1-f)+np.array([226,115,58])*f;color=(color*shade).astype(int)
  else:color=(np.array([185,173,157])*shade).astype(int)
  d.polygon([tuple(xy[i]) for i in tri],fill=tuple(color))
 d.text((12,10),title,font=FONT,fill='#15171a');d.text((12,H-21),'Horse-local coordinates; measured cage, no subdivision',font=SMALL,fill='#343a40')
 return im
canvas=Image.new('RGB',(960,780),'white')
for i,(f,shape,title) in enumerate([(333,'raw','Original raw shape · apex333'),(333,'flat','Flattened shape · apex333'),(339,'raw','Original raw shape · descent339'),(339,'flat','Flattened shape · descent339')]):
 p=b['source'][np.where(b['times']==f)[0][0]] if shape=='raw' else a['posed_'+str(f)]
 canvas.paste(panel(p,title),(i%2*W,i//2*H))
canvas.save(O/'retained-shape-phase-controls.png')
p=a['posed_339'];panel(p,'Descent339 · blue torso / orange limb weights',True).save(O/'retained-weight-map.png')
