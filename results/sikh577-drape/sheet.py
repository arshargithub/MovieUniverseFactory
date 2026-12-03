from pathlib import Path
import sys
from PIL import Image,ImageDraw,ImageFont
c=int(sys.argv[1]);root=Path('.runtime/factory-native')
out=Path('results/sikh577-drape')/f'c{c}'
out.mkdir(exist_ok=True)
img=Image.new('RGB',(1080,754),(35,35,35));draw=ImageDraw.Draw(img)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',17)
views=[('front','Approach · f13'),('left','Stopped · f208'),('ref','Costume reference'),('right','Far-ear reach'),('high-rear','Mid-reach study · f111'),('rear','Nape and shoulder')]
for i,(view,label) in enumerate(views):
    path=Path('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png') if view=='ref' else root/f'sikh552-rider-face-turban-c{c}-drape577-{view}'/'frame.png'
    im=Image.open(path).convert('RGB')
    if view in ('front','left'):im=im.crop((168,0,600,768))
    im.thumbnail((355,340))
    x=i%3*360;y=i//3*376
    draw.text((x+10,y+4),label,font=font,fill='white');img.paste(im,(x+(360-im.width)//2,y+30))
img.save(out/'wardrobe.jpg',quality=94)
