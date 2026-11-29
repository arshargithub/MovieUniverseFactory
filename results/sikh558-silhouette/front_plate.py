from overlay import *
import sys
cycle,slug=int(sys.argv[1]),sys.argv[2]
ref=warp(REF,M,B);original=native(166,'skinroots166','front');new=native(cycle,slug,'front')
rows=np.arange(495,688);trace=reference_outline(rows)
image=Image.new('RGB',(1080,858),'#1d252c');d=ImageDraw.Draw(image)
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
for k,(im,title) in enumerate([(ref,'Registered frontal reference'),(original,'Previous · C166'),(Image.blend(ref,new,.5),'Revised over reference · 50/50'),(new,f'Revised · C{cycle}')]):
    im=im.copy()
    if k==2:
        e=ImageDraw.Draw(im)
        for color,edge in [('#44e4c7',trace),('#f8b755',median_filter(edges(new,rows),size=(7,1)))]:
            for side in [0,1]: e.line(list(zip(edge[:,side].tolist(),rows.tolist())),fill=color,width=2)
    crop=im.crop((160,151,598,729));crop.thumbnail((400,366),Image.Resampling.LANCZOS)
    col,row=k%2,k//2;x,y=col*540,row*422
    image.paste(crop,(x+(540-crop.width)//2,y+39));d.text((x+40,y+11),title,font=font,fill='white')
d.text((40,830),'Mint = reference hair mass     Amber = revised hair mass',font=font,fill='white')
image.save(D/f'frontal-{cycle}.jpg',quality=95)
