"""Orthographic fit views of the original evaluated CC0 skin and bike anchors in metres."""
import json
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
root=Path('results/sikh575-body')
cycle=int(sys.argv[1])
path=Path(f'.runtime/factory-native/sikh552-rider-face-turban-c{cycle}-shamla574-dress/patch-evidence.json')
donor=json.loads(path.read_text())['donor']
proof=donor['diagnostic']
vertices=np.array(proof['pose_surface']['points'])
faces=proof['pose_surface']['polygons']
views=[]
for label,direction in [('Side',(-1.,0.,.03)),('Front three-quarter',(-.7,-.7,.12))]:
    out=Image.new('RGB',(640,720),'#1e2831')
    pen=ImageDraw.Draw(out)
    face=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22)
    eye=np.array(direction);eye=eye/np.linalg.norm(eye)
    right=np.cross((0,0,1),eye);right/=np.linalg.norm(right);up=np.cross(eye,right)
    def project(p):
        p=np.asarray(p)-np.array([0,.10,1.02])
        return np.stack([320+345*p.dot(right),380-345*p.dot(up)],axis=-1)
    xy=project(vertices)
    z=vertices@eye
    # Each polygon is ordered by its mean camera depth; neutral matte
    # identifies this as an anatomical drawing, independent of the coat.
    light=np.array([-.6,-.4,1]);light=light/np.linalg.norm(light)
    for f in sorted(faces,key=lambda f:sum(z[j] for j in f)/len(f)):
        tri=vertices[f[:3]]
        n=np.cross(tri[1]-tri[0],tri[2]-tri[0]);n/=max(1e-8,np.linalg.norm(n))
        val=int(107+77*max(-.35,np.dot(n,light)))
        pen.polygon([tuple(xy[j]) for j in f],fill=(val,val+5,val+7))
    for x,y,z0 in ((.37,-.145,1.08),(-.37,-.145,1.08),(.27,-.16,.37),(-.27,-.16,.37),(0,.40,.85)):
        a,b=project((x,y,z0));r=5;pen.ellipse((a-r,b-r,a+r,b+r),outline='#ffba65',width=2)
    pen.text((22,20),label,fill='#ffffff',font=face)
    pen.text((22,675),'Bike landmarks  ·  handlebar, saddle and peg',fill='#ffba65',font=face)
    views.append(out)
board=Image.new('RGB',(1280,720))
for i,v in enumerate(views):board.paste(v,(640*i,0))
board.save(root/f'seated-pose-{cycle}.jpg',quality=95)
