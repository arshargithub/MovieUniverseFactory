import sys,json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'results/sikh565-crown')
from boards import refs,view,board
D=Path('results/sikh570-winding')
ref,portrait=refs()
old=lambda k:view(307,k,'meridians568')
new=lambda k:view(315,k,'ribbon570')
board(D/'frontal-comparison.jpg',[('Frontal reference',ref),('Retained head | C307',old('front')),('Winding trial | C315',new('front'))],(110,22,625,510),354)
board(D/'portrait-comparison.jpg',[('Original portrait',portrait),('Retained head | C307',old('left')),('Winding trial | C315',new('left'))],(83,19,655,574),354)
board(D/'temple-closeup.jpg',[('Reference | viewer left',ref),('C307',old('front')),('C315',new('front'))],(182,348,287,492),250)
a=np.asarray(old('front'),int);b=np.asarray(new('front'),int)
regions={'mouth_moustache':(320,420,455,493),'lower_beard':(319,505,461,626),'nose':(359,350,416,407)}
changes={}
for name,(x,y,r,bottom) in regions.items():
    delta=np.abs(a[y:bottom,x:r]-b[y:bottom,x:r]);changes[name]=dict(mean_absolute=float(delta.mean()),p99=float(np.percentile(delta,99)))
(D/'protected-pixels.json').write_text(json.dumps(changes,indent=2)+'\n')
