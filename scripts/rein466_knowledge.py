"""Fresh review-consumer packet and explicit scoped application, not an art PASS."""
import json,copy
from pathlib import Path
from movie_factory import production_knowledge as pk
R=Path.cwd();D=R/'results/arms466-rein-response';write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n');bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
t=pk.read_json(R,str((D/'c408-knowledge-task.json').relative_to(R)));t=copy.deepcopy(t);changed=[]
allowed={'src/movie_factory/production_workflow.py','src/movie_factory/outcome_review463.py'}
for p,h in list(t['inputs'].items()):
 if pk.file_hash(R/p)!=h:
  assert p in allowed,p;t['inputs'][p]=pk.file_hash(R/p);changed.append(p)
assert set(changed)==allowed
t.update(id='rein466-review408',phase='execution',review_purpose='Post-render review consumer, not construction requalification',intent='Review exact408rein loading-to-rise proof; Director full-speed AV pending, not whole leader approval.')
t['inputs']['tests/test_phase_review466.py']=pk.file_hash(R/'tests/test_phase_review466.py');t['inputs']['results/arms466-rein-response/PHASE_REVIEW_INTEGRATION.md']=pk.file_hash(D/'PHASE_REVIEW_INTEGRATION.md');write(D/'c408-review-knowledge-task.json',t);p=pk.task_packet(R,t);write(D/'c408-review-knowledge-packet.json',p);assert p['dispatch_ready'],p['blockers']
A={
'construction_interfaces':'Actual fixed-length shoulder/elbow/wrist solve; frozen bones/pole/horse and local-finger guards; reviewed all36frames and reverse/cuff/horse interfaces. Rejected407collision before release.',
'reuse_envelope':'Exact404native plus accepted80horse/tail/camera preserved; no donor/model procurement or expanded reuse qualification.',
'vehicle_response':'Motorcycle is outside this horse/rein phase; unchanged sequence, no bike/speed/terrain edit or new motorcycle qualification.',
'animal_coordination':'Accepted horse action is frozen. Compare current arm to original loading/head-drive reference; guard horse unchanged. Natural continuous performance remains pending human AV.',
'crowd_support':'Crowd is excluded and unchanged; no claim that current crowd performance passes.',
'drainage_use':'Terrain/ditch unchanged; no new support/contact geometry, scatter or scenery claim.',
'authority':'Same task, ten additional slots, no model escalation/spend/install/upload. Four charged including405admission failure; remaining6.',
'strategy':'One causal rein loading-to-rise phase, actual early clearance before dense images.406hoist and407intersection rejected,408bounded outward workspace tested.',
'visual_gate':'Inspected all36right and film frames, seven reverse controls and actual encoded samples. Scoped images have no known new blocker; full-speed AV and global spear outcome stay pending/rejected.',
'anticipation':'Tested hand hoist, reach, hand/horse penetration, cuff separation, source drift and scalar-angle false-positive. Robot-like continuous performance remains an explicit human-pending hypothesis.',
'stopping':'Stop at meaningful source-bound phase AV judgment. Do not spend remaining cycles blindly or self-pass naturalness; full action and spear are not claimed.',
'versioning':'Original accepted and failed artifacts immutable. Exact408source/frame/metadata hashes, failed406/407reports and old/new comparison records retained.',
'economics':'Canonical cycles and actual native leases; no invented token savings/cost or pure render time. Zero provider calls. Planning405failure retained as overhead.',
'representation':'Existing rig/costume/theme unchanged; task-space endpoint/continuous response replaces angle-channel target, tested in actual evaluated native.',
'anatomy':'Original arm lengths and local-finger form preserved; right/reverse wrist/cuff views inspected. Finger anatomy is not requalified by hand clearance or images alone.',
'motion':'Actual303..324loading/rise with296..331context at24fps, three loops without interpolation or retiming. Freeze accepted horse action. Human fluidity pending.',
'secondary':'Pole/flag/horse/tail unchanged inputs, matrix/source guards. No new cloth/hair/tail performance qualification.',
'look':'Same original materials/lights/night framing. No weaker new identity or aesthetic substitution.',
'render_profile':'Declared432square diagnostic and432x768film four-sample previews. Source camera repeats exact. Sparse Film303repeat pixels unresolved; strict pixel replay NOT_QUALIFIED, no threshold raised.',
'cache_safety':'Use exact source/manifests and canonical first303. Raw repeated controls preserved; Rdecoded controls equal. Native body changes are not qualified outside the rendered phase.',
'rights':'No new asset/provider/generation. Existing source rights not expanded and no publication/upload.',
'current_state':'Protected Pashtun20, horse80, tail430, camera425 and source references unchanged.404whole arms remain rejected; current phase is only human-pending.',
'au_reference':'Original video is faithful mechanics source, not costume/story adoption.480visible loading comparison added;510crest occlusion retained explicitly, no exact3Dangles invented.',
'au_deformation':'Segment/frozen/local-hand guards across140frames plus dense phase and reverse checks. No horse/body anatomy or garment patch to hide a failed arm.',
'au_performance':'Judge changing whole-arm task response rather than nonzero elbow numbers. No assertion that image continuity establishes fluidity or resolves global rigid torso.',
'au_contact':'Same local hand form, no new fist declaration. Hand/horse actual closed-mesh query zero inside/ambiguous, minimum24.94mm. Contact/arm coordination and full-speed credibility still need AV judgment.',
'au_surface':'Skin/cloth/horse/ground/shading unchanged. Preview noise and shadows are not a new surface aesthetic decision.',
'au_staging':'Accepted425camera unchanged. Film and revealing arm views are separate. Diagnostic crop does not qualify movie staging or clear the known spear problem.',
'au_reuse':'Package exact408source, frame provenance and failed controls; not general horse/actor reuse or backup/restore qualification.',
'sikh_scope':'Sikh-supporting leader only. No Gurkha/new protagonist/mentor role, principal face, external service or publication.',
'sikh_cloth':'No protagonist turban/uncover work. Existing cuff interface checked under right-arm edit; rest of wardrobe remains unfinished.',
'sikh_motion':'Only right rein-support loading/rise; no blanket approval of spear command, later landing, crowd, motorcycle or greeting.',
'sikh_geography':'Moonlit Punjab scene/camera frozen. No Pashtun landscape reuse or geographical authenticity claim.'}
assert set(A)=={o['id'] for o in p['obligations']}
write(D/'KNOWLEDGE_APPLICATION466.json',A)
ev=[bind(D/q) for q in ['C408_FRAME_REVIEW.json','C408_PHASE_REVIEW_V2.json','PHASE_AV_QUEUE_V2.json','c408-clearance-verification.json','C406_REJECTION.json','C407_REJECTION.json','PHASE_REVIEW_INTEGRATION.md']]
r=dict(packet_digest=p['packet_digest'],checks=[dict(id=o['id'],kind=o['check_kind'],status='PASS',action_taken=A[o['id']],observation='Scoped rule application/disposition only; not artistic or Director AV approval.',evidence=ev) for o in p['obligations']],hypotheses=[dict(prediction='Hand may hoist with metre-scale head travel.',observation='406did;408images remain near saddle/chest level.',response='Rejected406; bounded response and actual image review.',result='resolved'),dict(prediction='Bounded task may place hand inside rising chest.',observation='407did;408actual296..337closed-mesh query has zero deep/ambiguous intersections.',response='Moved workspace outward and added a pre-render numeric veto.',result='resolved'),dict(prediction='Right cuff or visible wrist may detach during response.',observation='Not observed in36right/film frames and seven reverse controls.',response='Retained guard/source bindings and deferred continuous judgment.',result='not_observed')],untested_hypotheses=['Movement may still read as robotic at full speed; Director AV must judge exact clip.'],adjacent_regressions='Frozen horse/tail/left arm/pole/torso/camera and local hand form guarded. Right hand/horse/cuff actual phase checked. Whole later action/cloth/boundaries remain unqualified.',stopping_reason='Complete scoped phase evidence presented for genuine human motion judgment, not a generic incremental production PASS. Original whole-arm failures and six remaining slots preserved.')
write(D/'c408-review-knowledge-review.json',r);g=pk.check_review(R,p,r);write(D/'c408-review-knowledge-gate.json',g);assert g['ready_for_review'],g
write(D/'REVIEW_PACKET_RECONCILIATION.json',dict(earlier_packet_preserved='c408-knowledge-packet.json',changed_review_consumers=changed,reason='Explicit fresh review-phase packet after tested phase-queue consumer integration. Does not repin or qualify old construction under changed code. Original construction evidence/native remains bound to its executed engine.',obligations_unchanged=p['obligations']==pk.read_json(R,str((D/'c408-knowledge-packet.json').relative_to(R)))['obligations']))
print('33scoped applications checked; AV remains pending.')
