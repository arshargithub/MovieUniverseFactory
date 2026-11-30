"""Compare the native frontal registration in regions unaffected by the hair edit."""
from pathlib import Path
import json,sys
import numpy as np
from mouth import frame,warp,REF,M,B
root=Path('results/sikh562-groom')
def check(slug,n):
    before=frame('jawrelief561',185,'front');after=frame(slug,n,'front')
    pos=warp(REF,M,B)
    a,b=[np.asarray(p.convert('RGB'),dtype=float) for p in (before,after)]
    protected={}
    for name,(x,y,r,t) in [('eyes',(300,307,455,361)),('nose bridge',(361,358,401,391)),('turban crown',(254,73,504,214))]:
        diff=np.abs(a[y:t,x:r]-b[y:t,x:r])
        protected[name]=dict(mean_rgb_difference=float(diff.mean()),p99=float(np.quantile(diff,.99)))
    mouths={}
    for key,im in [('study',pos),('before',before),('candidate',after)]:
        pp=np.array(im.convert('RGB'),float)
        mouths[key]={part:np.round(pp[y:t,x:r].mean((0,1)),1).tolist() for part,(x,y,r,t) in
                     [('shadowed_middle_upper_lip',(376,443,388,451)),('middle_lower_lip',(376,459,388,467))]}
    snap=lambda name,num:json.loads(Path(f'results/sikh552-head/{name}-c{num}-dress-run.json').read_text())['artifacts']
    src,new=snap('jawrelief561',185),snap(slug,n)
    def head(obj):return json.loads(Path(obj['snapshot']['path']).read_text())['Sikh rider head']['positions']
    same=head(src)==head(new)
    assert same
    (root/f'checks-{n}.json').write_text(json.dumps(dict(native=new['native'],same_native_head_positions=same,frontal_controls=protected,
        central_lip_rgb=mouths,limits='Colour samples describe visibility under this camera and light. They do not establish anatomical accuracy or acceptance.'),indent=2)+'\n')
if __name__=='__main__':check(sys.argv[1],int(sys.argv[2]))
