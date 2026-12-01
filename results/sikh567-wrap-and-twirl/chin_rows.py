"""Compare occupied chin rows below the neckline in the same frontal registration."""
import sys
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
from boards import refs,view,np
import json
folder=Path('results/sikh567-wrap-and-twirl')
cycle=int(sys.argv[1]);slug=sys.argv[2]
def rows(img):
    a=np.array(img);dark=(a[:,:,0]<80)&(a[:,:,1]<68)&(a[:,:,2]<65)
    out={}
    for y in [665,675,685,695,705,710]:
        x=np.where(dark[y-1:y+2,271:488].mean(0)>.6)[0]+271
        out[y]=[int(x.min()),int(x.max())] if len(x) else None
    return out
data=dict(pixel_domain='Front common face scale. Only lower chin rows inside x=271..487. Lighting and thin flyaways affect threshold crossings.',source=rows(refs()[0]),earlier=rows(view(283,'front','twirlfollicleroot567')),current=rows(view(cycle,'front',slug)))
(folder/f'chin-rows-{cycle}.json').write_text(json.dumps(data,indent=2)+'\n')
print(data)
