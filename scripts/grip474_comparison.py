"""Arrange actual frame303renders; no retouching or implied motion proof."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path.cwd();D=R/'results/grip474-low-arm';O=D/'media';O.mkdir(exist_ok=True)
font='/System/Library/Fonts/Supplemental/Arial.ttf';f=ImageFont.truetype(font,20);small=ImageFont.truetype(font,17)
cols=[('416 | rejected wrist','spear473-r1-c416','plantL','plantLB'),('418 | rejected open hand','grip474-c418','poseL','poseLB'),('419 | latest static target','grip474-c419','poseL','poseLB')]
im=Image.new('RGB',(1296,970),'#121925');d=ImageDraw.Draw(im);d.text((18,10),'Ground strike | frame 303 | STATIC PROGRESS ONLY | no motion/production pass',font=f,fill='white')
for c,(label,prefix,v1,v2) in enumerate(cols):
 x=c*432;d.text((x+12,48),label,font=f,fill='#e3d2a4')
 for j,view in enumerate([v1,v2]):
  p=R/'.runtime/factory-native'/f'{prefix}-{view}'/'frame.png';a=Image.open(p).convert('RGB');assert a.size==(432,432);im.paste(a,(x,82+j*440))
d.text((18,940),'Same303target; left/reverse diagnostic camera rules. Camera aim can shift with hand shape; no pixel-error claim.',font=small,fill='#ced6e2');im.save(O/'grant474-progress.jpg',quality=94)
print(O/'grant474-progress.jpg')
