"""Assemble labelled native stills at matched camera scale."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
root=Path('.runtime/factory-native')
D=Path('results/sikh553-rider-beard')
def frame(prefix,view):
    return root/f'sikh552-rider-face-turban-{prefix}-{view}'/'frame.png'
def board(dest,items,cols,width,crop=None):
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    pics=[]
    for path,label in items:
        im=Image.open(path).convert('RGB')
        if crop:im=im.crop(crop)
        pics.append((im,label))
    height=round(width*pics[0][0].height/pics[0][0].width)
    out=Image.new('RGB',(cols*width,(height+38)*((len(pics)+cols-1)//cols)),(31,37,45))
    draw=ImageDraw.Draw(out)
    for i,(im,label) in enumerate(pics):
        im.thumbnail((width,height),Image.Resampling.LANCZOS)
        x=i%cols*width;y=i//cols*(height+38)
        out.paste(im,(x+(width-im.width)//2,y+(height-im.height)//2))
        draw.text((x+9,y+height+8),label,font=font,fill='white')
    out.save(dest,quality=94)
if __name__=='__main__':
    prefix=sys.argv[1]
    board(D/(prefix+'-cheeks.jpg'),[(frame(p,'left'),label) for p,label in [('c19-jaw','Earlier cheek'),(prefix,'Rooted cheek')]],2,440,(245,322,574,565))
