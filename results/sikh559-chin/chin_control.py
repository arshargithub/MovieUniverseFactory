"""Register the retained bare-head proof to the native dressed profile."""
from pathlib import Path
import json
import sys
slug, cycle = (sys.argv[1], int(sys.argv[2])) if len(sys.argv) == 3 else ('chinroots559',176)
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from compare import OUT,frame
def load(p):return json.loads(Path(p).read_text())
parent=load('results/sikh552-head/c4-fit-run.json')['artifacts']['snapshot']['path']
bare=load(parent)['Sikh rider head']
candidate=load(f'results/sikh552-head/{slug}-c{cycle}-dress-run.json')['artifacts']['snapshot']['path']
assert bare['positions']==load(candidate)['Sikh rider head']['positions']
bounds=np.array(bare['bounds'])
scale=(bounds[:,2].max()-bounds[:,2].min())/3.82
cam=np.array(load('.runtime/factory-native/sikh552-rider-face-turban-c176-chinroots559-profile/frames.json')['frames'][0]['camera_matrix'])
center=bounds.mean(0)
location=(center-cam[:3,3])@cam[:3,:3]
pixel=768/(3.82*1.15)
center_out=np.array([384+pixel*location[0],384-pixel*location[1]])
bare_im=Image.open(load('results/sikh552-head/c4-profile-run.json')['artifacts']['frame']['path']).convert('RGB')
translation=384-center_out/scale
im=bare_im.transform((768,768),Image.Transform.AFFINE,(1/scale,0,translation[0],0,1/scale,translation[1]),Image.Resampling.BICUBIC)
new=frame(slug,cycle,'profile')
mask=np.array(im).astype(float)
skin=(mask[:,:,2]-mask[:,:,0])<8
points=[]
for y in range(413,623):
 xs=np.flatnonzero(skin[y,157:390])
 if len(xs):points.append((157+int(xs[0]),y))
over=new.copy();ImageDraw.Draw(over).line(points,fill='#4ee7c8',width=2)
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
plate=Image.new('RGB',(885,422),'#202831');d=ImageDraw.Draw(plate)
for i,(pic,label) in enumerate([(im,'Same fitted head'),(over,'Mint = underlying skin'),(new,f'C{cycle} · actual groom')]):
 plate.paste(pic.crop((157,318,423,704)).resize((266,386)),(i*295+12,34));d.text((i*295+12,8),label,font=font,fill='white')
plate.save(OUT/f'underlying-chin-{cycle}.jpg',quality=94)
