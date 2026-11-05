"""Display preserved native progress only; no artistic promotion or rendering."""
import hashlib,json,shutil,sys
from pathlib import Path
R=Path.cwd();D=R/'results/grip494-native/review';O=R/'results/grip500-whole-grip'
cycle=482
items=[('Retained before · thumb/index','.runtime/factory-native/grip499-c482-thumb/frame.png','Cycle 482 · frame 276 · prior retained control, still unqualified. No new complete-grip improvement retained in this pass.'),('Latest rejected · thumb/index','.runtime/factory-native/grip500-c493-gripTarget/UNQUALIFIED-grip482_thumb_over.png','Cycle 493 · frame 276 · REJECTED: open/uneven wrap and palm separation. Not a candidate for approval.'),('Retained before · shaft axis','.runtime/factory-native/grip499-c482-axial/frame.png','Cycle 482 · frame 276 · prior retained control, not accepted.'),('Latest rejected · shaft axis','.runtime/factory-native/grip500-c493-gripTarget/UNQUALIFIED-grip481_axial.png','Cycle 493 · frame 276 · REJECTED: incomplete wrap, palm gap 9.438 mm.'),('Retained · shot sightline hand','.runtime/factory-native/grip499-c482-shotClose/frame.png','Cycle 482 · frame 276 · prior control, same rearing-shot sightline. No pass-500 motion or replacement.'),('Retained · shot sightline body','.runtime/factory-native/grip499-c482-shotMedium/frame.png','Cycle 482 · frame 276 · prior control at distance. Horse, rear, tail and arm unchanged.'),('Anatomy reference A','results/review487-acceptance-set/sources/artist-grip.jpg','Approved anatomy relationship reference, not identity or film texture.'),('Anatomy reference B','results/review487-acceptance-set/sources/lincoln-grip.jpg','Approved anatomy relationship reference, not production asset.')]
slides=[]
for i,(title,src,note) in enumerate(items):
 p=R/src;name=f'grip500-{i}{p.suffix}';shutil.copyfile(p,D/name)
 slides.append(dict(title=title,image=name,note=note,source=src,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
old=D/'index.html';archive=D/'index-before500.html'
if old.exists() and not archive.exists():shutil.copyfile(old,archive)
template=(R/'scripts/grip495_gallery.py').read_text().split("html='''",1)[1].split("'''.replace",1)[0]
start=template.index('<p class="scope">');end=template.index('</p>',start)+4
template=template[:start]+'<p class="scope">Pass 500 · method stopped. Nine of ten slots used: seven native trials and two source/planning repairs. No better usable complete grip retained. Latest 493 is rejected; 482 remains the earlier unqualified control. No new motion, artistic acceptance or production integration.</p>'+template[end:]
start=template.index('<p>The first two');end=template.index('</p>',start)+4
template=template[:start]+'<p>Matched before/rejected views come first. The two contextual views show the retained cycle-482 control, not a new pass-500 candidate. References follow. Use arrow keys or Previous/Next; click to enlarge. No moving contact, drop or hoist acceptance is implied.</p>'+template[end:]
template=template.replace('progress495','audit500').replace('Spear grip · progress, not an approval request','Spear grip · retained control and rejected trial').replace('SLIDES',json.dumps(slides))
(D/'index.html').write_text(template)
manifest=dict(status='METHOD_STOP_NO_NEW_USABLE_PROGRESS',native_frame=276,retained_cycle=cycle,slides=slides)
for p in (D/'manifest500.json',O/'GALLERY.json'):p.write_text(json.dumps(manifest,indent=2)+'\n')
print('8 source-bound audit/control views; no promotion.')
