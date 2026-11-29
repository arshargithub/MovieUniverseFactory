"""Produce the director plate with the complete hem in every camera."""
from comparison import render, out
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
slug,cycle=sys.argv[1:];cycle=int(cycle)
turn=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
art=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
def fractional(im,box):
    return im.crop(tuple(round(v*s) for v,s in zip(box,(im.width,im.height)*2)))
refs=[fractional(turn,(.02,.005,.234,.999)),fractional(art,(.15,.064,.835,.56)),fractional(turn,(.245,.005,.47,.999))]
board=Image.new('RGB',(1260,1392),'#212832');d=ImageDraw.Draw(board)
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',20)
for r,(view,ref) in enumerate(zip(['front','left','profile'],refs)):
    for c,(im,label) in enumerate([(ref,'Front study' if r==0 else 'Approved portrait' if r==1 else 'Profile study'),(render('visibility149',149,view),'C149 · previous'),(render(slug,cycle,view),f'C{cycle} · revised')]):
        if c: im=im.crop((42,24,726,758))
        im.thumbnail((406,415),Image.Resampling.LANCZOS)
        x,y=c*420,r*464
        board.paste(im,(x+(420-im.width)//2,y+(415-im.height)//2));d.text((x+11,y+425),label,font=font,fill='white')
board.save(out/(slug+'-director.jpg'),quality=96)
render(slug,cycle,'front').save(out/(slug+'-frontal.png'))
