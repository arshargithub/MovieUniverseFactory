"""Present the actual photo and render at matching apparent crown widths."""
from pathlib import Path
import sys
from PIL import Image, ImageOps, ImageDraw, ImageFont
d=Path('results/sikh573-shamla')
n=int(sys.argv[1]);folder=d/f'c{n}-fit'
photo=ImageOps.mirror(Image.open('results/sikh572-shamla/director-photo.jpg').convert('RGB'))
front=Image.open(Path('.runtime/factory-native')/f'sikh552-rider-face-turban-c{n}-shamla573-front'/'frame.png').convert('RGB')
w,h=400,635; plate=Image.new('RGB',(2*w,h+40),'#26292d')
# The reference subject is at image right before mirroring.
for i,(im,x_mid,y_top,span) in enumerate([(photo,photo.width-(623+742)/2,105,119),(front,374,69,235)]):
    factor=206/span
    layer=im.resize((round(im.width*factor),round(im.height*factor)),Image.Resampling.LANCZOS)
    canvas=Image.new('RGB',(w,h),'#45484d')
    canvas.paste(layer,(round(w*.57-x_mid*factor),round(15-y_top*factor)))
    plate.paste(canvas,(i*w,40))
draw=ImageDraw.Draw(plate);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
draw.text((12,10),'Your photograph · mirrored',font=font,fill='white')
draw.text((w+12,10),f'Rider · C{n} · front',font=font,fill='white')
plate.save(folder/'director-front.jpg',quality=96)
