"""Compare fixed portrait areas in the same camera and original native scene."""
import sys,json
from pathlib import Path
import numpy as np
from comparison import render
slug,cy=sys.argv[1:];cy=int(cy)
report={}
for view in ('front','left','right','profile'):
    old=np.asarray(render('visibility149',149,view),dtype=float)
    new=np.asarray(render(slug,cy,view),dtype=float)
    report[view]={}
    for name,region in [('crown',(220,65,555,220)),('brow-and-eyes',(221,276,547,345))]:
        x,y,r,b=region;v=np.abs(old[y:b,x:r]-new[y:b,x:r])
        report[view][name]=dict(mean_channel_difference=float(v.mean()),p99=float(np.percentile(v,99)),units='0–255 per channel',rectangle=region)
Path('results/sikh556-beard',slug+'-continuity.json').write_text(json.dumps(report,indent=2)+'\n')
