"""Compare the same camera before/after; quantify visible change and outline drift."""
from pathlib import Path
import json
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,str(Path('results/sikh559-chin').resolve()))
from compare import frame
d=Path('results/sikh561-jaw-lock')
def inspect(slug,n):
    s={}
    for view in ['front','profile','left','right','low-frontal-worn','reveal']:
        old,new=[np.asarray(frame(a,b,view)).astype('int16') for a,b in [('graduated560',180),(slug,n)]]
        delta=np.abs(old-new).max(axis=2)
        def bounds(mask):
            y,x=np.nonzero(mask)
            return [int(x.min()),int(y.min()),int(x.max()),int(y.max())] if len(x) else []
        s[view]=dict(changed_8_levels=int((delta>=8).sum()),bounds=bounds(delta>=8))
        if view=='front':
            def outline(img):
                # Lower central rows with a dark beard against shoulders/backplate.
                a=[]
                for y in range(548,605):
                    xs=np.where(img[y,226:549].max(axis=1)<65)[0]
                    if len(xs):a.append((xs[0],xs[-1]))
                return np.array(a)
            before,after=outline(old),outline(new)
            if before.shape==after.shape:s[view]['max_lower_outline_shift_px']=int(np.abs(before-after).max())
    (d/f'controls-{n}.json').write_text(json.dumps(s,indent=2)+'\n')
if __name__=='__main__': inspect(sys.argv[1],int(sys.argv[2]))
