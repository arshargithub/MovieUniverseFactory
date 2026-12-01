"""Mark the actual portrait and native quarter on the same eye/nose grid."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
from boards import refs, view, Image, ImageDraw
out=Path('results/sikh567-wrap-and-twirl')
slug,n=sys.argv[1],int(sys.argv[2])
src=refs()[1]
native=view(n,'left',slug)
im=Image.new('RGB',(920,420))
for j,a in enumerate((src,native)):
    a=a.copy()
    dr=ImageDraw.Draw(a)
    for x in range(200,586,20):
        dr.line((x,460,x,731),fill='#666052',width=1)
        dr.text((x,458),str(x),fill='white',stroke_fill='black',stroke_width=1)
    for y in range(480,726,20):
        dr.line((165,y,610,y),fill='#666052')
        dr.text((173,y),str(y),fill='white',stroke_fill='black',stroke_width=1)
    im.paste(a.crop((164,316,624,736)),(j*460,0))
im.save(out/f'quarter-lines-{n}.jpg',quality=96)
