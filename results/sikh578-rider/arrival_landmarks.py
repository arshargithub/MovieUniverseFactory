"""Register the illustrative mask and real mounted shot at the eyes and side of the crown."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageOps
D=Path('results/sikh578-rider')
concept=Image.open('.runtime/art-direction/series01-sikh257/sikh-moonlit-concept-v01.png').convert('RGB')
shot=Image.open('.runtime/factory-native/sikh552-rider-face-turban-c396-mounted578-covered/frame.png').convert('RGB')
ref=concept.crop((370,265,610,605)).resize((350,475))
actual=shot.crop((278,140,462,400)).resize((350,475))
out=Image.new('RGB',(700,475));out.paste(ref);out.paste(actual,(350,0))
draw=ImageDraw.Draw(out)
for left in (0,350):
    for k in range(0,350,25):
        draw.line((left+k,0,left+k,475),fill=(132,104,85),width=1)
        draw.text((left+k+2,4),str(k),fill='white')
    for k in range(25,475,25):
        draw.line((left,k,left+350,k),fill=(132,104,85),width=1)
        draw.text((left+3,k),str(k),fill='white')
out.save(D/'arrival-registration-source.jpg',quality=93)
