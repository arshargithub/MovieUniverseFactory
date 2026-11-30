"""A compact positive/current, unretouched, two-angle review plate."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
from mouth import frame,warp,REF,M,B
root=Path('results/sikh562-groom')
def build(slug,n):
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    board=Image.new('RGB',(940,682),'#202831');draw=ImageDraw.Draw(board)
    art=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
    W,H=art.size;art=art.crop((int(.16*W),int(.064*H),int(.84*W),int(.55*H)))
    tiles=[('Approved portrait',art,(0,0,art.width,art.height)),('Source-side three-quarter',frame(slug,n,'left'),(114,67,687,729)),
           ('Straight frontal',frame(slug,n,'front'),(85,50,678,731))]
    for i,(label,im,crop) in enumerate(tiles):
        draw.text((8+312*i,7),label,font=font,fill='white')
        im=im.crop(crop);im.thumbnail((305,373),Image.Resampling.LANCZOS);board.paste(im,(312*i+(312-im.width)//2,32))
    for i,(label,img) in enumerate([('Frontal study',warp(REF,M,B)),('Before · C185',frame('jawrelief561',185,'front')),(f'Current · C{n}',frame(slug,n,'front'))]):
        draw.text((8+312*i,419),label,font=font,fill='white')
        board.paste(img.crop((298,384,464,510)).resize((300,228),Image.Resampling.LANCZOS),(312*i+5,448))
    board.save(root/f'review-{n}.jpg',quality=96)
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]))
