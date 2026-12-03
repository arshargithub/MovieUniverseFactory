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


def section_board(folder, images, evidence, frames=None):
    sections=evidence['evaluated_sections']
    w,h=500,475
    out=Image.new('RGB',(2*w,2*h),(25,30,37));d=ImageDraw.Draw(out)
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',17)
    bold=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',20)
    for col,(name,view,label) in enumerate([('shoulder','rear','Released on the loaded shoulder'),('far_ear','ear-covered','Wrapped end above the opposite ear')]):
        x=col*w
        d.text((x+12,9),label,font=bold,fill='white')
        im=ImageOps.contain(images[view],(w-12,h-40));out.paste(im,(x+(w-im.width)//2,35))
        s=sections[name];(xmin,xmax),(ymin,ymax)=s['ranges']
        if frames is not None:
            # Project the measured sheet intersections onto a copy of the worn
            # view. The adjacent unmarked evidence remains separately archived.
            matrix=np.linalg.inv(np.array(frames[view]['frames'][0]['camera_matrix'])) @ np.array(evidence['crown_local_to_world'])
            lens=70. if name=='shoulder' else 69.
            for seg in s['paths'].get('shamla',[]):
                points=np.ones((2,4));points[:,s['axis']]=s['level']
                points[:,s['axes']]=seg
                eye=points@matrix.T
                if np.any(eye[:,2]>=0):continue
                px=im.width*(.5+eye[:,0]/(-eye[:,2])*lens/36.)
                py=im.height*(.5-eye[:,1]/(-eye[:,2])*lens/36.)
                d.line([(x+(w-im.width)//2+xx,35+yy) for xx,yy in zip(px,py)],fill='#f3be41',width=2)
        scale=min((w-92)/(xmax-xmin),(h-100)/(ymax-ymin))
        ox=x+(w-(xmax-xmin)*scale)/2;oy=h+52
        d.text((x+12,h+4), 'Evaluated vertical section' if name=='shoulder' else 'Evaluated horizontal section',font=bold,fill='white')
        colors={'head':'#dda579','crown':'#98a8df','garment':'#dcd3be','leather':'#bc926f','shamla':'#f3be41'}
        for tag in colors:
            for line in s['paths'].get(tag,[]):
                xy=[(ox+(a-xmin)*scale,oy+(ymax-b)*scale) for a,b in line]
                d.line(xy,fill=colors[tag],width=3 if tag=='shamla' else 2)
        ley=h*2-35
        for k,title in ([('shamla','Shamla'),('garment','Coat'),('leather','Leather')] if name=='shoulder' else [('shamla','Shamla'),('crown','Turban'),('head','Head')]):
            d.line((x+11,ley,x+36,ley),fill=colors[k],width=4)
            d.text((x+42,ley-10),title,font=font,fill='white');x+=125
    path=folder/'native-sections.jpg';out.save(path,quality=95);return path
