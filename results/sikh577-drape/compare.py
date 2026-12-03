"""One frozen before/after with matched camera and scale in each column."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
cycle=int(sys.argv[1])
root=Path('.runtime/factory-native')
sheet=Image.new('RGB',(1200,872),(27,30,34));draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',20)
small=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)
for row,(rev,slug) in enumerate([(339,'jacket576'),(cycle,'drape577')]):
    for col,(camera,heading) in enumerate([('front','Riding · source f13'),('right','At the tuck · source f208'),('rear','Raised shoulder and nape · f208')]):
        x=col*400;y=row*435
        im=Image.open(root/f'sikh552-rider-face-turban-c{rev}-{slug}-{camera}'/'frame.png').convert('RGB')
        if camera=='front':im=im.crop((168,0,600,768))
        im.thumbnail((396,374));sheet.paste(im,(x+(400-im.width)//2,y+58))
        draw.text((x+8,y+7),heading,font=font,fill='white')
        draw.text((x+8,y+33),('Earlier' if row==0 else 'Current')+f' · C{rev}',font=small,fill='#dad4c8')
dest=Path('results/sikh577-drape')/f'c{cycle}';dest.mkdir(exist_ok=True)
sheet.save(dest/'before-after.jpg',quality=95)
