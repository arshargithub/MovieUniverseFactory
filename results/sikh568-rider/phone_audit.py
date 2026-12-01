"""Make the stopped frontal comparison legible at mobile width."""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'results/sikh565-crown')
from boards import refs,view
d=Path('results/sikh568-rider')
ref=refs()[0];keep=view(307,'front','meridians568');trial=view(309,'front','skinseat568')
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',20)
out=Image.new('RGB',(780,814),'#20242a');draw=ImageDraw.Draw(out)
for col,title,im in [(0,'Frontal reference',ref),(1,'Retained render · C307',keep)]:
 x=390*col;draw.text((x+8,7),title,font=font,fill='white');img=im.crop((105,23,603,714));img.thumbnail((385,478));out.paste(img,(x+(390-img.width)//2,39))
for col,title,im in [(0,'Reference · viewer-left temple',ref),(1,'Later fit test · C309',trial)]:
 x=390*col;draw.text((x+8,535),title,font=font,fill='white')
 cut=im.crop((147,274,318,485));cut.thumbnail((370,235))
 cut=cut.resize((197,244),Image.Resampling.LANCZOS);out.paste(cut,(x+(390-cut.width)//2,569))
out.save(d/'frontal-audit-phone.jpg',quality=95)
