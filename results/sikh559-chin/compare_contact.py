"""Compare chin contact and the release edge in reference and each native proof."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from compare import OUT,BASE,frame
from scipy.ndimage import median_filter

slug,cycle=sys.argv[1],int(sys.argv[2])
src=Image.open(BASE/'reference-and-native-profile.jpg').convert('RGB').crop((0,0,488,654))
imgs=[src,frame('outline558',174,'profile').crop((145,59,633,713)),frame(slug,cycle,'profile').crop((145,59,633,713))]
board=Image.new('RGB',(960,402),'#202831')
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18);draw=ImageDraw.Draw(board)
for i,(im,name) in enumerate(zip(imgs,['Side study','C174',f'C{cycle}'])):
    pic=im.crop((14,335,217,576)).resize((308,366),Image.Resampling.LANCZOS)
    board.paste(pic,(320*i+6,36))
    draw.text((320*i+9,9),name,font=font,fill='white')
board.save(OUT/f'chin-close-{cycle}.jpg',quality=96)
