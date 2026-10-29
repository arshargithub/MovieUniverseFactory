"""Matched original/current visual evidence; no artistic scoring."""
from pathlib import Path
import json,sys,numpy as np
from PIL import Image,ImageDraw
r=Path(__file__).resolve().parents[1];n=int(sys.argv[1]);o=r/f'results/horse416/c{n}';case=json.loads((r/f'results/horse417/cases/c{n}.json').read_text());f=case['target_frame'];z=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');j=list(z['times']).index(f);p=z['posed'][j,case['primary_witnesses']].mean(0);outcome=[]
for view in (sys.argv[2:] or ['side','front','reverse']):
 native=r/f'.runtime/factory-native/horse416-c{n}-{view}';rows=json.loads((native/'frames.json').read_text());row=next(x for x in rows if x['frame']==f);M=np.linalg.inv(np.array(row['camera_matrix']))@z['horse_world'][j];q=M@np.r_[p,1];cx=480+q[0]*200;cy=480-q[1]*200;box=tuple(map(int,(cx-110,cy-100,cx+110,cy+120)));before=r/f'.runtime/factory-native/horse412-c279-{view}'/('frame.png' if f==339 else f'frame-{f:04d}.png');after=native/'frame.png';a=Image.open(before);b=Image.open(after);canvas=Image.new('RGB',(1000,550),'white');d=ImageDraw.Draw(canvas)
 for col,(label,img) in enumerate([(f'Original {f}',a),(f'Current {f} — cycle {n}',b)]):canvas.paste(img.crop(box).resize((480,480)),(col*500,35));d.text((col*500+12,10),label,fill='black')
 d.text((12,522),f'{view}: matched native camera/light; chest-form check only, full action and coat remain open.',fill='black');canvas.save(o/f'{view}-comparison.jpg');outcome.append(dict(view=view,box=list(box),before=str(before.relative_to(r)),after=str(after.relative_to(r))))
(o/'comparison-sources.json').write_text(json.dumps(outcome,indent=2)+'\n');print('Wrote actual three-view comparisons',n,f)
