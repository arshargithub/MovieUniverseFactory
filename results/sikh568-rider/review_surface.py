"""Offer independent review the actual frontal crossover at native and phone scale."""
from lower import *
from boards import board,view,refs
from PIL import Image, ImageDraw, ImageOps
import review
from shutil import copyfile
slug=sys.argv[1];n=int(sys.argv[2])
folder=D/f'c{n}-surface';folder.mkdir(exist_ok=True)
unit=load(crown_plan.new)['units'][0]
criteria=['source','portrait_form','opposite_form','brow']
native=load(OUT/f'{slug}-c{n}-dress-run.json')['artifacts']['native']
def current(k):return view(n,k,slug)
art,portrait=refs();candidate={'native':native};views=[]
def add(k,im,role,cells):
    path=folder/(k+'.jpg');im.save(path,quality=96)
    candidate[k]=bind(path)
    views.append(dict(id=k,image=candidate[k],role=role,cells=[CRIT+':'+v for v in cells]))
def pair(k,rows,crop,width,role,cells):
    p=folder/(k+'.jpg');board(p,rows,crop,width)
    candidate[k]=bind(p)
    views.append(dict(id=k,image=candidate[k],role=role,cells=[CRIT+':'+v for v in cells]))
frames={}
for k in ('front','left','right','rear','covered','reveal','profile'):
    r=load(OUT/f'{slug}-c{n}-{k}-run.json')
    assert r['status']=='RETURNED' and r['parent']==native and bind(r['artifacts']['frame']['path'])==r['artifacts']['frame']
    frames[k]=r['artifacts']['frame']
pair('front',[('Frontal reference',art),('Native frontal',current('front'))],(96,12,658,718),485,'intended',['source','brow'])
pair('portrait',[('Original portrait',portrait),('Native portrait',current('left'))],(70,12,685,710),435,'intended',['portrait_form','brow'])
pair('opposite',[('Inferred opposite',ImageOps.mirror(portrait)),('Native opposite',current('right'))],(70,12,685,710),435,'intended',['opposite_form','brow'])
canvas=Image.new('RGB',(840,760),'#20242a');ink=ImageDraw.Draw(canvas)
for j,(name,box) in enumerate([('Crest and upper-right turns',(325,42,567,178)),('Viewer-left diagonal',(182,160,338,330)),('Undercloth',(282,190,470,332))]):
    for i,(lab,im) in enumerate([('Source',art),('Candidate',current('front'))]):
        cut=im.crop(box);cut.thumbnail((398,196))
        # Preserve aspect ratio at increased scale.
        ratio=min(390/(box[2]-box[0]),194/(box[3]-box[1]))
        cut=im.crop(box).resize((round((box[2]-box[0])*ratio),round((box[3]-box[1])*ratio)),Image.Resampling.LANCZOS)
        canvas.paste(cut,(i*420+(420-cut.width)//2,j*250+35));ink.text((i*420+12,j*250+9),lab+' | '+name,fill='white')
if n>300:
    combined=Image.new('RGB',(1260,760),'#20242a');combined.paste(canvas)
    for j,(label,source) in enumerate([('Full frontal reference',art),('Full native frontal',current('front'))]):
        im=source.copy();im.thumbnail((370,350));combined.paste(im,(865,j*380+23))
        ImageDraw.Draw(combined).text((865,j*380+5),label,fill='white')
    canvas=combined
add('surface_details',canvas,'revealing',['source','brow'])
if n<=300:pair('wearing',[('Native rear',current('rear')),('Released',current('reveal')),('Covered',current('covered'))],(92,6,685,722),300,'revealing',criteria)
if n>300:
    guide=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
    comp=Image.new('RGB',(1350,900),'#20242a');ink=ImageDraw.Draw(comp)
    tile=[('True side reference',guide.crop((543,0,1086,724))),('Rear reference',guide.crop((1086,0,1629,724))),('Full frontal',current('front')),('Hero quarter',current('left')),('Actual true side',current('profile')),('Actual rear',current('rear')),('Actual released',current('reveal')),('Opposite quarter',current('right'))]
    for i,(title,im) in enumerate(tile):
        im=im.copy();im.thumbnail((331,417))
        x=i%4*337;y=i//4*450;comp.paste(im,(x+(337-im.width)//2,y+25))
        ink.text((x+8,y+6),title,fill='white')
    add('wearing',comp,'revealing',criteria)
sys.path.insert(0,str(PREV))
from trace_front import compare
compare(n,slug)
r=PREV/f'front-trace-{n}.jpg';candidate['outline']=bind(r);views.append(dict(id='outline',image=bind(r),role='revealing',cells=[CRIT+':source']))
refs_for=[dict(id='front_reference',image=unit['references'][1],role='Actual frontal target. Compare the complete frontal silhouette and layer contact, the scale of gathered upper-right ends and the continuity of the viewer-left diagonal. Assess the in-plane crease even if the traced outline agrees.',limits='Texture and studio illumination may differ. Do not require erasing authentic turn ends and cloth creases. Genuine turnaround includes rear and true side.',whole_form_authority=True,whole_form_cells=[CRIT+':source',CRIT+':brow']),dict(id='portrait_reference',image=unit['references'][0],role='Original portrait governs sloping directional folds, depth, temple fit and rear slope.',limits='Opposite quarter inferred from the hero. The actual side turnaround and native true side are on the wearing board. The director explicitly selected the frontal size when the matched face-scale original portrait and frontal crest heights conflict. Assess the rear slope and upper-rear fullness independently from that agreed height difference.',whole_form_authority=True,whole_form_cells=[CRIT+':portrait_form',CRIT+':opposite_form'])]
write(folder/'independent-input.json',dict(domain=unit['target'],candidate=dict(version=f'{slug} C{n}',artifacts=candidate),criteria=[CRIT],views=views,references=refs_for))
snap=load(load(OUT/f'{slug}-c{n}-dress-run.json')['artifacts']['snapshot']['path'])
source=load(load(OUT/'twirlreliefbasegatherfringelocksgrainarcbendround567-c299-dress-run.json')['artifacts']['snapshot']['path'])
assert snap['Sikh rider head']==source['Sikh rider head']
write(folder/'technical.json',dict(native=native,frames=frames,unchanged_head=True,outline=bind(PREV/f'front-metrics-{n}.json')))
if len(sys.argv)>3:
    review.D5=D
    findings=load(Path(sys.argv[3]));assert set(findings)==set(criteria)
    with scope():
        review.execute(folder,c.state(TASK),unit,'Full and cropped registered views inspected.',checks=[dict(criterion=CRIT,cell=k,status='PASS',observation=v,mismatches=[]) for k,v in findings.items()])
