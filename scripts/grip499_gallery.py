"""Display preserved native progress only; no artistic promotion or rendering."""
import hashlib,json,shutil,sys
from pathlib import Path
R=Path.cwd();D=R/'results/grip494-native/review';O=R/'results/grip499-index-form'
cycle=int(sys.argv[1]);assert 482 <= cycle <= 488
items=[]
for title,view in [('Shot sightline · upper body','shotMedium'),('Shot sightline · hand','shotClose'),('Thumb and index · revealing','thumb'),('Palm side','palmar'),('Back of hand','dorsal'),('Along the shaft','axial')]:
 items.append((title,f'.runtime/factory-native/grip499-c{cycle}-{view}/frame.png',f'Cycle {cycle} · native frame 276 · static progress, NOT production acceptance.'))
for title,view in [('Before grant · thumb/index','thumb'),('Before grant · palm side','palmar'),('Before grant · along shaft','axial'),('Before grant · shot sightline','shotClose')]:
 items.append((title,f'.runtime/factory-native/grip498-c478-{view}/frame.png','Cycle478 · native frame276 · retained unqualified control; matched camera.'))
items.extend([('Anatomy reference A','results/review487-acceptance-set/sources/artist-grip.jpg','Approved physical grasp reference: enclosure and digit relationships, not identity or film texture.'),('Anatomy reference B','results/review487-acceptance-set/sources/lincoln-grip.jpg','Approved physical grasp reference: thumb opposition and contact.')])
slides=[]
for i,(title,src,note) in enumerate(items):
 p=R/src;name=f'grip499-{i}{p.suffix}';shutil.copyfile(p,D/name)
 slides.append(dict(title=title,image=name,note=note,source=src,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
old=D/'index.html';archive=D/'index-before499.html'
if old.exists() and not archive.exists():shutil.copyfile(old,archive)
template=(R/'scripts/grip495_gallery.py').read_text().split("html='''",1)[1].split("'''.replace",1)[0]
start=template.index('<p class="scope">');end=template.index('</p>',start)+4
template=template[:start]+f'<p class="scope">Grant499 progress · retained cycle {cycle} · static frame276. The shaft is seated inside the grasp and numerical contact checks pass. Index articulation changed; thumb/shaft remain the478control. Full form remains unqualified; this is progress evidence, not a ready-for-production hand. Accepted horse/rearing/tail masters are unchanged.</p>'+template[end:]
start=template.index('<p>The first two');end=template.index('</p>',start)+4
template=template[:start]+'<p>First two views follow the rearing shot sightline, moved closer. Revealing views, matched pre-grant controls and approved references follow. Use arrow keys or Previous/Next; click to enlarge. No moving contact, drop or hoist acceptance is implied.</p>'+template[end:]
template=template.replace('progress495','progress499').replace('SLIDES',json.dumps(slides))
(D/'index.html').write_text(template)
manifest=dict(status='UNQUALIFIED_PROGRESS',native_frame=276,retained_cycle=cycle,slides=slides)
for p in (D/'manifest499.json',O/'GALLERY.json'):p.write_text(json.dumps(manifest,indent=2)+'\n')
print('12 source-bound progress views; no promotion.')
