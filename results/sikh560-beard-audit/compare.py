"""Match profile scale and retain an unmarked comparison for the local proof."""
import sys
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont
import numpy as np
D = Path('results/sikh560-beard-audit')
sys.path.insert(0,str(Path('results/sikh559-chin').resolve()))
from compare import frame
from scipy.ndimage import median_filter
BASE=Image.open('results/sikh555-rider/chinroots559-176-review/reference-and-native-profile.jpg').convert('RGB')
REF=BASE.crop((0,0,488,654))
OLD=frame('chinroots559',176,'profile').crop((145,59,633,713))
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',16)

def sheet(imgs,labels,path):
    out=Image.new('RGB',(322*len(imgs),352),'#202831')
    d=ImageDraw.Draw(out)
    for i,(im,name) in enumerate(zip(imgs,labels)):
        pic=im.crop((25,263,255,479)).resize((316,297),Image.Resampling.LANCZOS)
        out.paste(pic,(322*i+3,41))
        d.text((322*i+10,11),name,fill='white',font=font)
    out.save(D/path,quality=96)

if __name__=='__main__':
    if len(sys.argv)==1:
        sheet([REF,OLD],['Profile study','C176 · existing cheek'],'profile-audit.jpg')
    else:
        slug,n=sys.argv[1],int(sys.argv[2])
        new=frame(slug,n,'profile').crop((145,59,633,713))
        sheet([REF,OLD,new],['Profile study','C176 · before',f'C{n} · one-cheek trial'],f'cheek-{n}.jpg')
        # Report the first sustained darkening in two strips. Colour and light
        # differ between the studies, so do not use these crossings as a pass.
        report={}
        for label,im in [('guide',REF),('old',OLD),('trial',new)]:
            red=np.asarray(im)[:,:,0].astype(float)
            r={}
            for x,start in [(140,335),(160,327),(180,324),(195,331)]:
                strip=red[:,x-2:x+3].mean(1)
                ys=[y for y in range(start,406) if np.all(strip[y:y+4]<91)]
                r[x]=ys[0] if ys else None
            report[label]=r
        (D/f'edge-{n}.json').write_text(json.dumps(report,indent=2)+'\n')
