"""One matched crop per source, with the rest of the actor untouched."""
from pathlib import Path
import runpy
from PIL import Image, ImageDraw
c=runpy.run_path('results/sikh560-beard-audit/compare.py')
imgs=[c['REF'],c['OLD']]
for slug,n in [('slope560',179),('graduated560',180)]:
    imgs.append(c['frame'](slug,n,'profile').crop((145,59,633,713)))
labels=['Profile reference','Original groom · C176','First cheek test · C179','Graduated cheek · C180']
canvas=Image.new('RGB',(712,634),'#202831')
d=ImageDraw.Draw(canvas)
for i,(im,label) in enumerate(zip(imgs,labels)):
    x,y=356*(i%2),317*(i//2)
    pic=im.crop((15,259,259,454)).resize((348,278),Image.Resampling.LANCZOS)
    canvas.paste(pic,(x+4,y+34))
    d.text((x+11,y+7),label,fill='white',font=c['font'])
canvas.save(c['D']/'cheek-progression.jpg',quality=96)
