"""Review authenticated stills of the same native wearing state against their reference roles."""
import sys, json, math
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
from boards import board,refs
from movie_factory import production_knowledge as pk
from PIL import Image,ImageOps
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from trace_front import coords,silhouette,ANGLES
from temple_curves import profiles
import numpy as np
D=Path('results/sikh570-winding')
n=int(sys.argv[1])
folder=D/f'c{n}-winding'
folder.mkdir(exist_ok=True)
task='sikh552-rider-face-turban'
prefix=f'{task}-c{n}-ribbon570-'
art,portrait=refs()
def bind(path):
    p=Path(path); return dict(path=str(p),sha256=pk.file_hash(p))
def load(path):return json.loads(Path(path).read_text())
def save(path,value):path.write_text(json.dumps(value,indent=2)+'\n')
def rgb(path):return Image.open(path).convert('RGB')
source=load('results/sikh568-rider/c307-surface/technical.json')
candidate={'native':bind(Path('.runtime/factory-native')/(prefix+'dress')/'scene.blend')}
frames={}
views=[]
cells=['source','portrait_form','opposite_form','brow']
cid='two_view_fit'
def pair(name,rows,box,width,claimed):
    img=folder/(name+'.jpg')
    board(img,rows,box,width)
    candidate[name]=bind(img)
    views.append(dict(id=name,image=candidate[name],role='intended' if name in ['front','portrait','opposite'] else 'revealing',cells=[cid+':'+v for v in claimed]))
for k in ('front','left','right','rear','profile','covered','reveal'):
    r=load(Path('results/sikh552-head')/f'ribbon570-c{n}-{k}-run.json')
    assert r['status']=='RETURNED' and r['parent']==candidate['native']
    ims=r['artifacts']['frame']
    assert bind(ims['path'])==ims
    frames[k]=ims
def im(k):return rgb(frames[k]['path'])
guide=rgb('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png')
pair('front',[('Frontal reference',art),('Native winding',im('front'))],(98,14,657,725),455,['source','brow'])
pair('portrait',[('Original portrait',portrait),('Native winding',im('left'))],(71,12,685,720),424,['portrait_form'])
pair('opposite',[('Inferred opposite',ImageOps.mirror(portrait)),('Native opposite',im('right'))],(71,12,685,720),385,['opposite_form'])
pair('true_side',[('Reference side',ImageOps.pad(guide.crop((543,0,1086,724)),(768,768),color='#20242a')),('Native side',im('profile'))],(5,4,758,752),365,['opposite_form'])
pair('rear_worn',[('Turnaround rear',ImageOps.pad(guide.crop((1086,0,1629,724)),(768,768),color='#20242a')),('Native rear',im('rear')),('Released',im('reveal')),('Covered',im('covered'))],(5,4,758,752),275,cells)
pair('frontal_details',[('Frontal reference',art),('Native winding',im('front'))],(145,44,576,465),395,['source','brow'])
tips=lambda img,ref:[(a[-1,1:].mean(),a[-1,0]) for a in profiles(img,ref)]
width=lambda img,ref:np.ptp(coords(silhouette(img,ref))[abs(ANGLES)<=101,0])
errors=[math.dist(a,b) for a,b in zip(tips(art,True),tips(im('front'),False))]
entry=dict(native=candidate['native'],frames=frames,width_error_px=float(abs(width(art,True)-width(im('front'),False))),temple_error_px=errors)
save(folder/'technical.json',entry)
unit=load(D/'order.json')['units'][0]
rr=load('results/sikh568-rider/c307-surface/independent-input.json')['references']
save(folder/'independent-input.json',dict(domain=unit['target'],candidate=dict(version=f'C{n} continuous winding',artifacts=candidate),references=rr,views=views,criteria=[cid]))
print(entry['width_error_px'],errors)
