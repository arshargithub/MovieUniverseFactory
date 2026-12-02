"""Freeze actual camera evidence before either review. The photo controls the loose drape."""
import hashlib,json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
D=Path('results/sikh573-shamla')
N=int(sys.argv[1])
T='sikh552-rider-face-turban'
folder=D/f'c{N}-fit'
folder.mkdir(exist_ok=True)
src=Path('results/sikh552-head')
def read(p):return json.loads(Path(p).read_text())
def bind(p):return dict(path=str(p),sha256=hashlib.sha256(Path(p).read_bytes()).hexdigest())
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
def run(k):return read(src/f'shamla573-c{N}-{k}-run.json')
native=run('dress')['artifacts']['native']
candidate={'native':native}
cells=['source','portrait_form','opposite_form','brow']
cell=lambda name:'two_view_fit:'+name
def pic(p):return Image.open(p).convert('RGB')
photo=Path('results/sikh572-shamla/director-photo.jpg')
positive=ImageOps.mirror(pic(photo).crop((491,74,782,461)))
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
def sheet(name,items):
    w=400;h=450
    im=Image.new('RGB',(len(items)*w,h+36),'#252a2d');pen=ImageDraw.Draw(im)
    for i,(label,img) in enumerate(items):
        pen.text((w*i+9,8),label,font=font,fill='white')
        img=ImageOps.contain(img,(w,h),Image.Resampling.LANCZOS)
        im.paste(img,(w*i+(w-img.width)//2,36+(h-img.height)//2))
    path=folder/(name+'.jpg');im.save(path,quality=96);return path
frames={}
for k in ('front','right','rear','shoulder-released','shoulder-profile','shoulder-rear','shoulder-covered','reveal'):
    r=run(k);assert r['status']=='RETURNED' and r['parent']==native
    frame=r['artifacts']['frame'];assert bind(frame['path'])==frame
    frames[k]=frame
def v(k):return pic(frames[k]['path'])
views=[]
def register(k,panels,role,checks):
    candidate[k]=bind(sheet(k,panels));views.append(dict(id=k,image=candidate[k],role=role,cells=[cell(c) for c in checks]))
register('front',[('Reference | mirrored',positive),('C'+str(N)+' | full frontal',v('front'))],'intended',cells)
register('portrait',[('Right shoulder',v('shoulder-released')),('Reveal light',v('reveal'))],'intended',['source','portrait_form','brow'])
register('reverse',[('Shoulder side',v('shoulder-profile')),('Rear three-quarter',v('shoulder-rear')),('Opposite oblique',v('right'))],'revealing',['opposite_form','source','portrait_form'])
if N>=321:
    r=run('covered');assert r['parent']==native and r['status']=='RETURNED'
    frames['covered']=r['artifacts']['frame'];assert bind(frames['covered']['path'])==frames['covered']
    original_cover=Path('.runtime/factory-native')/(T+'-c307-meridians568-covered')/'frame.png'
    register('cover',[('C307 | opposite-ear tuck',pic(original_cover)),('Same camera | current tuck',v('covered')),('Shoulder scale',v('shoulder-covered'))],'revealing',['brow','opposite_form'])
else:
    register('cover',[('Rear',v('rear')),('Covered control',v('shoulder-covered'))],'revealing',['brow','opposite_form'])
if N>=324:
    from mesh_plate import plate
    patch=Path(native['path']).parent/'patch-evidence.json'
    diagram=folder/'mesh-readback.png';plate(read(patch)).save(diagram)
    candidate['construction']=bind(diagram)
    views.append(dict(id='construction',image=candidate['construction'],role='revealing',cells=[cell(c) for c in cells]))
ref=bind(sheet('reference',[('Director photo | rider side',positive)]))
refs=[dict(id='drape_reference',image=ref,role='The photographed hanging panel is the target. Track the visible cloth from behind the ear across the shoulder to a broad, layered chest-length hem. Evaluate the whole fall in frontal and oblique views.',limits='Original photograph is mirrored. Its hidden knot and far side are unknown. This is a neutral fitting form; it cannot qualify the motorcycle costume or the uncovering motion.',whole_form_authority=True,whole_form_cells=[cell(c) for c in cells])]
# Earlier fitting source supplies the exact held crown and facial identity.
prev=Path('.runtime/factory-native')/(T+'-c307-meridians568-front')/'frame.png'
refs.append(dict(id='retained_rider',image=bind(prev),role='Preserve C307 face, beard, crown and handedness. The previous pointed cloth end is the diagnosed defect.',limits='C307 is head-only and does not establish a dressed shoulder or the new end silhouette.'))
if N>=319:
    approved_cover=Path('.runtime/factory-native')/(T+'-c307-meridians568-covered')/'frame.png'
    refs.append(dict(id='prior_covered_endpoint',image=bind(approved_cover),role='Matched historic covered endpoint. Inspect lower-face coverage, opposite-ear tuck and crown relative to the face.',limits='Compare at the head, allowing the wider inspection framing. Static endpoint only.'))
if N>=323:
    pic_source,*docs=read(D/'order.json')['units'][0]['references']
    role='Original Director photograph. The same hanging end is on the opposite side of the rider. The shorter upper plies should visibly overlap a longer end. The two attached reference role sheets follow.'
    for doc in docs:
        assert bind(doc['path'])==doc
        role+='\n\n'+Path(doc['path']).read_text().strip()
    refs.append(dict(id='directors_original',image=pic_source,role=role,role_sources=docs,limits='Evaluate the released still and preservation of the covered pose. The final dressed shot and animated uncover have separate dependencies. For each passing criterion cite both the intended and revealing candidate views in that cell, using their precise supplied view IDs. If either cannot be observed, mark it unobserved.'))
if N>=324:
    # The frontal board already shows the mirrored crop. Use the intact
    # original as its governing source, keeping every distinct view.
    refs=[r for r in refs if r['id']!='drape_reference']
    refs[-1].update(whole_form_authority=True,whole_form_cells=[cell(c) for c in cells])
save(folder/'technical.json',dict(native=native,frames=frames,metrics=run('dress')['artifacts'].get('patch_evidence',{}),support='neutral fitting form'))
save(folder/'independent-input.json',dict(domain=read(D/'order.json')['units'][0]['target'],candidate=dict(version=f'C{N} released shamla fitting',artifacts=candidate),references=refs,views=views,criteria=['two_view_fit']))
