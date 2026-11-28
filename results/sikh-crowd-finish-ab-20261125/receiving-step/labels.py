"""Collect the actual metadata gutters at the weight transfer and outgoing cut."""
from pathlib import Path
import subprocess

from PIL import Image
from proof import D,read,sheet,write,bind

def collect():
    cache = Path('.runtime/art-direction/dressed-weight112')
    tiles = []
    clips = {'crowd-clearance-numbered': [34, 43, 44],
             'sikh-full-numbered': [394, 403, 404],
             'weight-comparison-numbered': [0, 20, 59]}
    for name, indices in clips.items():
        meta = read(D / (name + '.metadata.json'))
        width,height = meta['picture_size']
        for index in indices:
            path = cache / (name + '-' + str(index) + '.png')
            subprocess.run(['ffmpeg','-v','error','-y','-i',str(D/(name+'.mp4')),
                            '-vf',f'select=eq(n\\,{index}),crop={width}:{meta["gutter_pixels"]}:0:{height}',
                            '-frames:v','1',str(path)],check=True)
            tiles.append((f'{name} / {index}',Image.open(path).convert('RGB')))
    sheet('label-check.jpg',tiles,2,540,78)

if __name__=='__main__':collect()
