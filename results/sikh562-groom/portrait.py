"""Produce a scale-matched portrait comparison and matched native angle plates."""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from mouth import frame,warp,REF,M,B
root=Path(__file__).resolve().parent
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',19)
def plate(name,cells,box,size):
    board=Image.new('RGB',((size[0]+8)*len(cells),size[1]+40),'#202831')
    draw=ImageDraw.Draw(board)
    for i,(label,pic) in enumerate(cells):
        x=i*(size[0]+8)+4;draw.text((x,6),label,fill='white',font=font)
        board.paste(pic.crop(box).resize(size,Image.Resampling.LANCZOS),(x,36))
    board.save(name,quality=97)
def build(slug,n):
    positive=warp(REF,M,B)
    new=frame(slug,n,'front')
    plate(root/f'front-{n}.jpg',[('Frontal study',positive),('Before · C185',frame('jawrelief561',185,'front')),(f'Current · C{n}',new)],(211,265,553,710),(342,445))
    plate(root/f'angles-{n}.jpg',[(label,frame(slug,n,v)) for v,label in [('left','Source-side three-quarter'),('front','Straight frontal'),('right','Opposite three-quarter'),('profile','True profile')]],(75,82,704,727),(309,317))
    plate(root/f'lower-{n}.jpg',[('Frontal study',positive),('Before · C185',frame('jawrelief561',185,'front')),(f'Current · C{n}',new)],(213,449,545,700),(326,246))
    new.save(root/f'frontal-{n}.png')
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]))
