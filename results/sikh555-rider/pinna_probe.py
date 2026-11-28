"""Count pixels in the native camera-ray ear ID test, including its positive control."""
from PIL import Image
import numpy as np

def extent(path):
    rgb=np.asarray(Image.open(path).convert('RGB'),dtype=int)
    r,g,b=rgb.transpose(2,0,1)
    mask=(r-g>52)&(b-g>36)&(r>105)&(b>100)
    y,x=np.where(mask)
    return dict(pixels=int(len(x)),bounds=[int(x.min()),int(y.min()),int(x.max()),int(y.max())] if len(x) else None)

def review_plate(folder,image_for,registered=False):
    from PIL import ImageDraw,ImageFont
    low=Image.open(image_for('low-frontal-worn')).convert('RGB')
    marked=Image.open(image_for('pinna-worn-worst')).convert('RGB');assert low.size==marked.size==(768,768)
    orig=Image.open(image_for('reveal')).convert('RGB')
    checks=['pinna-bare-control','pinna-worn-worst','pinna-worn-reveal','pinna-worn-side']
    large=Image.new('RGB',(1024,800),(31,37,45))
    d=ImageDraw.Draw(large);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',16)
    for i,(pic,title) in enumerate([(low,'Worn, low frontal angle'),(orig,'Worn, reveal lighting')]):
        large.paste(pic.resize((512,512),Image.Resampling.LANCZOS),(i*512,0));d.text((8+i*512,516),title,font=font,fill='white')
    for i,(name,label) in enumerate(zip(checks,['Bare ear control','Low front','Reveal angle','Right side'])):
        pic=Image.open(image_for(name)).convert('RGB');piece=pic.crop((194,270,580,465)).resize((256,130),Image.Resampling.LANCZOS)
        x=i*256;large.paste(piece,(x,555));d.text((x+6,692),label,font=font,fill='white')
    # Full-scale crops, published independently of what verdict they might support.
    region=extent(image_for('pinna-worn-worst'))['bounds']
    if region:
        x0,y0,x1,y1=region
        for i,x in enumerate([x0,x1]):
            cx=min(704,max(64,x));cy=(y0+y1)//2
            small=low.crop((cx-42,cy-34,cx+42,cy+34))
            large.paste(small,(i*150+5,729))
        label='Crops from the ordinary oblique render at native pixel scale' if registered else 'Crops from the ordinary low-front render at native pixel scale'
        d.text((310,751),label,font=font,fill='white')
    if registered:
        # Annotate the figures at pixel scale. The annotation must hold for
        # positive and negative exposure results, with no inferred verdict.
        d.text((8,714),'Pink marks the same ear-region skin in all four controls.',font=font,fill='white')
        if region:
            d.text((310,776),'Registered ear ID and ordinary render share the camera at upper left.',font=font,fill='white')
        else:
            d.text((8,753),'The ordinary render at upper left shares the camera of the first two controls.',font=font,fill='white')
    dest=folder/'worn-and-ear-controls.jpg';large.save(dest,quality=94);return dest
