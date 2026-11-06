"""Exact-image static progress display; no image manipulation or artistic promotion."""
import hashlib,json,shutil
from pathlib import Path
R=Path.cwd();D=R/'results/grip494-native/review';O=R/'results/grip505-surface';rows=[]
views=[('shotClose','Shot sightline · hand'),('shotMedium','Shot sightline · upper body'),('thumb','Thumb/index'),('dorsal','Back of hand'),('palmar','Palm side'),('axial','Top / wrist')]
for generation,cycle,prefix in [('Current',542,'grip505'),('Before',534,'grip504')]:
 for view,title in views:
  p=R/f'.runtime/factory-native/{prefix}-c{cycle}-{view}/frame.png' if view.startswith('shot') else R/f'.runtime/factory-native/{prefix}-c{cycle}-gripTarget/INTERNAL-{view}.png'
  if generation=='Before' and view=='shotMedium':
   assert not p.exists();continue
  assert p.is_file(),p
  name=f'grip505-{cycle}-{view}.png';shutil.copy2(p,D/name)
  rows.append(dict(title=generation+' · '+title,image=name,view=view,generation=generation,source=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),role='intended_saved_scene_control' if view.startswith('shot') else 'matched_revealing_target_render',caption=f'Cycle {cycle} · source frame 276 · static only. '+('Wrist highlight corrected in agent inspection; Director acceptance pending. Not animation-bound.' if generation=='Current' else 'Previous retained wrist: hard rectangular highlight near cuff. Not accepted.')))
for label,name in [('A','artist-grip.jpg'),('B','lincoln-grip.jpg')]:
 p=R/'results/review487-acceptance-set/sources'/name;dest='grip505-reference-'+label+p.suffix;shutil.copy2(p,D/dest);rows.append(dict(title='Anatomy reference '+label,image=dest,view='reference',generation='Reference',source=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),role='anatomical_relationship_reference',caption='Approved fist/shaft relationship reference; does not prescribe skin colour or identity, and does not qualify an automated reviewer.'))
fresh=[]
for view,_ in views:
 p=R/f'.runtime/factory-native/grip505-c542-{view}/frame.png';assert p.is_file();run=json.loads((O/'c542'/f'{view}-run.json').read_text());recipe=json.loads((R/run['recipe']['path']).read_text());fresh.append(dict(view=view,source=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),engine='BLENDER_EEVEE' if not view.startswith('shot') else 'CYCLES',samples=recipe['samples'],role='saved-scene persistence control; sampling differs from matched revealing target images'))
(O/'FRESH542_VERIFIED.json').write_text(json.dumps(dict(frame=276,native='grip505-c542-gripTarget',controls=fresh,visual_scope='All six actually inspected; static surface/contact evidence only. No movement or automatic artistic qualification.'),indent=2)+'\n')
(D/'grip505-542-manifest.json').write_text(json.dumps(dict(cycle=542,frame=276,scope='Requested static progress, no artistic promotion or moving qualification.',images=rows),indent=2)+'\n')
html=(R/'scripts/grip504_gallery.py').read_text().split("html='''",1)[1].split("'''.replace",1)[0]
start=html.index('<p class="scope">');end=html.index('</p>',start)+4
html=html[:start]+'<p class="scope">Frame 276 · Current542 versus Before534. The hard rectangular wrist highlight is removed in this static correction; fist shape, geometry and skin material are preserved. Four revealing views use matched native target renders; two wider views are reopened-scene controls. All six fresh controls were also inspected. Low-sample controls can be grainier: grain is not an improvement claim. Director acceptance remains pending; this has not been bound to the moving arm. No horse, rearing, other-arm, camera, costume or audio changes.</p>'+html[end:]
html=html.replace('progress504','progress505').replace('Spear grip · whole-fist correction','Spear grip · wrist surface correction').replace('SLIDES',json.dumps(rows))
html=html.replace("document.getElementById('full').href=s.image;","document.getElementById('full').href=s.image;document.getElementById('compare').disabled=!counterpart(s);")
html=html.replace("document.getElementById('compare').onclick=()=>{if(n<12)show(n<6?n+6:n-6)};","function counterpart(s){return slides.find(x=>x.view===s.view&&x.generation!==s.generation&&['Current','Before'].includes(x.generation)&&['Current','Before'].includes(s.generation))}function compare(){const s=counterpart(slides[n]);if(s)show(slides.indexOf(s))}document.getElementById('compare').onclick=compare;")
html=html.replace("if(e.key===' '&&n<12){e.preventDefault();show(n<6?n+6:n-6)}","if(e.key===' '){e.preventDefault();compare()}")
(D/'index.html').write_text(html);print(len(rows),'exact image copies; six persistence controls; no art promotion')
