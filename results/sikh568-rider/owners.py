from pathlib import Path
import json,sys
from ctypes import CDLL,c_void_p
import numpy as np
from PIL import Image,ImageDraw
d=Path('results/sikh568-rider')
run=next(Path('.runtime/factory-native').glob('*c305-lapcontrol568-dress/visible-surfaces.npz'))
src=np.load(run);labels=list(src['labels']);print(labels)
raster=CDLL('/private/tmp/mf567-fit.dylib').project;ptr=lambda a:a.ctypes.data_as(c_void_p)
for k in ('front','left','rear','profile','right'):
    path=next(Path('.runtime/factory-native').glob('*c304-sewnturn568-'+k+'/frames.json'))
    cam=np.array(json.loads(path.read_text())['frames'][0]['camera_matrix'])
    z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i');sets=[]
    for i,n in enumerate(labels):
        pos=src['p'+str(i)].astype(float);tri=np.ascontiguousarray(src['f'+str(i)])
        p=(pos-cam[:3,3])@cam[:3,:3]*(768/(3.82*1.15));p[:,0]+=384;p[:,1]=384-p[:,1];p=np.ascontiguousarray(p)
        raster(ptr(p),ptr(tri),len(tri),i*1000000,ptr(z),ptr(ids),768,768)
    owner=ids//1000000;np.savez_compressed(d/('owners-'+k+'.npz'),ids=ids,depth=z)
    actual=Image.open(path.parent/'frame.png').convert('RGB');rgb=np.asarray(actual).copy()
    for i,n in enumerate(labels):
        if 'registered upper' in n:
            rgb[owner==i]=[252,131,66];print(k,'extra lap visible pixels',int((owner==i).sum()))
        if 'folded top return' in n:rgb[owner==i]=[125,240,112]
    im=Image.fromarray(rgb);im=im.crop((116,30,620,539));im.thumbnail((330,332));im.save(d/('owners-'+k+'.jpg'))
