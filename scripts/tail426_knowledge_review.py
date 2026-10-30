import json
from pathlib import Path
from movie_factory import production_knowledge as pk
R=Path.cwd();D=R/'results/tail426';p=json.loads((D/'knowledge-packet.json').read_text())
def b(x):return dict(path=x,sha256=pk.file_hash(R/x))
ev=[b('results/tail426/internal-review.json'),b('results/tail426/outputs.json'),b('results/tail426/reuse-proof.json'),b('results/tail426/encoded-review.jpg'),b('results/tail426/REVIEW_NOTES.md')]
notes={
'construction_interfaces':'Actual current owners read327:45 single-bone overlay curves. Replace only verified hair overlay, preserving native dock and all92 primary mesh/rig samples. Root/reverse/hock/ground/camera interfaces inspected.',
'reuse_envelope':'Accepted207 representation reused with metre-space gravity and actual recipient dock; no copied gallop force, source thresholds or whole-asset qualification.329 saved tail reused unchanged330.',
'vehicle_response':'Bike motion and all633 unaffected Sikh frames preserved by source identity. No vehicle, grip or braking correction claimed.',
'animal_coordination':'Exact accepted primary rearing preserved. New tail guide follows fixed anatomical dock with distal inertia/gravity; all intended frames and critical reverse phases inspected. Full-speed naturalness remains Director AV.',
'crowd_support':'Crowd remains unchanged source footage; no new crowd replication/finish or motion pass.',
'drainage_use':'Trail/ditch/terrain are unchanged source context. Tail ground clearance checked at poses; no new terrain repair claimed.',
'authority':'Director426 provisionally accepts425 camera and approves five tail cycles326..330 plus Pashtun reuse. Same original task/history; no spending/cloud/model/asset authority added.',
'strategy':'Ownership then source-preserving target, revealing root/phase proof, root correction, retained-target finish.328 root rejected before dense output; shorter render jobs follow measured per-frame time.',
'visual_gate':'Actual source and all new dense frames inspected, including root, airborne tail, landing/recovery and encoded interfaces. Known328 root failure retained; no human AV fabricated.',
'anticipation':'Predicted rigid owner, duplicate layers, blunt roots, stretched/solid tail, ground/hock cuts, snapping, primary drift, source timing/audio changes and shadow/framing regressions explicitly tested.',
'stopping':'Final330 slot completes same329 art and integrated cuts; no automatic extension or larger anatomy campaign. Human tail AV remains next meaningful review.',
'versioning':'Protected masters and425 cuts retained; reversible329/330 native derivatives, frame maps, hashes and decoded reuse checks recorded. Local commits are not remote protection.',
'economics':'No provider/cloud/new asset spending. Native render and engineering/admin failures retained; timing capture gaps and unknown token/cost usage disclosed.',
'representation':'World-space clumped groom and precomputed shape keys around fixed anatomical dock; no unsupported universal hair simulator. Collision appearance verified in this shot, not generically certified.',
'anatomy':'Horse body/chest/limb/rig exact across92 evaluated frames; no anatomy crafting or concealment. Only tail hair overlay changed. Primary-source and fresh reopen checks separate from tail art.',
'motion':'Primary276..367 rearing clock unchanged. Tail root and six dock samples preserved; distal chain uses damped length projection in world metres. All intended frames checked; biological fluidity pending Director.',
'secondary':'Tail secondary response only. Mane/cloth/dust remain frozen; no broadened simulation qualification. Current tail use limited to accepted action and425 camera.',
'look':'Same dark coat/light/425 camera and illustrated film; accepted Pashtun tail informs density/clump/readability without copying identity/lighting/gallop. Diagnostic background not a new look target.',
'render_profile':'Existing EEVEE16 720portrait retained. Measured roughly32–40s story frames motivated ten-frame jobs under unchanged600s boundary. Tests and actual reopen controls support transport, not art.',
'cache_safety':'Tail shape-key trajectories embedded in native derivative; no external cache dependency introduced. Actual source owners traced before editing. Native body/action and saved state verified.',
'rights':'Existing admitted project horse/material/audio/reference sources reused locally; no new external model, paid provider or distribution rights inferred.',
'current_state':'423 rearing accepted,425 camera provisionally accepted by426. Tail remains human-review pending until exact new media judged; no whole Sikh/trailer/release pass.',
'au_reference':'Supplied real-horse reference governs visible mechanics; accepted Pashtun and207 implementation govern proven film/groom technique;329 actual recipient proof establishes compatibility.328 failure remains negative control.',
'au_deformation':'Native anatomical dock and body unchanged; replace rigid overlay hair only. Actual root/hock/ground and phase controls plus all new story frames checked.',
'au_performance':'No body action retime or new horse rearing. Tail weight/follow-through source/pose evidence distinct from Director full-speed AV.',
'au_contact':'Root/dock and soft hair/hock relationships checked; no hard solid cut or ground penetration seen at intended frames. Generic collision/contact solver not claimed.',
'au_surface':'Current tail fiber material derives from admitted dark mane material; preserves primary coat/skin/cloth and night lighting. Actual full tail silhouette/clump/readability judged in recipient scene.',
'au_staging':'Provisional425 approach/bridge and lower leader camera unchanged; new tail does not reposition actors, line of action, torch or frame timing.',
'au_reuse':'All480 Pashtun and633 unaffected Sikh raw source frames reused.74 tail close frames replaced; decoded join/audio checks completed.',
'sikh_scope':'Sikh principal proxy and leader/crowd further finish remain distinct. Tail-only grant does not qualify or lower other actors or accepted Pashtun.',
'sikh_cloth':'Cloth/flag/tack are frozen original source; changed-tail interfaces checked only, no wardrobe or cloth simulation repair claimed.',
'sikh_motion':'Unit is tail-only secondary response around accepted primary rear. Sound/music/motorcycle/crowd timing unchanged. Director owns full-speed tail naturalness.',
'sikh_geography':'Same425 hill/night/camera and source chronology; every changed frame plus293/294 and367/368 boundaries checked.'}
assert set(notes)=={x['id'] for x in p['obligations']}
v=dict(packet_digest=p['packet_digest'],checks=[dict(id=x['id'],kind=x['check_kind'],status='PASS',action_taken=notes[x['id']],observation='Applied to scoped tail source/pose/image/encoded evidence; no whole-asset or full-speed AV approval.',evidence=ev) for x in p['obligations']],hypotheses=[dict(prediction='Animating tail bones alone may not affect the visible overlay.',observation='327 actual native inventory confirms45 overlay curves all parented to DEF-tail.001.',response='Replace verified overlay using adapted207 root-driven groom; preserve anatomical dock/body.',result='resolved'),dict(prediction='A numeric root pin may still look detached or blunt.',observation='328 actual raised brush edge failed;329 embedded/feathered root passes intended and reverse poses.',response='Correct visual emergence inside actual dock, retain failed evidence.',result='resolved'),dict(prediction='Finish may change body/action/audio or reuse unrelated frames incorrectly.',observation='92 primary samples exact, fresh330 selected snapshot exact329; final source/frame/audio identity verified.',response='Reversible derivative and affected-shot-only integration.',result='resolved')],adjacent_regressions='No known new frame-visible blocker in this tail use. Full-speed naturalness and AV remain Director-owned; principal proxy, supporting finish and generic physics/replay qualification separate.',stopping_reason='Five-cycle tail grant closes with complete intended-camera motion and both music cuts. No new spend, broader scope or automatic cycle extension.')
(D/'knowledge-review.json').write_text(json.dumps(v,indent=2)+'\n')
