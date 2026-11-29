"""Compare the same native closeups with the facial-hair construction studies."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

OUT = Path('results/sikh559-chin')
BASE = Path('results/sikh555-rider/outline558-174-review')
RECORDS = Path('results/sikh552-head')


def frame(slug, cycle, view):
    run = json.loads((RECORDS / f'{slug}-c{cycle}-{view}-run.json').read_text())
    parent = json.loads((RECORDS / f'{slug}-c{cycle}-dress-run.json').read_text())['artifacts']['native']
    assert run['status'] == 'RETURNED' and run['parent'] == parent
    return Image.open(run['artifacts']['frame']['path']).convert('RGB')


def edge(patch, rows):
    dark = np.max(np.array(patch), axis=2) < 76
    return [int(np.flatnonzero(np.median(dark[y-2:y+3, :130],axis=0)>.5)[0]) for y in rows]


def run(slug,cycle,proof_only):
    # The acquired side plate shares the nose position and facial scale with
    # this native crop. Keep its coordinate system through all three columns.
    ref = Image.open(BASE/'reference-and-native-profile.jpg').crop((0,0,488,654))
    region=(145,59,633,713)
    before=frame('outline558',174,'profile').crop(region)
    after=frame(slug,cycle,'profile').crop(region)
    rows=[424,432,448,464,480,496,512,520,536,552,568,584]
    measures={name:edge(img,rows) for name,img in [('study',ref),('C174',before),('new',after)]}
    measures['native_rows']=[59+y for y in rows]
    def err(name):return float(np.mean(np.abs(np.subtract(measures[name],measures['study']))))
    measures['mean_profile_distance_px']={'C174':err('C174'),'new':err('new')}
    images=[ref,before,after]
    font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    def board(subjects,labels,filename,crop,size):
        canvas=Image.new('RGB',(size[0]*3,size[1]+41),'#202831')
        draw=ImageDraw.Draw(canvas)
        for i,(img,label) in enumerate(zip(subjects,labels)):
            pic=img.crop(crop).resize(size,Image.Resampling.LANCZOS)
            canvas.paste(pic,(size[0]*i,41))
            draw.text((size[0]*i+9,10),label,font=font,fill='white')
        canvas.save(OUT/filename,quality=95)
    board(images,['Profile study','Previous · C174',f'Revised · C{cycle}'],
          f'profile-{cycle}.jpg',(8,245,265,650),(310,488))
    if not proof_only:
        original = Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
        size=original.size
        art=original.crop(tuple(round(x*s) for x,s in zip((.16,.064,.84,.55),size*2)))
        obliques=[frame(s,c,'left').crop((188,165,650,728)) for s,c in [('outline558',174),(slug,cycle)]]
        scaled=[]
        for img in obliques:
            img.thumbnail((360,451),Image.Resampling.LANCZOS)
            tile=Image.new('RGB',(360,451),'#202831')
            tile.paste(img,((360-img.width)//2,(451-img.height)//2))
            scaled.append(tile)
        art.thumbnail((360,451),Image.Resampling.LANCZOS)
        panel=Image.new('RGB',(360,451),'#202831');panel.paste(art,((360-art.width)//2,0))
        board([panel,*scaled],['Painted direction','Previous · C174',f'Revised · C{cycle}'],
              f'oblique-{cycle}.jpg',(0,0,360,451),(360,451))
        old=frame('outline558',174,'front');new=frame(slug,cycle,'front')
        new.save(OUT/f'frontal-{cycle}.png')
        def visible_skin(img):
            pixels=np.asarray(img.crop((333,475,430,509)),dtype=float)
            return int(((pixels[:,:,0]>104)&(pixels[:,:,0]>1.45*pixels[:,:,2])&(pixels[:,:,1]>55)).sum())
        measures['skin_pixels_in_chin_window']={'C174':visible_skin(old),'new':visible_skin(new)}
        top=ImageChops.difference(old.crop((0,0,768,405)),new.crop((0,0,768,405)))
        measures['upper_face_difference_mean_0_255']=float(np.asarray(top).mean())
        def sides(im):
            a=np.array(im);dark=(a[:,:,0]<75)&(a[:,:,1]<75)&(a[:,:,2]<65)
            return np.array([[xs[0],xs[-1]] for row in dark[500:665] if len(xs:=np.flatnonzero(row))])
        measures['front_edge_change_median_px']=float(np.median(np.abs(sides(old)-sides(new))))
    (OUT/f'measures-{cycle}.json').write_text(json.dumps(measures,indent=2)+'\n')
    print(measures['mean_profile_distance_px'])

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('slug');a.add_argument('cycle',type=int);a.add_argument('--profile-only',action='store_true')
    n=a.parse_args();run(n.slug,n.cycle,n.profile_only)
