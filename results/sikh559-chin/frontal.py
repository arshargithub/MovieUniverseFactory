"""Show the matched frontal study and the native chin, without retouching."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from compare import frame,OUT
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import warp,REF,M,B
slug,cycle=sys.argv[1],int(sys.argv[2])
study=warp(REF,M,B)
old=frame('outline558',174,'front')
new=frame(slug,cycle,'front')
sources=[(study,'Frontal study'),(old,'Previous · C174'),(new,f'Revised · C{cycle}')]
plate=Image.new('RGB',(990,483),'#202831')
draw=ImageDraw.Draw(plate)
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
for col,(img,label) in enumerate(sources):
    pic=img.crop((179,269,583,727))
    pic.thumbnail((322,415),Image.Resampling.LANCZOS)
    plate.paste(pic,(col*330+(330-pic.width)//2,37))
    draw.text((col*330+10,9),label,font=font,fill='white')
    extra=img.crop((321,443,451,513))
    plate.paste(extra,(col*330+(330-extra.width)//2,407))
plate.save(OUT/f'front-comparison-{cycle}.jpg',quality=96)
