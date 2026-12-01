"""Compare oriented image detail inside each wing. Never decide readiness from this metric."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
sys.path.insert(0,str(Path('results/sikh562-groom').resolve()))
from mouth import frame,warp,REF,M,B
D=Path(__file__).resolve().parent

def measure(im):
    img=np.asarray(im.convert('L'),float)
    dy,dx=np.gradient(gaussian_filter(img,.65))
    yy,xx=np.indices(img.shape)
    xx0=[315,325,340,355,370,382,396,410,425,440,451]
    lo=np.interp(xx,xx0,[465,458,450,442,437,437,437,444,450,459,466])
    hi=np.interp(xx,xx0,[444,436,428,421,417,421,417,421,428,438,445])
    # Read the interior only, away from the vermilion and outer silhouette.
    band=(yy>=hi+3)&(yy<=lo-3)&(img<98)
    result={}
    for k,mask,sign in [('viewer_left',(xx>324)&(xx<375),-1),('viewer_right',(xx>390)&(xx<445),1)]:
        ok=mask&band
        gx,gy=dx[ok],dy[ok];amp=np.hypot(gx,gy)
        theta=np.arctan2(abs(gx),abs(gy)+1.e-8)*180/np.pi
        direction=-np.sign(gx*gy)*sign
        result[k]={'downhill_share':round(float(np.average(direction>0,weights=amp)),3),
            'steep_detail_share_over_40_degrees':round(float(np.average(theta>40,weights=amp)),3)}
    return result
if __name__=='__main__':
    slug,n=sys.argv[1:]
    record={name:measure(im) for name,im in [('reference',warp(REF,M,B)),('before',frame('lowerattached562',219,'front')),('candidate',frame(slug,int(n),'front'))]}
    (D/f'strand-evidence-{n}.json').write_text(json.dumps(record,indent=2)+'\n')
    print(record)
