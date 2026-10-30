import json
from pathlib import Path
from movie_factory import production_knowledge as pk
R=Path.cwd();D=R/'results/shot425';p=json.loads((D/'knowledge-packet.json').read_text())
def b(x):return dict(path=x,sha256=pk.file_hash(R/x))
ev=[b('results/shot425/internal-review.json'),b('results/shot425/outputs.json'),b('results/shot425/reuse-proof.json'),b('results/shot425/encoded-review.jpg'),b('results/shot425/REVIEW_NOTES.md')]
notes={
'construction_interfaces':'No source actor/cloth/contact adaptation. Source-bound camera-only handler; revealing339 and all74 changed camera frames inspected. Selected-state/native dependencies verified.',
'reuse_envelope':'Preserved original80 action/body and frame timing. Three rejected views retained; lower-left camera framing checked, not universal anatomy or supporting-character finish.',
'vehicle_response':'Existing bike approach/brake/take-off action retained. New camera tracking and actual cut frames reviewed; no new vehicle physics or grip qualification.',
'animal_coordination':'Exact accepted source80 action used at24fps, without repetition or retiming. All74 rearing-close frames inspected in new coverage; full-speed AV remains Director-owned.',
'crowd_support':'Crowd source unchanged; shared-space visibility and cut into its existing clearance checked. No crowd appearance/performance finish claimed.',
'drainage_use':'Terrain and ditches remain unchanged existing context. New framing reviewed for visible interfaces; this camera unit does not claim drainage/terrain repair.',
'authority':'Original424 ten-slot camera grant with425 lower-left correction on original task;9slots used through324. No tail, anatomy, new spending, installation, cloud, model escalation or publication.',
'strategy':'Source roles, expert-derived spatial requirements, camera-only method and representative worst-pose proof before dense render; failures retained and corrected internally.',
'visual_gate':'Every changed native frame and final encoded cut controls inspected. Known new-camera chest/torch failures rejected before dense render; direct AV not fabricated.',
'anticipation':'Checked revealing descent339, whole horse/spear/torch margins, source action, near-axial bridge and actual approach/greeting/response/crowd boundaries.',
'stopping':'Completed camera scope within original finite allowance; remaining slots not converted into tail authority. Director AV is the meaningful next review.',
'versioning':'Original masters retained, new native/encoded derivatives and exact hashes/manifests recorded. Premature byte-identity statement corrected with measured RGB comparison.',
'economics':'Local-only work, no provider/cloud/asset spending. Canonical jobs and source reuse recorded; engineering token/cost totals remain unknown, no invented savings.',
'representation':'New camera coverage uses original scene/actor data and named source-bound perspectives. Actor modeling and cloth methods not changed.',
'anatomy':'Original accepted body retained. Earlier424 low view exposing chest rejected; current425 descent339 compared with original approved appearance envelope. No anatomy-crafting restart or global anatomy pass.',
'motion':'Original frame interval276..367 retained; wider bridge consumes276..293 and closer view continues294 onward. Full-speed judgment queued for Director.',
'secondary':'Tail remains unchanged and explicitly parked; no new mane/cloth/tail simulation qualification. Camera-visible source interfaces reviewed only.',
'look':'Established moonlit scene, crest and full elevated torch persist across coverage; accepted Pashtun untouched. Principal proxy and supporting finish remain separate.',
'render_profile':'Installed Blender5.2 EEVEE path actually exercised;64 focused handler tests passed. Camera/profile inputs pinned, representative proof precedes dense render; RGB repeatability limitation recorded.',
'cache_safety':'Same native action, frame numbers and cached source state retained; no driver/pose/cloth edits. Saved-native and pose-proof dependencies explicitly bound.',
'rights':'Reused existing admitted project scene/audio; no new external model, asset or provider trial. No rights inferred from a new model generation.',
'current_state':'423 accepts rearing;424 authorizes camera work before tail;425 requests lower and less oblique leader view. No whole Sikh/trailer/release approval inferred; source315/80 history and retired anatomy preserved.',
'au_reference':'Accepted rear is faithful motion authority, existing scene is spatial/night evidence and422 cut is negative camera control. Actual new framing tested, not inferred from source existence.',
'au_deformation':'No new deformation edits. New camera sampled revealing pose339 and whole action; prior source limitations do not become a universal asset pass.',
'au_performance':'Primary performance and its timing preserved; images are not direct motion judgment. Explicit pending Director AV retained.',
'au_contact':'Existing rein/hoof/rider contact is unchanged; visible camera interfaces and encoded boundaries inspected. No new hand/hoof simulation claim.',
'au_surface':'No surface repaint or global relight. Actual source material appearance assessed within new view against accepted source and common night setting.',
'au_staging':'Approach readable leader, shared-space bridge and matched torch/crest/night response establish one place; near-axial geometry recorded, temporal interpretation pending Director.',
'au_reuse':'Reused633 Sikh source frames and all480 Pashtun frames. Only74 unique camera frames replaced; final decodes and exact join/audio comparisons performed.',
'sikh_scope':'Separate actors/scene/source roles retained; proxy identity, leader/crowd finish and tail not silently declared complete. No Pashtun asset downgrade.',
'sikh_cloth':'Source costume/cloth/cache unchanged, actual new view interfaces inspected; no garment construction or simulation repair claimed.',
'sikh_motion':'Current unit is lower-left leader camera only; source braking, rear and crowd timing retained. Real-time motion/audio remains Director review.',
'sikh_geography':'Actual shared rider/crowd/leader/hill geography and same torch/night anchors checked at intended portrait framing, including all changed frames.'}
assert set(notes)=={x['id'] for x in p['obligations']}
v=dict(packet_digest=p['packet_digest'],checks=[dict(id=x['id'],kind=x['check_kind'],status='PASS',action_taken=notes[x['id']],observation='Applied only to the scoped camera/source/encoded evidence. See actual internal review and source proofs; no broader asset or AV approval.',evidence=ev) for x in p['obligations']],hypotheses=[dict(prediction='New camera may expose unacceptable chest or lose established landmarks.',observation='Low/chopped-torch candidates rejected; final frame controls/all changed frames retain approved-body presentation and full torch/crest/night.',response='Scoped camera correction only; accepted anatomy/action retained.',result='resolved'),dict(prediction='Edit or encoding may alter source timing, protected Pashtun or sound.',observation='Source frame map, full decode,480/707 decoded reuse and old/new audio comparisons verified.',response='Exact source reuse and picture-only Pashtun concat.',result='resolved')],adjacent_regressions='No known new source/frame-visible defect within camera scope. Existing principal proxy, tail and leader/crowd finish remain separately open; human AV pending.',stopping_reason='Camera correction complete under9of10slots. Two complete music cuts queued for Director full-speed AV; no release pass.')
(D/'knowledge-review.json').write_text(json.dumps(v,indent=2))
