"""Scientific depth projection of inert OBJ data; no native scene or asset edit."""
import numpy as np
from PIL import Image,ImageDraw
from pathlib import Path
P=np.array([[float(x) for x in l.split()[1:4]] for l in Path('.runtime/assets/grip502-smithsonian/right-hand.obj').read_text().splitlines() if l.startswith('v ')])
print('vertices',len(P),'bounds',P.min(0),P.max(0))
im=Image.new('RGB',(1500,650),'#fafafa');d=ImageDraw.Draw(im);d.text((12,12),'Source geometry diagnostic only: Smithsonian CC0 closed-grip cast. Axes in native OBJ units.',fill='black')
for k,(a,b,c) in enumerate([(0,1,2),(0,2,1),(1,2,0)]):
 lo=P[:,[a,b]].min(0);hi=P[:,[a,b]].max(0);scale=min(450/(hi[0]-lo[0]),530/(hi[1]-lo[1]));q=np.rint((P[:,[a,b]]-lo)*scale).astype(int);q[:,1]=560-q[:,1];q[:,0]+=k*500+25;dep=(P[:,c]-P[:,c].min())/np.ptp(P[:,c]);order=np.argsort(dep)
 for i in order:
  shade=int(210-160*dep[i]);x,y=q[i];d.point((x,y),fill=(shade,shade,shade))
 for t in range(6):
  x=k*500+25+t*90;d.line((x,50,x,580),fill='#ccddee',width=1)
 d.text((k*500+20,600),f'{"XYZ"[a]} horizontal: {lo[0]:.1f} to {hi[0]:.1f}; {"XYZ"[b]} vertical: {lo[1]:.1f} to {hi[1]:.1f}',fill='black')
im.save('results/grip502-fist/research/source-projections.png')
