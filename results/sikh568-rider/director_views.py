"""Export matched, phone-readable comparisons of the exact reviewed native."""
from lower import *
from boards import board,view,refs,ImageOps
from PIL import Image,ImageDraw,ImageFont
slug=sys.argv[1];n=int(sys.argv[2]);d=D/f'director-c{n}';d.mkdir(exist_ok=True)
front,hero=refs();actual=lambda k:view(n,k,slug)
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',20)
for k,r,label in [('front',front,'Frontal reference'),('left',hero,'Original portrait'),('right',ImageOps.mirror(hero),'Inferred opposite')]:
    panel=d/(k+'.jpg')
    board(panel,[(label,r),(f'Sikh rider | C{n}',actual(k))],(92,8,682,730),480)
    if k=='front':
        actual(k).save(d/'full-frontal.png')
        # Single large close-up reads on a phone. The reference comparison is separate.
        actual(k).crop((118,38,607,463)).save(d/'frontal-wrap.png')
board(d/'change.jpg',[('Previous render',view(297,'front','twirlreliefbasegatherfringelocksgrainarcbend567')),(f'Current C{n}',actual('front'))],(126,40,600,420),410)
