"""Freeze paired comparison plates from the admitted endpoint render."""
import json,sys,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
from movie_factory import production_knowledge as pk

n=int(sys.argv[1]);d=Path('results/sikh574-cloth');folder=d/f'c{n}-pattern';folder.mkdir(exist_ok=True)
def load(p):return json.loads(Path(p).read_text())
def bind(p):return dict(path=str(p),sha256=hashlib.sha256(Path(p).read_bytes()).hexdigest())
def write(name,item):(folder/name).write_text(json.dumps(item,indent=2)+'\n')
def run(name):return load(Path('results/sikh552-head')/f'shamla574-c{n}-{name}-run.json')
def pic(p):return Image.open(p).convert('RGB')
def plate(name,items):
    w,h=450,500; im=Image.new('RGB',(w*len(items),h+38),'#26282a')
    pen=ImageDraw.Draw(im);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
    for i,(caption,p) in enumerate(items):
        p=ImageOps.contain(p,(w,h),Image.Resampling.LANCZOS);im.paste(p,(w*i+(w-p.width)//2,38+(h-p.height)//2))
        pen.text((w*i+10,8),caption,fill='white',font=font)
    path=folder/(name+'.jpg');im.save(path,quality=96);return bind(path)
native=run('dress')['artifacts']['native'];assert bind(native['path'])==native
caps={};candidate={'native':native};views=[]
for name in ('front','right','rear','shoulder-released','shoulder-profile','shoulder-rear','shoulder-covered','covered','reveal'):
    r=run(name);assert r['parent']==native and r['status']=='RETURNED'
    frame=r['artifacts']['frame'];assert frame==bind(frame['path']);caps[name]=frame
photo,character,*notes=load(d/'order.json')['units'][0]['references']
role='The loose black end on the man at the right controls the breadth, layer grouping, garment contact and soft broken hem. Mirror its side for comparison.'
for ref in notes:role+='\n\n'+Path(ref['path']).read_text().strip()
cell=['two_view_fit:'+v for v in ('source','portrait_form','opposite_form','brow')]
def v(k):return pic(caps[k]['path'])
def board(k,items,kind):
    b=plate(k,items);candidate[k]=b;views.append(dict(id=k,image=b,role=kind,cells=cell))
target=ImageOps.mirror(pic(photo['path']).crop((491,74,782,461)))
board('front',[('Photograph  ·  mirrored',target),(f'C{n}  ·  front',v('front'))],'intended')
board('shoulder',[('Released shoulder',v('shoulder-released')),('Covered shoulder',v('shoulder-covered'))],'intended')
board('reverse',[('Shoulder profile',v('shoulder-profile')),('Behind the shoulder',v('shoulder-rear')),('Opposite oblique',v('right'))],'revealing')
before=Path('.runtime/factory-native/sikh552-rider-face-turban-c307-meridians568-covered/frame.png')
board('wrap',[('C307  ·  covered face',pic(before)),(f'C{n}  ·  covered face',v('covered')),('Rear',v('rear'))],'revealing')
refs=[dict(id='directors_original',image=photo,role=role,role_sources=notes,limits='Photo does not show hidden attachment or animation. Judge these endpoint images only. For each PASS include at least one of front or shoulder and one of reverse, wrap or seated_donor in the views list for that cell. If evidence is absent, mark it unobserved.',whole_form_authority=True,whole_form_cells=cell),
      dict(id='rider_design',image=character,role='Preserve identity and test shoulder garment and diagonal strap against the approved rider portrait.',limits='An illustrated direction, not final body geometry.')]
support='cross-front fitting garment on inherited stand, no fitted body'
if n>=327:
    support=load(Path(native['path']).parent/'patch-evidence.json')['donor']
    if 'diagnostic' in support:
        support.pop('diagnostic')
        pose=Path('results/sikh575-body')/f'seated-pose-{n}.jpg'
        candidate['seated_donor']=bind(pose)
        views.append(dict(id='seated_donor',image=candidate['seated_donor'],role='revealing',cells=cell))
    refs[1]['role']+=' On seated_donor explicitly state whether the shoulders and elbow bends warrant retaining this skeleton for the motorcycle. Scope this to static reach. Then judge the pictured clothing independently. The body candidate is a posed MPFB donor. Inspect for donor-head overlap, disappearing original face, wrong sleeve posture, missing shoulder support, and visible collar or strap breaks. State which body interfaces are actually observable.'
write('technical.json',dict(native=native,frames=caps,patch=bind(Path(native['path']).parent/'patch-evidence.json'),support=support))
write('independent-input.json',dict(domain=load(d/'order.json')['units'][0]['target'],candidate=dict(version=f'C{n} fixed material wardrobe proof',artifacts=candidate),references=refs,views=views,criteria=['two_view_fit']))
