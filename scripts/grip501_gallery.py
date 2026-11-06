"""Source-bound static grip evidence; never art promotion."""
from pathlib import Path
import json,hashlib,shutil,subprocess
R=Path.cwd();D=R/'results/grip494-native/review';O=R/'results/grip501-form-diagnosis';items=[]
for title,view in [('New · shot sightline · hand','shotClose'),('New · shot sightline · upper body','shotMedium'),('New · thumb/index','thumb'),('New · palm side','palmar'),('New · back of hand','dorsal'),('New · hand edge','axial')]:
 items.append((title,f'.runtime/factory-native/grip501-c500-{view}/frame.png','Cycle 500 · frame 276 · static experimental grip. Director acceptance pending; no moving contact, drop or hoist qualification.'))
for title,view in [('Before · thumb/index','thumb'),('Before · palm side','palmar'),('Before · hand edge','axial'),('Before · shot sightline','shotClose')]:items.append((title,f'.runtime/factory-native/grip499-c482-{view}/frame.png','Cycle 482 · frame 276 · retained earlier unqualified control. Matched camera.'))
items += [('Anatomy reference A','results/review487-acceptance-set/sources/artist-grip.jpg','Approved shape/relationship reference, not the character or film surface style.'),('Anatomy reference B','results/review487-acceptance-set/sources/lincoln-grip.jpg','Approved grasp anatomy reference. Does not qualify automated hand judgment.')]
slides=[]
for i,(title,src,note) in enumerate(items):
 p=R/src;name=f'grip501-{i}{p.suffix}';shutil.copyfile(p,D/name);slides.append(dict(title=title,image=name,note=note,source=src,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
archive=D/'index-before501.html'
if not archive.exists():shutil.copyfile(D/'index.html',archive)
template=(R/'scripts/grip495_gallery.py').read_text().split("html='''",1)[1].split("'''.replace",1)[0]
a=template.index('<p class="scope">');b=template.index('</p>',a)+4
template=template[:a]+'<p class="scope">Static spear grip · pass 501, candidate cycle 500. Revised index curve and thumb-pad orientation. These images show the spear inside the grasp, including close and upper-body views from the rearing-shot sightline. Hand pose only; the inherited character appearance is context. This is experimental static evidence; artistic acceptance and animated grip contact remain pending.</p>'+template[b:]
a=template.index('<p>The first two');b=template.index('</p>',a)+4
template=template[:a]+'<p>Click a view or use Previous/Next and arrow keys. Click the image to enlarge. Matched earlier controls and approved anatomy references follow the six new views. Source frame 276 is printed in every caption.</p>'+template[b:]
template=template.replace('progress495','static501').replace('Spear grip · progress, not an approval request','Spear grip · static candidate').replace('SLIDES',json.dumps(slides));(D/'index.html').write_text(template)
m=dict(status='STATIC_EXPERIMENTAL_CANDIDATE_DIRECTOR_PENDING',frame=276,cycle=500,slides=slides,artistic_acceptance=False,motion_acceptance=False)
for p in [D/'manifest501.json',O/'GALLERY.json']:p.write_text(json.dumps(m,indent=2)+'\n')
print('12bound static views; no art promotion.')
