"""Review the worn mouth and beard at identical crop, followed by three actual native angles."""
from pathlib import Path
import sys
from PIL import Image,ImageDraw,ImageFont
from mouth import frame,REF,M,B,warp
D=Path(__file__).resolve().parent
def build(slug,cycle):
    W=1200;o=Image.new('RGB',(W,714),'#1e252c');d=ImageDraw.Draw(o)
    f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22)
    sub=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    pictures=[('Before · C185',frame('jawrelief561',185,'front')),('Frontal study',warp(REF,M,B)),(f'Current · C{cycle}',frame(slug,cycle,'front'))]
    for i,(label,pic) in enumerate(pictures):
        x=400*i+5;d.text((x+8,7),label,font=f,fill='white')
        o.paste(pic.crop((205,364,555,712)).resize((385,381),Image.Resampling.LANCZOS),(x,40))
    for i,(v,name) in enumerate([('left','Painted portrait angle'),('profile','True profile'),('right','Opposite three-quarter')]):
        pic=frame(slug,cycle,v);x=400*i+5
        d.text((x+8,436),name,font=sub,fill='#e0e9ef')
        # Use one common display scale for each angle. Keep the full outline
        # of the turban, nose, lower lip and chin in the review.
        r=pic.crop((75,36,704,710));r.thumbnail((382,241),Image.Resampling.LANCZOS)
        o.paste(r,(x+(385-r.width)//2,466))
    o.save(D/f'director-{cycle}.jpg',quality=96)
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]))
