"""Displayable chronological batch sheet; no perceptual verdict."""
import json,sys
from pathlib import Path
from PIL import Image,ImageDraw
D=Path('results/nihang454-native-resume/repair375');i=int(sys.argv[1]);name='preview375_'+str(i);N=Path('.runtime/factory-native/leader454-c375-repair-'+name);r=json.loads((D/(name+'-recipe.json')).read_text());out=Image.new('RGB',(1080,944),(24,24,24));d=ImageDraw.Draw(out)
for j,f in enumerate(r['frames']):
 p=N/(f'frame-{f:04d}.png' if f!=333 else 'frame.png');im=Image.open(p).convert('RGB').resize((216,216));x=j%5*216;y=j//5*236;out.paste(im,(x,y+20));d.text((x+8,y+4),str(f),fill='white')
out.save(D/(f'batch{i}-inspection.jpg'),quality=94)
