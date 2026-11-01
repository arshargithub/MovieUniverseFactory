"""Contact sheets from actual admitted frames only; no visual verdict."""
import json,sys
from pathlib import Path
from PIL import Image,ImageDraw
from movie_factory.production_workflow import Controller
R=Path.cwd();D=R/'results/nihang457-articulation';s=Controller(R,'.runtime/factory-entry.sqlite3').state('sikh335-supporting-appearance');n=s['cycle'];name=sys.argv[1];base=R/'.runtime/factory-native'/f'leader457-c{n}-{name}';rows=json.loads((base/'frames.json').read_text());w,h=Image.open(base/rows[0]['file']).size
for i,start in enumerate(range(0,len(rows),6)):
 sheet=Image.new('RGB',(3*w,2*(h+24)),(25,25,25));draw=ImageDraw.Draw(sheet)
 for j,row in enumerate(rows[start:start+6]):
  im=Image.open(base/row['file']).convert('RGB');assert im.size==(w,h);x=j%3*w;y=j//3*(h+24);sheet.paste(im,(x,y+24));draw.text((x+8,y+5),f'{n} {name} / source '+str(row['frame']),fill='white')
 path=D/f'c{n}-{name}-{i}.jpg';sheet.save(path);print(path.relative_to(R))
