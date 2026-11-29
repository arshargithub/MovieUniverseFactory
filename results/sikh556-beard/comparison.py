"""Assemble the actual facial-hair views without flipping, relighting or retouching."""
from pathlib import Path
import json
import sys
from PIL import Image, ImageDraw, ImageFont
root=Path('results/sikh552-head')
out=Path('results/sikh556-beard')

def render(slug,n,view):
    data=json.loads((root/f'{slug}-c{n}-{view}-run.json').read_text())
    native=json.loads((root/f'{slug}-c{n}-dress-run.json').read_text())['artifacts']['native']
    assert data['parent']==native and data['status']=='RETURNED'
    return Image.open(data['artifacts']['frame']['path']).convert('RGB')

def make(slug,cycle):
    original=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
    w,h=original.size;original=original.crop((int(.16*w),int(.064*h),int(.84*w),int(.55*h)))
    side=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
    w,h=side.size;front=side.crop((int(.022*w),0,int(.233*w),h));profile=side.crop((int(.25*w),0,int(.47*w),h))
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
    board=Image.new('RGB',(960,1092),'#222934');draw=ImageDraw.Draw(board)
    for j,(view,ref,tag) in enumerate([('left',original,'Approved portrait'),('front',front,'Front study'),('profile',profile,'Profile study')]):
        for i,(im,label) in enumerate([(ref,tag),(render('visibility149',149,view),'Earlier groom'),(render(slug,cycle,view),'Revised groom')]):
            if i:im=im.crop((65,36,703,710))
            im.thumbnail((316,326),Image.Resampling.LANCZOS)
            x=320*i;y=364*j
            board.paste(im,(x+(320-im.width)//2,y+(326-im.height)//2));draw.text((x+10,y+335),label,fill='white',font=font)
    dest=out/f'{slug}-comparison.jpg';board.save(dest,quality=96);return dest
if __name__=='__main__':make(sys.argv[1],int(sys.argv[2]))
