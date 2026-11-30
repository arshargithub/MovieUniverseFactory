"""Report actual lower-lock contrast alongside the source; exclude skin and the free edge."""
import json,sys
from pathlib import Path
import numpy as np
from mouth import REF,M,B,warp,frame
from overlay import edges,reference_outline
def measure(slug,cycle):
    before=frame('jawrelief561',185,'front')
    current=frame(slug,cycle,'front')
    y=np.arange(525,672)
    t=reference_outline(y)
    r={'purpose':'The bounds and tonal samples diagnose a solid-looking mass. They cannot independently pass the beard.','rows':{},'outline':{}}
    for key,im in [('frontal_study',warp(REF,M,B)),('before',before),('current',current)]:
        lum=np.array(im.convert('L'),float)
        r['rows'][key]={str(h):{'mean':round(lum[h-4:h+4,335:420].mean(),1),'low_high':np.rint(np.percentile(lum[h-4:h+4,335:420],[10,90])).astype(int).tolist()} for h in (560,590,620,640,660,674)}
        if key!='frontal_study':r['outline'][key]=round(abs(edges(im,y)-t).mean(),1)
    (Path(__file__).resolve().parent/f'values-{cycle}.json').write_text(json.dumps(r,indent=2)+'\n')
if __name__=='__main__':measure(sys.argv[1],int(sys.argv[2]))
