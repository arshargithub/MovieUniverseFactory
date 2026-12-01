"""Check each terminal and the rooted upper lip separately in actual final camera frames."""
import sys,json
from pathlib import Path
import numpy as np
from PIL import Image
d=Path('results/sikh567-wrap-and-twirl')
control='twirlreliefbasegatherfringelocksgrainarcbend567'
slug,n=sys.argv[1],int(sys.argv[2])
boxes={'front':[(282,439,310,474),(458,439,485,473),(317,414,447,448)],
       'left':[(374,428,410,472),(518,427,545,473),(406,410,517,449)],
       'right':[(211,432,245,473),(361,431,396,474),(248,407,355,451)]}
def camera(tag,cy,k):
    p=Path('.runtime/factory-native')/f'sikh552-rider-face-turban-c{cy}-{tag}-{k}/frame.png'
    return np.asarray(Image.open(p).convert('RGB'),dtype=float)
out={}
for k,regions in boxes.items():
    diff=np.abs(camera(control,297,k)-camera(slug,n,k))
    for label,(x,y,u,v) in zip(('left_end','right_end','root'),regions):
        q=diff[y:v,x:u]
        out[k+'_'+label]=dict(mean=float(q.mean()),p99=float(np.quantile(q,.99)),over8=float((q.max(axis=2)>8).mean()))
passed=all(c['mean']<1. and c['p99']<6. and c['over8']<.008 for c in out.values())
(d/f'frozen-wings-{n}.json').write_text(json.dumps(dict(passed=passed,views=out),indent=2)+'\n')
print(n,passed,'Worst mean',round(max(c['mean'] for c in out.values()),3),'Worst p99',max(c['p99'] for c in out.values()))
sys.exit(0 if passed else 2)
