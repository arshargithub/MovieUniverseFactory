"""Actual returned frame sheets; no selection or perceptual PASS inference."""
import json,sys
from pathlib import Path
from PIL import Image,ImageDraw
from movie_factory.production_knowledge import file_hash
R=Path.cwd();D=R/'results/grip476-moving';kind=sys.argv[1];n=json.loads((D/f'RENDER_{kind.title()}.json').read_text())['cycle'];O=D/'media/dense-review';O.mkdir(exist_ok=True)
for chunk in range(8):
 p=R/f'.runtime/factory-native/grip476-c{n}-{kind}{chunk:02d}';m=p/'frames.json'
 if not m.exists():continue
 rows=json.loads(m.read_text());w,h=(216,384) if kind=='film' else (288,288);sheet=Image.new('RGB',(w*4,(h+24)*4),'#181818');draw=ImageDraw.Draw(sheet)
 for i,r in enumerate(rows):
  q=p/r['file'];assert file_hash(q)==r['sha256'];im=Image.open(q).convert('RGB');im.thumbnail((w,h));x=(i%4)*w;y=(i//4)*(h+24);sheet.paste(im,(x,y+24));draw.text((x+6,y+5),str(r['frame']),fill='white')
 sheet.save(O/f'{kind}-{chunk:02d}.jpg',quality=94)
 print(kind,chunk,rows[0]['frame'],rows[-1]['frame'])
