"""Publish existing diagnostic renders locally, with source hashes and failure labels."""
import json,shutil,hashlib,sys
from pathlib import Path
R=Path.cwd();D=R/'results/grip494-native/review';O=R/'results/grip497-five-cycles';cycle=int(sys.argv[1]);assert 464<=cycle<=468
base=f'.runtime/factory-native/grip497-c{cycle}-gripTarget/'
items=[]
for title,view in [('Shot sightline · upper body','grip495_shot_medium'),('Shot sightline · hand and forearm','grip495_shot_close'),('New · axial','grip481_axial'),('New · palm side','grip481_palmar'),('New · back of hand','grip481_dorsal')]:
 items.append((title,base+'UNQUALIFIED-'+view+'.png',f'Cycle {cycle} · static native frame 276 · UNQUALIFIED progress. Contact/form still fail; no motion acceptance.'))
items += [('Before this grant · axial','.runtime/factory-native/grip495-c462-gripTarget/UNQUALIFIED-grip481_axial.png','Cycle 462 · frame 276 · same diagnostic camera; prior rejected grip.'),('Before this grant · palm','.runtime/factory-native/grip495-c462-gripTarget/UNQUALIFIED-grip481_palmar.png','Cycle 462 · frame 276 · same diagnostic camera; prior rejected grip.'),('Approved anatomy reference A','results/review487-acceptance-set/sources/artist-grip.jpg','Physical grasp reference approved489. Anatomy/enclosure target, not film texture.'),('Approved anatomy reference B','results/review487-acceptance-set/sources/lincoln-grip.jpg','Physical grasp reference approved489. Thumb/finger contact and enclosure.')]
slides=[]
for i,(title,src,note) in enumerate(items):
 p=R/src;name=f'grip497-{i}'+p.suffix;shutil.copyfile(p,D/name);slides.append(dict(title=title,image=name,note=note,source=src,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
old=D/'index.html';archive=D/'index-before497.html'
if old.exists() and not archive.exists():shutil.copyfile(old,archive)
template=(R/'scripts/grip495_gallery.py').read_text().split("html='''",1)[1].split("'''.replace",1)[0]
template=template.replace('progress495','progress497').replace('Latest rendered trial462 · frame276. Shaft seating improved, but skin contact and enclosure checks still fail. Accepted rearing/horse remain unchanged. This is static grip evidence, not corrected moving footage.',f'Five-cycle grant complete · retained trial {cycle} · native frame 276. Partial progress only: grip remains NOT READY. Accepted rearing and horse are unchanged. This is static grip evidence, not corrected moving footage.')
template=template.replace('The first two images use the rearing camera’s viewing direction at closer distances, as requested. Close-ups and the previous rejected grip follow. The final463trial failed before producing a candidate because of a curve/mesh code error; the corrected24mmshaft test has not run.','The first two images use the rearing camera’s viewing direction at closer distances. Use Previous/Next or arrow keys to compare the new grip, the pre-grant grip and approved anatomy references. All failures are retained. The workflow was not redesigned. No new motion or final grip approval is claimed.')
(D/'index.html').write_text(template.replace('SLIDES',json.dumps(slides)))
manifest=dict(status='UNQUALIFIED_PROGRESS',native_frame=276,retained_cycle=cycle,slides=slides)
for p in [D/'manifest497.json',O/'GALLERY.json']:p.write_text(json.dumps(manifest,indent=2)+'\n')
print('Nine source-bound images; shot sightline first, failure labels explicit.')
