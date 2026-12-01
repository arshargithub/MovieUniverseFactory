"""Retain the original floating-hair regression. Admit only pixels inside the pre-existing positive cloth contour in the hero camera."""
import sys,json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt,label
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import control,view
baseline='twirlreliefbase567'
hero=control()[1]
d=Path('results/sikh568-rider')
def measure(tag,n):
    report={}
    for k in ['front','left','right','profile','rear','reveal']:
        old=np.asarray(view(289,k,baseline),float)
        now=np.asarray(view(n,k,tag),float)
        bg=np.median(old[:,:18],axis=1,keepdims=True)
        delta=(distance_transform_edt(~(np.max(abs(old-bg),axis=2)>18))>26)&(np.max(abs(now-old),axis=2)>19)
        allowed=delta&hero if k=='left' else np.zeros_like(delta)
        labels,count=label(delta&~allowed)
        report[k]=dict(changed=int(delta.sum()),inside_requested_rear_slope=int(allowed.sum()),largest_unexplained=int(np.bincount(labels.ravel())[1:].max()) if count else 0)
    return dict(passed=all(x['largest_unexplained']<25 for x in report.values()),views=report)
if __name__=='__main__':
    tag,n=sys.argv[1],int(sys.argv[2])
    f=next(Path('results/sikh552-head').glob('*-c291-dress-run.json'))
    negative=measure(f.name.split('-c291-')[0],291)
    result=measure(tag,n)
    assert not negative['passed'] and result['passed'],(negative,result)
    (d/f'negative-space-{n}.json').write_text(json.dumps(dict(positive=result,known_bad=negative),indent=2)+'\n')
