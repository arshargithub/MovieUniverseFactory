"""Display the untouched camera frames and two closer garment inspections at one revision."""
from pathlib import Path
import sys
from PIL import Image,ImageDraw,ImageFont
cycle=int(sys.argv[1])
d=Path('results/sikh576-jacket')
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',24)
sub=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18)
plate=Image.new('RGB',(1200,1080),(24,28,32));draw=ImageDraw.Draw(plate)
for i,(view,label,extra) in enumerate([('front','Both hands on the bars','Approach camera · source frame 13'),('left','Reaching for the tuck','Stopped camera · source frame 208'),('right','Left shoulder and cuff','Inspection angle · source frame 208'),('rear','Collar and sling from behind','Reverse inspection · source frame 208')]):
    f=Path(f'.runtime/factory-native/sikh552-rider-face-turban-c{cycle}-jacket576-{view}/frame.png')
    img=Image.open(f).convert('RGB')
    img=img.crop((168,0,600,768)) if i<2 else img
    img.thumbnail((575,465),Image.Resampling.LANCZOS)
    x=i%2*600;y=i//2*540
    plate.paste(img,(x+(600-img.width)//2,y+68))
    draw.text((x+22,y+8),label,font=font,fill=(239,235,225))
    draw.text((x+22,y+40),extra,font=sub,fill=(190,192,189))
plate.save(d/f'jacket-{cycle}-views.jpg',quality=95)
