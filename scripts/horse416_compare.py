from pathlib import Path
import sys,json
from PIL import Image,ImageDraw,ImageFont
r=Path(__file__).resolve().parents[1];cycle=int(sys.argv[1]);d=json.loads((r/f'results/horse416/c{cycle}/brief.json').read_text());f=d['work_unit']['target_frame'];o=r/f'results/horse416/c{cycle}';q=r/f'.runtime/factory-native/horse416-c{cycle}-side';font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',19);im=Image.new('RGB',(940,535),'#eeeeee');draw=ImageDraw.Draw(im)
paths=[r/'.runtime/factory-native/horse412-c279-side'/('frame.png' if f==339 else f'frame-{f:04d}.png'),q/'frame.png']
for i,p in enumerate(paths):
 a=Image.open(p).convert('RGB').crop((345,230,575,465)).resize((440,450));im.paste(a,(i*470+15,45));draw.text((i*470+15,12),'Original source' if i==0 else f'Cycle{cycle} counterfactual',font=font,fill='black')
draw.text((15,505),f'Frame{f}; same camera/light; diagnostic clay only',font=font,fill='black');im.save(o/'target-comparison.jpg')
# Complete claimed side window, no target approval from this contact sheet.
frames=list(range(f-1,f+4));sheet=Image.new('RGB',(1500,320),'white')
for i,n in enumerate(frames):
 p=q/('frame.png' if n==f else f'frame-{n:04d}.png');a=Image.open(p).convert('RGB').resize((300,300));sheet.paste(a,(i*300,20));ImageDraw.Draw(sheet).text((i*300+5,2),str(n),fill='black')
sheet.save(o/'side-window.jpg')
