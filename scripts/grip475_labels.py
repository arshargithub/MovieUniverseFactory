"""Diagnostic joint identifiers on actual context renders, not a surface proof."""
from pathlib import Path
import json,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path.cwd();D=R/'results/grip475-enclosing';O=D/'media';O.mkdir(exist_ok=True);x=json.loads((R/'.runtime/factory-native/grip475-c422-static475/grip475.json').read_text());font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',14)
for tag in ['L','LB']:
 p=R/'.runtime/factory-native'/f'grip475-c422-pose{tag}';meta=json.loads((p/'frames.json').read_text())[0];inv=np.linalg.inv(np.array(meta['camera_matrix']));im=Image.open(p/'frame.png').convert('RGB');d=ImageDraw.Draw(im)
 for i,ps in x['construction']['paths'].items():
  q=inv@np.r_[np.array(ps[-1]),1];u=(q[0]/.85+.5)*432;v=(.5-q[1]/.85)*432;colour={'1':'red','2':'lime','3':'cyan','4':'orange','5':'yellow'}[i];d.ellipse((u-3,v-3,u+3,v+3),fill=colour);d.text((u+4,v-8),i,font=font,fill=colour)
 im.save(O/f'c422-joints-{tag}.png')
 print(O/f'c422-joints-{tag}.png')
