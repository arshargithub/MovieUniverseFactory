from pathlib import Path
import json
from PIL import Image,ImageDraw
import numpy as np
from argparse import ArgumentParser

def load(slug,cycle,angle):
    src=Path(f'results/sikh552-head/{slug}-c{cycle}-{angle}-run.json')
    item=json.loads(src.read_text());assert item['status']=='RETURNED'
    return Image.open(item['artifacts']['frame']['path']).convert('RGB')

def compare(slug,cycle):
    folder=Path('results/sikh557-inhouse')
    out=Image.new('RGB',(840,640),'#202731');draw=ImageDraw.Draw(out)
    diff={}
    for i,(angle,window) in enumerate([('front',(236,385,530,639)),('profile',(155,375,450,630))]):
        a=load('skinroots166',166,angle);b=load(slug,cycle,angle)
        for j,(img,label) in enumerate([(a,'C166'),(b,f'C{cycle}')]):
            out.paste(img.crop(window).resize((356,290)),(j*420,320*i))
            draw.text((14+j*420,295+i*320),f'{label} / {angle}',fill='white')
        delta=np.abs(np.asarray(a,dtype=float)-np.asarray(b,dtype=float)).mean(axis=2)
        diff[angle]=dict(change_above_brow=float(delta[:330].mean()),mean_lower_face=float(delta[442:560].mean()))
    out.save(folder/f'comparison-{cycle}.jpg',quality=94)
    (folder/f'comparison-{cycle}.json').write_text(json.dumps(diff,indent=2)+'\n')
if __name__=='__main__':
    import sys
    compare(sys.argv[1],int(sys.argv[2]))
