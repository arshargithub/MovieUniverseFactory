"""Close475grant honestly: static progress retained; moving test blocked pre-native."""
import json,copy
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
R=Path.cwd();D=R/'results/grip475-enclosing';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==424
bind=lambda p:dict(path=str(p.relative_to(R)) if isinstance(p,Path) and p.is_absolute() else str(p),sha256=pk.file_hash(p if isinstance(p,Path) and p.is_absolute() else R/p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',20);small=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',15);canvas=Image.new('RGB',(888,982),(24,28,34));draw=ImageDraw.Draw(canvas)
for row,tag in enumerate(['L','LB']):
 for col,(cycle,prefix,title) in enumerate([(419,'grip474','Before - cycle419'),(423,'grip475','Retained - cycle423')]):
  p=R/f'.runtime/factory-native/{prefix}-c{cycle}-pose{tag}/frame.png';im=Image.open(p).convert('RGB');assert im.size==(432,432);x=8+col*440;y=43+row*475;canvas.paste(im,(x,y));draw.text((x,y-30),title+(' | left' if row==0 else ' | reverse'),font=font,fill='white')
draw.text((10,950),'Source frame303 | same views | STATIC GRIP ONLY - moving transfer not run',font=small,fill='white');mp=D/'media/grant475-before-after.png';mp.parent.mkdir(exist_ok=True);canvas.save(mp)
note='424last charged slot was reserved during planning; the CHALLENGING packet then exceeded its actual67,584-byte limit by3,011bytes (70,595total). No Blender/native dispatch occurred. Three prior transport reconciliations were already exhausted. A proposed425replan refused because424had already consumed the last allocation. No limits were bypassed, no sixth475cycle granted, no model/spend/upload.'
fail=D/'c424-BLOCKED.json';write(fail,dict(status='TECHNICAL_FAILURE',observation=note,evidence=dict(packet=bind(D/'c424-overflow-diagnostic.json')),native_run=False,artistic_failure=False,retained_progress=bind(D/'STATIC423_REVIEW.json'),next='One smaller moving-integration plan must fit existing packet cap before reservation; field inspection first, then static gate/transfer only if admissible. New finite authority needed. Do not increase cap or revive guide methods automatically.'))
with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='NOT_TESTED',observation='No native424execution; no contact/motion/flag result inferred.') for q in [dict(id=k) for k in z['requirements']]];covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['planning_artifacts']['STRATEGIZING']['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status='NOT_TESTED',observation=note));covered.add(v['key'])
eid='grip475-c424-transport-block';batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='424:'+s.get('fingerprint','planning'),observations=obs,evidence=dict(failure=bind(fail))))]
for i,v in z['interventions'].items():
 if v['plan']==pk.digest(s['planning_artifacts']['STRATEGIZING']['brief']) and 'result' not in v:batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='inconclusive',observation=note,evidence=dict(failure=bind(fail))))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'TECHNICAL_FAILURE',eid+'-close')
status=pk.read_json(R,'docs/planning/RELEASE_01_STATUS.json');write(D/'status-before475.json',status);status.update(exchange=475,next_checkpoint=480,next='475five cycles420..424consumed: corrected actual native palmar sign; rejected palm penetration420, forearm torsion421, outward thumb422; retained423static enclosing grasp/low twist wrist.424planning transport exceeded67584cap (70595), no moving transfer or current flag.0remaining/max425unchanged. No active native jobs, no production/DirectorAVapproval. See results/grip475-enclosing/GRANT_END_REVIEW.md and CONTINUATION.md. AWS/S3parked.');status['production_review_state']='475static grasp target retained; moving contact/flag/full leader NOT_QUALIFIED, Director AVpending.';write(R/'docs/planning/RELEASE_01_STATUS.json',status)
write(D/'CURRENT.json',dict(task=T,exchange=475,cycles=[420,421,422,423,424],remaining=C.governance_status(T)['remaining'],retained_native=bind('.runtime/factory-native/grip475-c423-thumb/scene.blend'),retained_review=bind(D/'STATIC423_REVIEW.json'),progress_comparison=bind(mp),block=bind(fail),native_jobs_active=False,production_approved=False,director_av='PENDING',proposed425_replan='NOT_APPLIED; assertion rejected before mutation. Never treat as authority.'))
print('475closed; static render',str(mp));print('remaining',C.governance_status(T)['remaining'])
