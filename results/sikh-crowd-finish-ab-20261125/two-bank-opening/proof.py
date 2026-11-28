"""Compare like-for-like native photography and build the short camera test."""
import hashlib
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
D=Path(__file__).resolve().parent.relative_to(Path.cwd())
P=D.parent
FONT=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',17)

def read(p):return json.loads(Path(p).read_text())
def write(name,v):(D/name).write_text(json.dumps(v,indent=2)+'\n')
def bind(p):
    p=Path(p)
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(path=str(p),sha256=h)
def rows(path):
    r=read(path);assert r['status']=='RETURNED'
    a=r['artifacts']['frames'];fp=Path(a['path']);assert bind(fp)==a
    out={}
    for v in read(fp):
        f=fp.parent/v['file'];assert bind(f)['sha256']==v['sha256']
        out[v['frame']]=(f,v)
    return out
def sheet(out,tiles,columns,w,h):
    board=Image.new('RGB',(w*columns,(h+31)*((len(tiles)+columns-1)//columns)),(20,23,28))
    g=ImageDraw.Draw(board)
    for i,(label,img) in enumerate(tiles):
        im=img.copy();im.thumbnail((w,h),Image.Resampling.LANCZOS)
        x=i%columns*w;y=i//columns*(h+31);board.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
        g.text((x+6,y+h+5),label,font=FONT,fill=(240,241,245))
    board.save(D/out,quality=94)
def check(all_frames=False):
    olddir=P/'quiet-edge/native96'
    old=rows(olddir/'load-run.json')|rows(olddir/'plant-run.json')
    new=rows(D/'load-run.json')
    if all_frames:new.update(rows(D/'plant-run.json')|rows(D/'matched-run.json'))
    keys=sorted(new);assert keys==(list(range(357,377)) if all_frames else [357,367,376])
    tests=[];tiles=[]
    for f in keys:
        orig,a=old[f];newpic,b=new[f]
        m1,m2=np.array(a['camera_matrix']),np.array(b['camera_matrix'])
        assert np.array_equal(m1[:,3],m2[:,3])
        # Rebuilding the held camera's orientation rounds float32 rotation coefficients.
        rotation_error=float(np.max(np.abs(m1[:3,:3]-m2[:3,:3])))
        assert rotation_error < 1e-6 and a['guard_facing'].keys()==b['guard_facing'].keys()
        errors=[];vertical_errors=[];visible=[]
        for k,prior in a['guard_facing'].items():
            curr=b['guard_facing'][k]
            assert {n:v for n,v in curr.items() if n!='camera_eye'}=={n:v for n,v in prior.items() if n!='camera_eye'}
            x,y,z=prior['camera_eye'];X,Y,Z=curr['camera_eye']
            errors.append(abs((X-x)*540-128))
            # Eye projection is serialized to four decimals, depth to three.
            vertical_errors.append(abs(Y-y)*960)
            assert vertical_errors[-1] < .097 and abs(Z-z)<.001001
            if 0<=X<=1:visible.append(k)
        assert max(errors)<.15,(f,errors)
        assert '0' in visible and '1' in visible
        im1=np.asarray(Image.open(orig).convert('RGB'),dtype='int16')
        im2=np.asarray(Image.open(newpic).convert('RGB'),dtype='int16')
        delta=np.abs(im1[:,:-128]-im2[:,128:])
        tests.append(dict(sikh=f+27,scene=f,original=bind(orig),shifted=bind(newpic),visible=visible,max_projection_error_px=round(max(errors),3),max_vertical_error_px=round(max(vertical_errors),3),max_rotation_coefficient_delta=rotation_error,overlap_mean_delta=float(np.mean(delta)),identical_actor_measurements=True))
    write('all-camera-checks.json' if all_frames else 'key-camera-checks.json',tests)
    for version,rd in [('Existing',old),('Left framing',new)]:
        for f in [357,367,376]:
            im=Image.open(rd[f][0]).convert('RGB');tiles.append((f'{version}  /  Sikh {f+27}',im))
    sheet('actual-camera-comparison.jpg',tiles,3,284,504)
    boxes=[]
    for f in ([357,360,363,366,369,372,375,376] if all_frames else keys):
        im=Image.open(new[f][0]).convert('RGB')
        boxes.append((f'Sikh {f+27}',im.crop((0,311,532,681))))
    sheet('performance-strip.jpg' if all_frames else 'key-detail.jpg',boxes,4 if all_frames else 3,300,211)
if __name__=='__main__':
    import sys
    check('--all' in sys.argv)
