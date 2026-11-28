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

def traces(p):
    receipt=read(p)
    src=receipt['artifacts']['patch']
    assert bind(src['path'])==src
    patch=read(src['path'])
    clothes={r['frame']:r for r in patch['traced_cloth']['frames']}
    contacts={r['frame']:r for r in patch['foot_clearance']['frames']}
    motion={}
    for f,row in contacts.items():
        c=clothes[f]
        sh=np.mean([c['left_shoulder'],c['right_shoulder']],axis=0)
        motion[f]=dict(waist=c['waist'][0],shoulders=float(sh[0]),right=row['ankles'][1][0],left=row['ankles'][0][0],sole=row['sole_height_over_road'],hips=row['hip_center'],ankles=row['ankles'],overlap=row['overlapping_triangle_pairs'])
    for m in motion.values():
        for k in ('right','left','waist','shoulders'):
            m[k+'_cm']=round(100*(m[k]-motion[357][k]),3)
    return motion

def compare(all_frames=False):
    baseline=P/'receiving-step'
    prior=traces(baseline/'step-run.json')
    cur=traces(D/'step-run.json')
    frames=rows(D/'load-run.json')
    if all_frames:frames.update(rows(D/'plant-run.json')|rows(D/'matched-run.json'))
    old={}
    for r in ['load','plant','matched']:old.update(rows(baseline/(r+'-run.json')))
    tests=[]
    for f,(pic,b) in sorted(frames.items()):
        oldpic,a=old[f]
        assert np.allclose(a['camera_matrix'],b['camera_matrix'],atol=1e-6,rtol=0)
        assert len(b['guard_facing'])==10
        assert all(a['guard_facing'][k]==b['guard_facing'][k] for k in a['guard_facing'] if k!='0'),f
        x=np.asarray(Image.open(oldpic).convert('RGB')).astype('int16')
        y=np.asarray(Image.open(pic).convert('RGB')).astype('int16')
        diff=np.mean(abs(x-y),axis=-1)
        tests.append(dict(sikh=f+27,frame=f,original=bind(oldpic),revised=bind(pic),actor_and_contact=cur[f],average_difference=float(diff.mean()),target_difference=float(diff[327:667,145:357].mean()),gaze_error=b['guard_facing']['0']['degrees_to_rider']))
    pairs=[]
    for label,images in [('Before',old),('Revised',frames)]:
        for f in [362,367,369,373,376]:
            tile=Image.open(images[f][0]).convert('RGB').crop((143,326,365,667))
            pairs.append((f'{label}  /  Sikh {f+27}',tile))
    sheet('weight-comparison.jpg',pairs,5,210,322)
    endpoint=max(float(np.max(np.abs(np.array(cur[f][k])-prior[f][k]))) for f in [357,405] for k in ['hips','ankles','shoulders','waist'])
    # These are source-space tests of the narrow trial; they cannot qualify the image.
    conditions=dict(unchanged_marks=endpoint<.001,quiet_placement=4<cur[367]['right_cm']<8,
        landing_together=cur[367]['shoulders_cm']>2 and cur[367]['waist_cm']>2,
        foot_gather_visible=cur[373]['left_cm']>1,short_counterbalance=min(r['shoulders_cm'] for f,r in cur.items() if f<=369)>-3.5,
        right_foot_planted=max(cur[f]['sole'][1] for f in range(367,377))<.003,
        swing_complete_by_cut=max(cur[376]['sole'])<.003,
        no_double_float=max(min(r['sole']) for r in cur.values())<.003,
        no_intersecting_shoes=not any(r['overlap'] for r in cur.values()))
    def tilt(run):
        patch=read(read(run)['artifacts']['patch']['path'])
        seq=[q for q in patch['traced_cloth']['frames'] if 357<=q['frame']<=376]
        delta=np.array([np.subtract(q['right_shoulder'],q['left_shoulder']) for q in seq])
        return float(np.ptp(np.degrees(np.arctan2(delta[:,2],delta[:,0]))))
    def head(readings):
        return np.array([readings[f][1]['guard_facing']['0']['camera_eye'][:2] for f in sorted(frames)])*np.array([540.,960.])
    old_head,new_head=head(old),head(frames)
    motion=dict(previous_head_span_px=float(np.ptp(old_head[:,0])),revised_head_span_px=float(np.ptp(new_head[:,0])),
                previous_shoulder_roll_span_deg=tilt(baseline/'step-run.json'),revised_shoulder_roll_span_deg=tilt(D/'step-run.json'),
                revised_vertical_head_span_px=float(np.ptp(new_head[:,1])),
                max_facing_error_deg=max(abs(r['gaze_error']) for r in tests))
    from sash import angle
    for label, data in [('previous',old),('revised',frames)]:
        values=[angle(*data[f]) for f in sorted(frames)]
        motion[label+'_sash_rock_deg']=float(np.ptp(values))
    conditions['quieter_visible_sash']=motion['revised_sash_rock_deg'] < motion['previous_sash_rock_deg']
    conditions['quiet_head_in_photography']=motion['revised_head_span_px']<.5*motion['previous_head_span_px']
    conditions['quiet_shoulder_line']=motion['revised_shoulder_roll_span_deg']<.5*motion['previous_shoulder_roll_span_deg']
    conditions['looks_toward_rider']=motion['max_facing_error_deg']<7
    print('Projected carriage',motion,flush=True)
    for k in ['right','left']:
        n=1 if k=='right' else 0
        slip=max(float(np.linalg.norm(np.array(cur[f]['ankles'][n])[:2]-cur[f-1]['ankles'][n][:2])) for f in range(358,406) if max(cur[f-1]['sole'][n],cur[f]['sole'][n])<.004)
        conditions[k+'_near_ground_motion_below_15mm']=slip<.015
    write('all-checks.json' if all_frames else 'early-checks.json',dict(exposures=tests,criteria=conditions,motion=motion,endpoint_error_metres=endpoint,baseline=prior,trial=cur))
    print(conditions)
    print({f:[cur[f][q+'_cm'] for q in ['right','waist','shoulders']] for f in [357,362,367,369,373,376]})

if __name__=='__main__':
    import sys
    compare('--all' in sys.argv)
