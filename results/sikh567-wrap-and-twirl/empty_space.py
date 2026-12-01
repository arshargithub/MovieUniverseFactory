"""Regression control for new geometry outside the exposed head at every studio angle."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.ndimage import distance_transform_edt, label
from PIL import Image
folder=Path('results/sikh567-wrap-and-twirl')
slug,n=sys.argv[1],int(sys.argv[2])
def array(tag,k,c):
    p=Path('.runtime/factory-native')/f'sikh552-rider-face-turban-c{c}-{tag}-{k}/frame.png'
    return np.asarray(Image.open(p).convert('RGB'),dtype=float)
out={}
for k in ('front','left','right','profile','rear','reveal'):
    old=array('twirlreliefbase567',k,289)
    now=array(slug,k,n)
    sky=np.median(old[:,:18],axis=1,keepdims=True)
    subject=np.max(abs(old-sky),axis=2)>18.
    available=(distance_transform_edt(~subject)>26.)
    delta=(np.max(abs(now-old),axis=2)>19.)&available
    groups,count=label(delta)
    size=int(np.bincount(groups.ravel())[1:].max()) if count else 0
    out[k]=dict(connected_pixels=size,unexpected_pixels=int(delta.sum()))
passed=all(v['connected_pixels']<25 for v in out.values())
(folder/f'empty-space-{n}.json').write_text(json.dumps(dict(passed=passed,angles=out),indent=2)+'\n')
print(n,passed,out)
sys.exit(0 if passed else 2)
