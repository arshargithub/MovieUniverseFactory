from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import sys
d=Path('results/sikh564-crown');n=int(sys.argv[1]);slug=sys.argv[2]
folder=d/f'{slug}-{n}-review'
for label,view,title in [('front','front','Straight frontal'),('opposite','right','Opposite three-quarter'),('portrait','left','Portrait angle')]:
    path=Path('results/sikh563-groom/reference-pairs')/(label+'.png')
    native=Path(f'.runtime/factory-native/sikh552-rider-face-turban-c{n}-{slug}-{view}/frame.png')
    image=Image.open(path).convert('RGB')
    assert image.size==(1550,815)
    frame=Image.open(native);assert frame.size==(768,768)
    image.paste(frame,(782,47))
    draw=ImageDraw.Draw(image);draw.rectangle((782,0,1550,46),fill=image.getpixel((1548,3)))
    draw.text((794,8),f'C{n}   ·   {title}',font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',25),fill='white')
    folder.mkdir(exist_ok=True);image.save(folder/(label+'-pair.png'))
