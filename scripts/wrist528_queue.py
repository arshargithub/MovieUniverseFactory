"""Bind completed individual observations to an explicitly pending Director queue.

This packages the main-chat observations; it is not an automated visual critic.
"""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,standing_authority528 as a
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/wrist528';O=D/'review619';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 def bind(q):return dict(path=q,sha256=p.file_hash(R/q))
 def save(name,value):
  q=O/name;t=json.dumps(value,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE_REVIEW',name)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 s=C.state(T);assert s['cycle']==619 and s['stage']=='EXECUTING';b=s['brief'];candidate=p.read_json(R,'results/wrist528/review619/candidate.json');inv=p.read_json(R,'results/wrist528/review619/inventory-report.json')
 samples=p.read_json(R,inv['evidence_inventory']['path'])['samples']
 def sample(view,f,width=640):return next(x for x in samples if x['conditions']['view']==view and x['conditions']['frame']==f and x['conditions']['width']==width)['image']
 def portrait(f):return sample('connection519_audit_handles527',f,720)
 def matched(f):return sample('connection519_stage_reference',f)
 def reverse(f):return sample('connection519_stage_reverse',f)
 def ref(f):return bind(f'results/wrist528/media617/reference/ref-{f:04d}.png')
 guard=bind('.runtime/factory-native/wrist528-c616-boundaryOwner/ownership528.json');readback=bind('.runtime/factory-native/wrist528-c618-qualityAfter/quality528.json')
 phaseframes={'carry':(276,438),'descent':(286,450),'plant':(296,463),'exit':(301,469)}
 observations={
 'staging_projection':'Matched whole-arm view presents the torso/shoulders in a comparable three-quarter gesture plane, with upright shaft beside the body. Original reference is mirrored only for handedness analysis. Actual portrait276/286is distant,294onwardis readable; detailed wrist conclusions rely on the complementary close views. No camera change or claim of exact3Dangle equivalence.',
 'staging_support':'All26matched/reverse frames retain seated pelvis and supported torso while the hand lowers. Actual portrait294..301shows the same seat/horse relationship; no seat slide, detached body or new torso stretch is visible. Guard616preserves horse/working skeleton. Later hoist support is not qualified.',
 'staging_attention':'Head/face remain directed toward the lower motorcycle side rather than adopting the reference-analysis camera as an eye-contact target. Matched and reverse low poses show no inverted or extreme neck twist; retained527staging owns the world rider relationship. This is a directional staging observation, not exact gaze tracking or expressive performance acceptance.',
 'staging_envelope':'Real275/276and300..303boundaries plus dense276..301show face artifacts, fist, wrist sleeve and pole staying joined. The hovering fist, detached beard/face and open sleeve in612are absent. Head/hand attachment continuation was tested through391; portrait context325still shows the connected hand during the excluded later hoist.',
 'carry':'Reference438..444carries the upright staff beside the shoulder with a steep forearm. Candidate276/279/281does so too, without the old horizontal forearm shelf, forward reach or shaft across the face. Thumb/fingers remain the protected closed clasp. Upper-arm/shoulder width differs from the reference; exact silhouette identity is not claimed.',
 'descent':'Reference447..456lowers the spear beside the torso primarily by opening the elbow, with comparatively quiet upper arm. Candidate282/286/290/294and all intervening frames show that side lowering rather than a whole-arm forward push. The forearm changes angle; the elbow is not held at a fixed90degrees. Complementary wrist views show a connected support transition without the old sharp hook. Full-speed fluidity remains Director-pending.',
 'plant':'Reference462/465places the hand low beside the hip with a substantially opened spear arm. Candidate296/297/300places the fist beside the hip with the elbow opened and an upright staff at the ground anchor. Matched/reverse and high-palmar/dorsal controls show no open cuff gap or extreme wrist kink. Horse action is the separately accepted protected performance; exact horse phase equivalence is not claimed.',
 'exit':'Actual300/301and neighboring302/303retain the planted fist/shaft and joined sleeve. The previous large axial sleeve flip and immediate torso/hand pop are absent. Raw accepted fingers are unchanged;301roll correction retains planted wrist position. This closes the initial-drop boundary only, not the separate diagonal later hoist.',
 'enclosure':'Actual276/288/300palmar,dorsal,axial and medium views show the shaft inside a closed enclosing fist rather than loose fingers beside it. The hand and pole stay together throughout26frames;616enclosure guard is supplemental only. Axial near-plane clipping is a diagnostic camera limit, while medium and palmar controls show the continuous shaft.',
 'thumb':'The protected accepted thumb rests across the closed fingers with a discernible thumb/index boundary in complementary palmar/dorsal views; it is neither inverted under the fingers nor newly fused. Source distal-coordinate/hand guards preserve the accepted local form. Existing skin texture flaws are not newly qualified.',
 'wrist':'Low-pose dorsal300/301,high-palmar296,quarter301,axial300and medium300show a continuous palm-heel/forearm line within the cuff rather than600sharp hook/open sleeve. Before/current301camera difference is below1e-6in matrix components. Full301roll/entry/exit checks prevent a good static connector from qualifying a snapping assembly. Skin texture/palm surface remains the previously tolerated limitation.',
 'preservation':'Actual616guard verifies140frames: source hand basis, protected hand/working-pose window and horse remain preserved within its explicit numeric bounds. Actual571/617owner readbacks identify four changed mutable owners and unchanged frozenhorse276at existing worker precision. Numeric transport is not anatomy acceptance.',
 'ownership':'Hand, bridge, body, shaft and horse are actual read-back owners.617/618/619are no-authoring saved aliases of retained616, with job/native/frame provenance per image.616guard tests attachment/rig/enclosure interfaces; read-only source aliases confer no artistic prerequisite.',
 'onset':'Original video438..444establishes carry/release; native276..281starts the same side lowering. Comparison media uses actual30fpsreference and24fpsnative, without speed multipliers or endpoint holds. Onset frame coverage is verified; perceived timing/naturalness is pending human playback.',
 'clock_plant':'Original video462..465and native296..300bound the low plant. Actual frame maps/timestamps preserve the declared clocks and neighboring301exit. This is scoped timing evidence, not an automated full-speed motion verdict.'}
 checks=[]
 criteria={x['id']:x for x in b['production_contract397']['criteria']}
 for crit in b['diagnostic_package528']['criteria']:
  for cell in criteria[crit]['cells']:
   phase=next((x for x in phaseframes if cell.endswith('_'+x)),None);f,rf=phaseframes.get(phase,(296,463))
   if cell.startswith('staging_'):key=cell
   elif crit=='grasp_form475':key=cell;f=300 if cell=='wrist' else 288;rf=463
   elif crit=='preservation':key='preservation'
   elif crit=='ownership455':key='ownership'
   elif crit=='drop_clock527':key='onset' if cell=='onset' else 'clock_plant';f=281 if cell=='onset' else 296;rf=444 if cell=='onset' else 463
   else:key=phase
   revealing=sample('connection519_dorsal',300) if crit=='grasp_form475' else reverse(f)
   intended=portrait(301 if cell.endswith('exit') else 276 if cell.endswith('carry') else 286 if cell.endswith('descent') else 281 if cell=='onset' else 296)
   reference=bind('results/grip481-joint/references/dorsal-grasp-guidance.png' if cell=='wrist' else 'results/grip481-joint/references/palmar-grasp-guidance.png') if crit=='grasp_form475' else ref(rf)
   checks.append(dict(criterion=crit,cell=cell,observation=observations[key],mismatches=[],technical_status='PASS',internal_observation='NO_KNOWN_DEFECT',director_verdict='NOT_RUN',intended=intended,revealing=revealing,reference=reference,technical=guard if crit in {'preservation','ownership455'} else readback))
 report=dict(task=T,cycle=619,contract=p.digest(b),package=b['diagnostic_package528']['id'],candidate=candidate,criteria=b['diagnostic_package528']['criteria'],checks=checks,closed_defects=[x['id'] for x in b['output_review485']['blocking_defects']],known_scoped_defects=[],deferred_parent_scope=['Later spear hoist/flag permission performance','Whole leader and crowd appearance/performance','Stand-in protagonist, environment, sound and full sequence approval'],artistic_approved=False,production_approved=False,director_judgment='PENDING',contract_digest=inv['contract_digest'],changes=inv['changes'],evidence_inventory=inv['evidence_inventory'],technical_vetoes528={'ownership528.json':dict(native=candidate['artifacts']['retained_native'],binding=guard)},observation_source=bind('results/wrist528/OBSERVATIONS619.md'))
 phases={x['id']:x for x in b['reference_staging527']['motion_phases']['targets']}
 def comparison(ident,observation,f,rf):return dict(id=ident,status='PASS',reference_observation=observation[0],candidate_observation=observation[1],largest_mismatch=observation[2],projection_limits='Different body proportions/camera/source rates. Mirroring is analysis only. Distant portrait frames do not alone qualify wrist anatomy; matched/reverse/macro views complement them. Full-speed human judgment pending.',reference_images=[ref(rf)],intended_images=[portrait(f)],revealing_images=[reverse(f),matched(f)])
 staging=[comparison('frame_alignment',('Reference three-quarter upper body and steep side-held staff.',observations['staging_projection'],'Torso/arm widths differ; no exact3Dpose reconstruction claimed.'),296,463),comparison('mounted_support',('Reference rider remains seated and supported while lowering staff.',observations['staging_support'],'Different horse shape/phase; accepted horse is protected.'),296,463),comparison('directed_attention',('Reference directs attention toward the person below, independent of analysis camera.',observations['staging_attention'],'Exact eye-line cannot be solved from low-resolution reference alone.'),296,463)]
 motion=[comparison(k,(phases[k]['positive_target'],observations[k],'Full-speed fluidity remains pending; later hoist excluded.'),phaseframes[k][0],phaseframes[k][1]) for k in phases]
 queue=dict(status='AWAITING_DIRECTOR_WORK_PACKAGE',task=T,cycle=619,candidate=candidate,internal_review528=save('internal-observations.json',report),clips=[candidate['artifacts'][x] for x in ['comparison','revealing','context']],review_metadata=[bind('results/wrist528/media617/pair-review-v2.metadata.json'),bind('results/wrist528/media617/reverse-review-v2.metadata.json'),bind('results/wrist528/media618/portrait-review.metadata.json')],open_visible_defects=[],pending_human_judgments=['Full-speed initial-drop fluidity and timing','Wrist/arm naturalness at chosen micro and intended framing','Director acceptance of this exact scoped candidate'],handoff527=dict(purpose='candidate_review',comparisons=staging,motion_comparisons=motion),artistic_acceptance=False,production_acceptance=False)
 qb=save('director-queue.json',queue)
 with C.connect() as con:a.validate_queue(R,con,s,queue)
 result=C.handoff438(T,'director_review',dict(queue=qb), 'wrist528-director-review619')
 save('handoff-receipt.json',result)
 print('Evidence-complete pending Director review registered. No artistic or production acceptance.')
