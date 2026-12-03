"""Illustrate exact surface distances beside the unmodified rear and root views."""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np


def rear_board(folder,images,evidence):
    w=530;h=490
    out=Image.new('RGB',(2*w,2*h),(30,34,38));draw=ImageDraw.Draw(out)
    bold=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',20)
    normal=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',17)
    for j,(k,label) in enumerate([('rear','Shoulder | as worn'),('root-detail','Sewn side | as worn'),('root-cutaway','Inspection | crown opened at attachment')]):
        x=(j%2)*w;y=(j//2)*h
        draw.text((x+12,y+8),label,font=bold,fill='white')
        im=ImageOps.contain(images[k],(w,h-40))
        out.paste(im,(x+(w-im.width)//2,y+39))
    x=w;y=h
    draw.text((x+12,y+8),'Measured clearance to the posed clothing',font=bold,fill='white')
    draw.text((x+12,y+43),'Each column runs across the same cotton panel.',font=normal,fill='white')
    draw.text((x+12,y+67),'Rows run from the sewn end to the hem.',font=normal,fill='white')
    d=np.array(evidence['actual_clothing_distances_m'])*1000
    v=np.clip(d/25,0,1)
    # Adjacent values remain separate. White is the farthest range.
    rgb=np.stack([42+193*v,120+116*v,130+110*v],axis=2).astype('uint8')
    out.paste(Image.fromarray(rgb).resize((285,298),Image.Resampling.NEAREST),(x+75,y+104))
    for v,label in [(0,'sewn end'),(25,'shoulder'),(55,'chest'),(77,'free hem')]:
        draw.text((x+367,y+102+int(v/77*285)),label,font=normal,fill='white')
    draw.text((x+16,y+418),'Teal  0 mm      Light grey  25 mm or more',font=normal,fill='white')
    closest=d[24:46].min(1)
    draw.text((x+16,y+447),f'Shoulder rows, nearest yarn  {closest.min():.1f}–{closest.max():.1f} mm',font=normal,fill='white')
    f=folder/'seam-shoulder.jpg';out.save(f,quality=94);return f
