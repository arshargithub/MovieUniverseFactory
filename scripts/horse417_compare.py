from pathlib import Path
import json,sys
from PIL import Image,ImageDraw
r=Path(__file__).resolve().parents[1];n=int(sys.argv[1]);run=json.loads((r/f'results/horse416/c{n}/side-run.json').read_text());p=r/'.runtime/factory-native'/run['id'];rows=json.loads((p/'frames.json').read_text());f=json.loads((r/f'results/horse416/c{n}/brief.json').read_text())['work_unit']['target_frame'];case=json.loads((r/f'results/horse416/c{n}/brief.json').read_text());casepath=next(k for k in case['source_bindings'] if k.startswith('results/horse417/cases/c'+str(n)));fieldcase=json.loads((r/casepath).read_text());
if fieldcase.get('previous_cages'):
 prevdir=(r/fieldcase['previous_cages']['path']).parent;prevside=prevdir.with_name(prevdir.name.replace('-apply','-side'));source=prevside/f'frame-{f:04d}.png'
else:
 source=r/'.runtime/factory-native/horse412-c279-side'/('frame.png' if f==339 else f'frame-{f:04d}.png') if f>=333 else r/'.runtime/factory-native/horse416-c297-side'/('frame.png' if f==316 else f'frame-{f:04d}.png')
a=Image.open(source);b=Image.open(p/'frame.png');o=r/f'results/horse416/c{n}';out=Image.new('RGB',(1000,570),'white');d=ImageDraw.Draw(out);
import numpy as np
z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');j=list(z['times']).index(f);cam=np.array(next(v for v in rows if v['frame']==f)['camera_matrix']);world=z['horse_world'][j];mean=z['posed'][j,np.array(fieldcase.get('primary_witnesses',[307,488,383]))].mean(0);co=np.linalg.inv(cam)@world@np.r_[mean,1];cx=480+co[0]/4.8*960;cy=480-co[1]/4.8*960;box=tuple(map(int,(cx-100,cy-110,cx+100,cy+90)))
for i,(label,im) in enumerate([(f'Original{f}',a),(f'Candidate{n}',b)]):
 im=im.crop(box).resize((480,438));out.paste(im,(i*500,40));d.text((i*500+15,15),label,fill='black')
d.text((15,505),'Matched frame/camera/light; diagnostic skin only, no motion approval.',fill='black');out.save(o/'target-comparison.jpg')
out=Image.new('RGB',(1500,380),'white');d=ImageDraw.Draw(out)
for i,q in enumerate(rows):
 im=Image.open(p/q['file']);im.thumbnail((295,345));out.paste(im,(i*300,25));d.text((i*300+10,5),str(q['frame']),fill='black')
out.save(o/'side-window.jpg');print(o/'target-comparison.jpg')
