"""Matched crop of the regular and layer-ID renders, including colour-fit residuals."""
from pathlib import Path
import json
import numpy as np
from PIL import Image,ImageDraw
from plates import frame,folder,font
map_path=Path('.runtime/factory-native/sikh552-rider-face-turban-c184-jawowner561-dress/patch-evidence.json')
colors=json.loads(map_path.read_text())['reference_beard']['owner561']
names=list(colors)
palette=json.loads((folder/'display-palette.json').read_text());c=np.asarray([palette[n] for n in names],dtype=float)
canvas=Image.new('RGB',(860,348),'#1e242a');d=ImageDraw.Draw(canvas)
for i,(view,box) in enumerate([('profile',(215,375,407,567)),('right',(351,369,543,561))]):
    for j,(slug,n,title) in enumerate([('jawflow561',182,view+' · actual'),('jawowner561',184,view+' · layer ID')]):
        a=frame(slug,n,view).crop(box).resize((210,210),Image.Resampling.LANCZOS)
        x=(2*i+j)*215;canvas.paste(a,(x+2,31));d.text((x+4,5),title,font=font,fill='white')
for i,(name,rgb) in enumerate(zip(names,c)):
    row,col=divmod(i,3);x=col*283+5;y=251+row*23
    d.rectangle((x,y+2,x+13,y+15),fill=tuple(rgb.astype(int)))
    d.text((x+18,y),name.split(' | ')[1],fill='white')
canvas.save(folder/'layer-diagnosis.jpg',quality=96)
im=np.asarray(frame('jawowner561',184,'profile'),dtype=float)
rows=[]
for label,box in [('above',(292,425,310,439)),('junction',(292,448,313,468)),('jaw',(305,476,325,504)),('overlap',(284,522,309,548))]:
    x,y,r,b=box;patch=im[y:b,x:r].reshape(-1,3)
    distances=np.linalg.norm(patch[:,None,:]-c[None,:,:],axis=2)
    ix=distances.argmin(axis=1);good=distances.min(axis=1)<10
    counts=np.bincount(ix[good],minlength=len(names))
    rows.append(dict(patch=label,source_box=box,matched_fraction=round(float(good.mean()),3),counts={names[j]:int(v) for j,v in enumerate(counts) if v}))
(folder/'layer-samples.json').write_text(json.dumps(rows,indent=2)+'\n')
