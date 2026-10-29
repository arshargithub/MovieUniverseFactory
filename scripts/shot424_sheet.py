import sys,json
from pathlib import Path
from PIL import Image,ImageDraw
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();c=Controller(R,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');runs=Bridge(c).runs(s);which=sys.argv[1];items=[]
for name,run in runs.items():
 if which not in name or run['status']!='RETURNED' or 'frames' not in run['artifacts']:continue
 for row in json.load(open(R/run['artifacts']['frames']['path'])):
  p=(R/run['artifacts']['frames']['path']).parent/row['file'];items.append((row['frame'],p,name))
items=sorted({f:(f,p,n) for f,p,n in items}.values());out=R/'results/shot424'/f'c{s["cycle"]}'/'sheets';out.mkdir(exist_ok=True)
for i in range(0,len(items),15):
 group=items[i:i+15];im=Image.new('RGB',(5*216,3*408),'#ddd');d=ImageDraw.Draw(im)
 for j,(f,p,n) in enumerate(group):
  a=Image.open(p).convert('RGB');a.thumbnail((216,384));x=j%5*216;y=j//5*408;im.paste(a,(x,y+24));d.text((x+4,y+6),str(f),fill='black')
 q=out/f'{which}-{i//15:02d}.jpg';im.save(q,quality=94);print(q)
