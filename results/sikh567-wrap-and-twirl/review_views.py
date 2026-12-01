"""Freeze matched actual views and review each named shape against its source."""
import sys,json
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
from produce import *
from boards import board,view,refs,ImageOps
from review import execute
from PIL import Image
from shutil import copyfile
D=Path('results/sikh567-wrap-and-twirl')
mode,slug,num=sys.argv[1:4];n=int(num);folder=D/f'{slug}-{n}-review';folder.mkdir(exist_ok=True)
def receipt(k):return load(OUT/f'{slug}-c{n}-{k}-run.json')
native=receipt('dress')['artifacts']['native'];frames={}
for k in ('front','left','right','rear','covered','reveal'):
    r=receipt(k);assert r['parent']==native and r['status']=='RETURNED'
    frames[k]=r['artifacts']['frame']
    assert bind(frames[k]['path'])==frames[k]
candidate={'native':native}
art=refs();cur=lambda k:view(n,k,slug)
ref_labels=['Frontal reference','Original portrait','Inferred opposite']
ref_frames=[*art,ImageOps.mirror(art[1])]
unit=load(crown_plan.new)['units'][0 if mode=='crown' else 1]
names=list(cells) if mode=='crown' else ['growth','tips','groom']
regions=[['source','brow'],['portrait_form','brow'],['opposite_form','brow']] if mode=='crown' else [names,names,names]
crop=(72,5,696,738) if mode=='crown' else (155,315,610,704)
views=[]
def add(k,f,role,ids):
    image=bind(f);candidate[k]=image;views.append(dict(id=k,image=image,role=role,cells=[CRIT+':'+s for s in ids]))
labels=['Frontal','Portrait','Opposite quarter']
for i,k in enumerate(['front','left','right']):
    f=folder/f'pair-{k}.jpg'
    board(f,[(ref_labels[i],ref_frames[i]),(f'Native {labels[i]}',cur(k))],crop,480);add(k,f,'revealing',regions[i])
    copyfile(frames[k]['path'],folder/f'{k}-full.png')
f=folder/'three-angles.jpg'
fourth=('Rear','rear') if mode=='crown' else ('Reveal light','reveal')
if mode=='groom' and n>=288:
    # Give the reviewer an immediately comparable whole-front registration
    # as well as the cropped lip, original quarter and inferred opposite.
    from PIL import ImageDraw
    paired=Image.new('RGB',(1440,916),'#20242a')
    drawer=ImageDraw.Draw(paired)
    for i,(label,im) in enumerate([
        ('Frontal reference',ref_frames[0]),('Original portrait',ref_frames[1]),
        ('Opposite, inferred from portrait',ref_frames[2]),('Native reveal light',cur('reveal')),
        ('Native frontal',cur('front')),('Native portrait',cur('left')),
        ('Native opposite',cur('right')),('Native true side',cur('profile'))]):
        x=i%4*360;y=i//4*458
        paired.paste(im.crop((72,5,696,761)).resize((360,436),Image.Resampling.LANCZOS),(x,y+22))
        drawer.text((x+8,y+5),label,fill='white')
    paired.save(f,quality=96)
else:
    board(f,[(l,cur(k)) for l,k in zip(labels+[fourth[0]],['front','left','right',fourth[1]])],(72,5,696,761),360)
add('whole',f,'intended',names)
# Keep the camera evidence large enough to see each temple and the real nape.
# Arrange the six photographs in two rows rather than a 1900-pixel strip.
f=folder/'wearing.jpg'
from PIL import ImageDraw
canvas=Image.new('RGB',(1360,868),'#20242a');ink=ImageDraw.Draw(canvas)
for i,k in enumerate(['front','left','right','rear','covered','reveal']):
    x,y=(i%3)*340,(i//3)*434;im=cur(k).crop((70,0,700,754)).resize((340,407),Image.Resampling.LANCZOS)
    canvas.paste(im,(x,y+24));ink.text((x+9,y+5),k,fill='white')
guide=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
for j,idx in enumerate([2,3]):
    im=guide.crop((543*idx,0,543*(idx+1),724));im.thumbnail((340,400),Image.Resampling.LANCZOS)
    canvas.paste(im,(1020+(340-im.width)//2,j*434+24));ink.text((1029,j*434+5),['Actual rear study','Actual side study'][j],fill='white')
canvas.save(f,quality=95)
if mode=='crown':add('wearing',f,'revealing',names)
if mode=='crown':
    from trace_front import compare
    compare(n,slug)
    add('registered_front',D/f'front-trace-{n}.jpg','revealing',['source','brow'])
if mode!='crown':
    f=folder/'lip-detail.jpg'
    board(f,[('Frontal reference',ref_frames[0]),('Native frontal',cur('front'))],(265,390,505,496),480)
    if n>=295:
        from lip_register import lip_refs
        board(f,[('Whole-face aligned source',ref_frames[0]),('Nose/lower-lip aligned source',lip_refs()[0]),('Native frontal',cur('front'))],(265,390,505,501),450)
    add('lip_detail',f,'revealing',names)
if mode=='groom' and (OUT/f'{slug}-c{n}-profile-run.json').exists():
    r=receipt('profile');assert r['parent']==native and r['status']=='RETURNED'
    frames['profile']=r['artifacts']['frame']
    from groom_comparison import compare as actual_profile
    f=actual_profile(folder,lambda _:frames['profile']['path'],'.runtime/art-direction/sikh552-head/guides/actor-turnaround.png')
    add('profile',f,'revealing',names)
refs_for=[
dict(id='portrait_reference',image=unit['references'][0],role='Original three-quarter authority for the direction of the folds and how they reach the lower rear corner. For facial hair use this rider’s particular curl, depth, root and taper.',limits='The frontal reference now governs absolute size. In the portrait judge the shape of the diagonal on a crown that is taller. The far side painting is mirrored design guidance.',whole_form_authority=True,whole_form_cells=[CRIT+':'+s for s in (['portrait_form','opposite_form'] if mode=='crown' else names)]),
dict(id='front_reference',image=unit['references'][1],role='The front panel governs size, angular crossover, left/right width and close forehead fit. Its other panels establish rear winding and complementary views of the facial hair.',limits='Only the frontal panel is the matched straight-front view; its scale is registered to eyes and nose. The actual rear and both profiles in this turnaround govern winding on those sides; the flipped three-quarter image supplies only inferred direction.',whole_form_authority=True,whole_form_cells=[CRIT+':'+s for s in (['source'] if mode=='crown' else names)])]
if mode=='groom':
    refs_for[0].update(role='The original portrait governs the character of the moustache: a dark parted root, descending wing and a tapered return visible against the far cheek. Inspect the lip opening and how each root flows into the beard.',limits='The artwork has hard, warm side-light. Use shape, direction and continuity without requiring identical studio highlights.')
    refs_for[1].update(role='The actual front and true side studies govern the downward and outward growth, depth along the cheek, and how the curled ends rise beyond the low point. The visible lip and beard silhouette also matter.',limits='The profile is an actual source. The opposite three-quarter painting is inferred from the original and does not require perfect symmetry.')
    f=folder/'hero-lip.jpg';board(f,[('Original portrait',ref_frames[1]),('Native portrait',cur('left'))],(325,381,575,514),440)
    if n>=295:
        from lip_register import lip_refs
        board(f,[('Whole-face aligned portrait',ref_frames[1]),('Nose/lower-lip aligned portrait',lip_refs()[1]),('Native portrait',cur('left'))],(325,381,575,514),430)
        refs_for[0]['limits']+=' The additional crop aligns the source on nostrils and lower lip only. Use it to compare growth, wing thickness and curl relative to the actor; retain the complete original view for silhouette.'
    add('hero_lip',f,'revealing',names)
if len(views)+len(refs_for)>8 and mode=='groom':
    # Front is already present at intended scale, together with the full lip close-up.
    views=[v for v in views if v['id']!='front']
q=dict(domain=unit['target'],candidate=dict(version=f'{slug} C{n}',artifacts=candidate),criteria=[CRIT],views=views,references=refs_for)
write(folder/'independent-input.json',q)
proof=load(Path(native['path']).parent/'patch-evidence.json')
snap=load(receipt('dress')['artifacts']['snapshot']['path']);old_snap=load(load(OUT/'crease565-c248-dress-run.json')['artifacts']['snapshot']['path'])
assert snap['Sikh rider head']==old_snap['Sikh rider head']
write(folder/'technical.json',dict(native=native,source_frames=frames,patch=proof,original_head_positions_identical=True))
if mode=='groom':
    cleared=load(OUT/'seated567-c273-dress-run.json')
    control=load(cleared['artifacts']['snapshot']['path']);assert control['dressing']['crown']==snap['dressing']['crown']
    proof_path=folder/'technical.json';obj=load(proof_path);obj['cleared_crown_positions_identical']=True;write(proof_path,obj)
if len(sys.argv)>4:
    findings=load(Path(sys.argv[4]));assert set(findings)==set(names)
    checks=[dict(criterion=CRIT,cell=k,status=x['status'],observation=x['observation'],mismatches=[]) for k,x in findings.items()]
    with scope():execute(folder,c.state(TASK),unit,'Frozen camera comparisons recorded before the fresh critic.',held=any(s['status']!='PASS' for s in checks),checks=checks)
