# Director509 — references, review reliability and production strategy

2026-11-06. Audit and externally researched recommendations, not a production
implementation or a new reviewer qualification. Production remains paused for
this requested assessment. Sol6.1 High remains the all-stage default.

## Conclusion

Both review judgment and enforcement/application have failed. This is not
explained primarily by missing instructions. Several relevant requirements and
references were already present. Adding another reminder to “review carefully,”
more familiar test images, or another named planning stage would not resolve it.

We need evidence that answers each important question, independent ways to
challenge the result, and much tighter control over what a successful check is
allowed to establish. A correctly enforced gate can reject absent or contradictory
evidence deterministically. It cannot make an inaccurate visual observation true.
The current automatic hand reviewer remains unqualified. No honest proposal can
promise airtight visual or motion judgment by an LLM.

Your acceptance closes the exact static grip/wrist decision. Palm finish and
possible upper-arm twist are explicit deferrals, not successful checks. The new
upper-arm observation also exposes a weakness in the previous review's wording:
it described the full arm as credible without sufficient corroboration. Changing
the upper arm was methodologically permitted; its naturalness was not guaranteed
by that permission or by preserving unrelated assets.

## What this audit examined

The case ledger contains 16 representative findings from the original Pashtun
audit, outcome/arm-motion audits, actual reviewer calibration calls, grip
construction, and the latest wrist correction. It binds original records and
specific source-code witnesses. I inspected the current palmar and shot-close
images again. I did not independently rewatch every historical render, reproduce
every cycle, or execute a new motion review. Earlier motion observations are
attributed to their preserved audits and Director judgments, not invented as new
full-speed observations.

`CASES.json` distinguishes observations, inference and proposed corrections;
`SOURCES.json` binds local evidence by hash; `ACCEPTANCE.json` records the exact
accepted scope. The historical records, failures, counters and stopped methods
are preserved. This audit does not silently make past review scores correct.

## Where the failures occurred

### 1. The visual judge was demonstrably wrong

In485, Sol passed the Director-rejected current grip, including a second screen
with multiple views and a physical reference. In490 it passed that rejected
grip again. Astra matched the five known labels in492, but in the later460
candidate it still offered favorable observations despite hidden contact and
partial readiness. The formal boundary blocked qualification; its favorable
wording was nevertheless misleading. The496 audit preserves that failure.

Consequences:

- Better references and more views help establish evidence; they do not certify
  the reviewer interpreting them.
- Repeated angles or repeated known candidates are not independent test cases.
- Switching models, changing prompts, or fresh context is not a qualification.
- Two model opinions can share the same mistake. Majority vote is not an
  independent physical check.
- A formally withheld result can still mislead if the accompanying explanation
  calls the failed anatomy credible. Handoff prose must respect claim scope too.

### 2. We validated proxies instead of the original outcome

The spear could be close to fingers without being enclosed by a fist. Contact
guards could pass while the index projected outward. Surface smoothing could
improve relief while retaining the strained wrist pose. A continuous animation
curve could still create a locked, robotic arm. Each proxy was locally useful;
the error was allowing it to answer a larger question.

The465 arm audit is especially important for motion transfer. It found an arm
target constrained to a fixed shoulder-relative direction and sparse keys with
repeated endpoint values. All92 pictures had been viewed. That was not evidence
of full-speed naturalness. The reference already existed: the method and review
did not adequately apply its coordinated timing and articulation.

### 3. Our evidence could measure the wrong thing consistently

The502 work exposed an axis overwrite of about158 degrees. Its numeric checks
and intended cut were not addressing the same visible region. In553, cameras
followed hidden native finger bones while the visible donor fist stayed fixed.
In555, new view aliases fell through to a different rendering backend; matching
camera and sample declarations did not make the images equivalent. These were
caught, but they consumed cycles and made visual comparison less reliable.

Use an independent witness for coordinate frame, object ownership, handedness
and actual renderer output. An optimizer and its validator using the same wrong
axis are correlated failures, not corroboration. These checks need no additional
LLM calls when they can be calculated directly.

### 4. Small task scope narrowed our attention too far

Micro-tasks helped convergence. They also created a risk of declaring the local
patch successful while its interface remained wrong. The wrist could not be
judged without the fist, forearm, elbow and mounted support context. Conversely,
a full character rebuild would have been wasteful.

The right distinction is **small construction scope, sufficient review scope**.
The influence region is defined by actual coupling, not only vertex groups or
the file names the edit touched. In508 the preservation digest deliberately
excludes allowed same-arm bones. That is appropriate for detecting unrelated
changes, but cannot detect an unnatural permitted arm change. Same-arm torsion
therefore needed its own evaluated anatomical/visual check. The existing physical
grip reference did not establish that full-arm posture.

### 5. Retrospective records can become compliant without being discriminating

`scripts/grip508_stage.py` constructs one wrist-related cause and applies it
across open retrospective gates. `grip508_record.py` can close intervention
evaluations as inconclusive. The machinery preserves history and prevents some
silent resets. It cannot establish that a copied explanation addresses each
actual failure, including implementation and evidence failures.

The original Pashtun audit already identified a related pattern: relative
improvement was mistaken for meeting the known screen standard. Its counts
(291 Director inputs;93 tagged with preventable defects/missed requirements,
including58 repeat/regression cases) are historical overlapping audit categories,
not a fresh census or a model-accuracy estimate. There is no evidence that simply
accumulating more rules eliminated that underlying pattern.

### 6. Fresh source hashes do not make a retrieved interpretation current

The fresh509knowledge packet exposed another application hazard: the curated
`current_state` action still summarizes397–401exhausted allowances and historical
horse choices. Its linked source now contains later decisions through509. The
core correctly says original/current authorities prevail, so this is not a grant
reset or an execution bypass; it is a stale interpreted capsule that a hurried
planner could mistake for current state. Hash freshness catches changed bytes,
not obsolete meaning inside a catalog action.

For this audit, I reconciled the exact509append, archived the previous source
pin, verified all prior source bytes and the other catalog/source records stayed
unchanged, and generated a fresh planning packet. I did not silently rewrite the
catalog's historic authority interpretation. The next hardening package should
make dynamic current authority a separate source-bound field and test conflict
with a stale retrieved capsule. Adding the full growing history to every packet
is not a solution. Carry only relevant source excerpts, claim/deferral records,
current authority and an evidence index; fetch exact deeper history when a
conflict or retrospective requires it. Context compression must preserve those
bindings and contradictory evidence. No measured whole-chat token saving is
claimed.

## Reference readiness: what should change

Retain378's existing reference-readiness gate. Strengthen its application around
the **questions a work unit must answer**, rather than the number of references.

For each consequential criterion, record:

1. The question and positive observable target: for example, thumb opposition
   with the shaft enclosed, or the forearm dropping while the upper arm remains
   relatively quiet.
2. The exact reference, source, usage rights/status, relevant view or time range,
   and whether it is real capture, scan, illustration or generated media.
3. Its role: anatomy, mechanical behavior, motion/timing, costume authenticity,
   identity, film style, staging or audience effect. Multiple roles must be
   justified separately.
4. What it cannot establish: a hand cast does not establish live skin finish;
   an illustration does not establish cloth topology; a cropped wrist does not
   establish upper-arm torsion; one camera does not recover hidden3D motion.
5. Coverage gaps and how they will be resolved before construction or before a
   dependent claim. A critical unanswered question cannot be marked ready simply
   because a reference field is populated.

For substantial motion work, a real video reference is the default requirement
for pace, load transfer and phase transitions. Use your existing Nihang footage
as the authoritative action reference. Record normal playback rate and source
timecodes, event boundaries, contact changes and the limbs carrying the action.
Supplement it only where the relevant feature is hidden or an interpretation is
uncertain. A second view informs the hidden question; it does not silently
replace your chosen performance.

Search for suitable real footage first when more is needed. If licensing/access,
occlusion or authenticity prevents obtaining a useful reference, ask you for the
missing footage with a specific description of the question it must answer.
Do not launch construction and hope to reconstruct that missing knowledge later.
Search can establish that footage exists without granting permission to download,
redistribute, train on or incorporate it into the released film.

Generated images remain useful for agent-owned visual exploration. Generated
video may be useful for staging or performance alternatives, with your spending
approval. Neither becomes physical ground truth simply because it looks
convincing. Corroborate anatomical/physical claims using real capture, anatomical
sources and measurable constraints. A generated action may itself contain the
wrong grasp, weight transfer or cloth behavior. VideoPhy-2's action-centric human
evaluation illustrates this general risk; its historical benchmark numbers are
not estimates of our current provider or our shots.[1]

Reference sufficiency is revisited when a new failure reveals a missing
question, the method changes, or a retro cannot discriminate “unclear target”
from “clear target, inadequate construction.” More reference gathering should
stop when the missing information is available. The latter failure needs a
method decision, not another mood board.

## Review: a concrete proposed contract

Extend existing378/463/485 records; do not build another parallel framework or
replace the canonical controller. The following are implementation proposals,
not claims of changes already deployed by this audit.

### Before execution

- Define claim IDs from the original audience outcome and expert lenses.
- Bind positive reference coverage and anticipated failure examples per claim.
- Declare allowed changes, frozen domains, and the wider influence region.
- Specify the earliest cheap falsification: worst contact view, first bad motion
  transition or whole-arm silhouette before material finishing/full rendering.
- Separate a usable reference from a qualified asset or a qualified critic.

### After execution, before declaring success

1. **Evidence integrity:** verify actual artifact, time/frame, camera, renderer,
   resolution, visibility and subject ownership. Include a neutral diagnostic
   view where lighting/material could disguise form; retain intended film view.
2. **Claim observations:** compare frozen candidate and reference directly.
   Each verdict cites the revealing image region or source/candidate time range,
   what is visible and why it supports or contradicts the target. Missing or
   ambiguous critical evidence is NOT_RUN, not benefit-of-the-doubt PASS.
3. **Independent technical vetoes:** check handedness, shaft enclosure versus
   mere distance, segment lengths, contact/slip, discontinuities and relevant
   torsion. Calibrate a numerical test on an unchanged positive control before
   trusting it. A mechanical pass does not earn a naturalness pass.
4. **Influence-region review:** inspect all allowed coupled changes as well as
   frozen-domain preservation. A new elbow solution requires shoulder-to-hand
   posture and evaluated skin/cuff review, including a revealing view.
5. **Original-outcome reconciliation:** does the whole visible result answer
   the original request? What might still pull a viewer out of the scene even
   if it is absent from the checklist? A genuine omission routes back to the
   affected plan, not to a new routine Director approval.
6. **Claim-specific disposition:** preserve contradiction/uncertainty. Do not
   average it away with other successful cells. Technical readiness, agent
   observations, Director acceptance, approved deferrals and release approval
   remain distinct. A presentation labeled progress must not imply closure.

This review can run in the main chat with a frozen result and explicit
counter-evidence; no extra model session per stage is inherently required.
Structural checks should be deterministic. Visual confidence must be earned
empirically in the relevant domain. Current automatic hand-art acceptance stays
unqualified; this report does not propose bypassing485 by relabeling it manual.

### Additional motion evidence

Use paired normal-speed reference/candidate clips with frame and elapsed-time
metadata. Compare event order and **actual elapsed durations**, not just
normalized pose positions. A time-warped alignment can aid shape comparison but
must not erase a too-slow rear or a hurried preparation.

Annotate action-specific events: brace/contact, head dip, push-off, rising body,
apex/brief hold, acceleration into landing, impact, recovery and rider/prop
response. These are illustrative event types, not one universal horse template.
The chosen reference determines the actual events. Review dense frames at
contact/high-acceleration transitions and continuity handles around micro-units.
Then assess the integrated sequence at intended speed/framing.

Plot a few informative trajectories—hoof, head, wrist, elbow, spear tip—and
relative angles/velocities to reveal plateaus, snaps, foot sliding or a fixed
elbow relationship. Measure in declared coordinates with camera effects
separated where possible. Single-view2D landmarks are evidence with uncertainty,
not exact3D joint truth or ground reaction forces. Naturalness, intention and
weight cannot be inferred from smoothness alone. VBench's separation of video
quality into distinct dimensions supports this decomposition; it does not
qualify our biomechanics.[2]

Director313 remains the full-speed AV judge. Neither this audit nor still-frame
inspection fabricates that modality. Agent temporal analysis and technical
vetoes should eliminate predictable defects before that review, without claiming
that video-language-model judgment has been qualified. Temporal-understanding
research provides a caution about relying on frame-level spatial ability; its
specialized benchmark failures do not measure Sol/Astra on our footage.[3]

## Better retrospective and stopping behavior

Classify each failed trial as target/reference insufficiency, wrong construction
representation, implementation defect, inadequate/mismatched evidence, reviewer
escape, adjacent regression, or a combination. Cite a concrete witness. Do not
reuse one root cause across unrelated gates without justification.

Every proposed remedy must predict a discriminating result. For example:
“If the camera follows obsolete bones, the rendered fist will miss the declared
crop despite stable donor vertices; a source-fixed camera should recover the
same visible subject.” Compare the actual result with that prediction. Repairing
an import error is an implementation recovery, not improved hand anatomy.

Use existing no-progress/method-retirement and allocation rules. Also ask whether
the unit is too large, too isolated from its interface, or aimed at an inaccurate
target. Narrowing is useful when a smaller perceptual outcome can be judged
independently; it is harmful if it hides the context causing the defect.
Keep cumulative failure history and spend. Requesting more cycles cannot itself
be the recommendation after repeated failures with no new discriminating method.

## External research: promising capabilities and important limits

| Capability | Where it could help us | Status and recommendation |
|---|---|---|
| Blender motion paths and existing evaluated rig data | Make locked wrists/elbows, hoof trajectories and discontinuities visible before expensive final renders. | Motion-path visualization is documented in Blender.[4] Prefer a small admitted diagnostic over another tool stack. Handler integration and evidence qualification still required; no new native work here. |
| MediaPipe Pose Landmarker | Assist human head/shoulder/elbow/wrist tracking across reference and candidate footage. | Official task supports image/video and image/world-coordinate landmarks.[5] It does not establish a correct closed fist, a hidden joint, or horse anatomy. Optional feasibility candidate; software/model/dependency rights and this Mac's performance are not fully qualified here. No install or trial recommended as a prerequisite. |
| DeepLabCut / SuperAnimal | Potential animal-landmark evidence for head/limb trajectories, reducing manual point annotation. | Official project supports custom landmarks and quadruped pretrained models.[6] Horse-specific visibility, hoof/foreleg coverage, accuracy, model rights and runtime costs remain unqualified. Consider only if manual tracking is a measured bottleneck; do not replace reference review with its output. |
| OpenRV | Compare image sequences with wipes, frame scrubbing and consistent presentation. | Official VFX/animation review viewer; wipe comparison is documented.[7] Top-level license is Apache2.0 with third-party terms.[8] Mac build/setup effort remains a cost. Useful workflow precedent; first improve our existing gallery/export before installing it. It fixes presentation, not anatomical judgment. |
| GVHMR human motion recovery | Illustrates video-to-human-pose initialization, potentially reducing hand-keyed body motion. | Current project license limits use to educational/research/nonprofit and directs commercial users to seek permission.[9] Not an admitted free commercial production route; no trial or integration proposal. Human-body recovery also does not solve horse motion or precise spear contact. |
| Generated video as a realization/reference route | Short nonrecurring performances or choreography exploration, especially when native construction is disproportionately hard. | Conditional route, not a mandatory reference source. Evaluate entire shot continuity, styling, prop/contact and edit control. Your rejected Nihang tests show that a beautiful image and plausible motion can still fail film coherence and performance. Requires bounded approval/cost/rights screening before another trial. |

These are researched capabilities, not locally validated integrations or promises
of commercial suitability. No cloud compute, new provider/model call, asset
transfer, installation or purchase occurred in this audit.

## Broader production lessons beyond the reviewer

1. **Choose representations to match the task.** The physical hand donor helped
   establish full-fist form where repeated procedural finger fitting had not.
   It introduced wrist registration, ownership and moving-binding obligations.
   A coherent source is useful raw material, not a free pass for integration.
2. **Qualify extreme deformation before surface polish.** Body/neck joins, cloth
   routing and horse shoulder interfaces need worst-pose proof early. If a mesh
   cannot sustain the planned action, stop patching shading as if it were the
   cause. Keep original assets and reversible derivatives.
3. **Plan contact and motion together.** Hand-pole, rider-horse, belt-cloth and
   hoof-ground are coupled systems. A world-fixed scan good at frame276 does
   not establish a moving fist, skin normals, shaft binding or sleeve behavior.
4. **Work in performance phases, then reintegrate.** The prep/apex/landing
   micro-motion approach improved the horse work. The drop and hoist need the
   same treatment, preserving complete gestures and continuity handles rather
   than protecting a rejected angle or a fixed elbow ray.
5. **Use production framing as a requirement, not camouflage.** Your acceptance
   can legitimately tolerate palm finish at this shot. The revealing view remains
   evidence; a closer future shot reopens that deferment. Avoid spending on
   invisible polish while structural/hero-shot defects remain.
6. **Test style coherence explicitly.** Pashtun is the accepted same-film floor;
   new principal/supporting cast, terrain, generative inserts and sound must fit
   that illustrated larger-than-life language. Anatomical reference does not
   import photorealism; generated fidelity does not automatically improve a film.
7. **Separate reference, reuse and approval.** An image establishes a direction,
   a scan provides geometry, a rig provides controls, and a Director judgment
   accepts an exact scope. None substitutes for the others. This would have
   reduced the Pashtun image-matching trap and several later static/moving errors.
8. **Observe process cost as well as render cost.**508 charged five slots but
   authored one actual pose candidate; its remaining work diagnosed/repaired
   evidence or implementation. This is not five artistic improvement cycles.
   Track these categories to find efficiency opportunities without inflating
   perceived progress. Existing records do not provide exact whole-chat tokens
   or net creative labor; do not invent a savings percentage.

## How to test the proposed improvement

First extend existing evidence contracts in a bounded engineering package. Add
tests that deliberately supply a wrong renderer, obsolete landmark owner, missing
critical view/phase, generic unrelated retrospective cause, and an allowed-domain
change with no corresponding review obligation. These should be rejected by
software or explicitly remain semantic challenges; do not claim software can
understand every cause string. Good controls must still pass.

Then run a small reference/reviewer challenge before calling it qualified:

- Freeze criteria and labels before review; use unfamiliar source families and
  poses as well as the known regression cases. Split by source family, not by
  another angle of the same cast.
- Include severe failures, credible scoped positives and intentionally ambiguous
  cases. The accepted508grip can be positive only for the accepted static claim;
  palm finish/upper-arm are not whole-arm positives. No moving label follows.
- Test motion separately, including a plausible still-frame sequence with wrong
  timing and a good performance with misleading camera motion. Timing-changing
  controls need real AV judgment; frame hashes cannot label naturalness.
- Report severe false passes, false rejections and appropriate abstentions by
  domain, plus exact sample size and source families. Zero observed errors on a
  small set is not zero true risk. No confidence percentage from familiar five
  controls; no automatic cross-domain qualification.
- Keep prospective escapes: a defect you find after an agent said the relevant
  claim passed. Also count adjacent regressions, reference-readiness misses and
  known-failure recurrences per actual Director review opportunity. Track
  construction, implementation recovery, evidence repair and admin separately.
- A severe miss suspends the affected acceptance claim/profile until analyzed;
  retain useful diagnostic capabilities and do not erase failures or blindly
  escalate the model.

Qualification remains a deliberate scope-bound Director decision under485. This
audit authorizes no live reviewer calls and adopts no new numeric pass threshold.
Use the minimum representative test needed for the next production decision;
do not turn calibration into an unbounded second production.

## Critical challenge to this proposal

More checks can increase false rejections and administrative cost. Apply dense
reference/pose evidence to high-risk interfaces and hero performances, not to an
S3 link or an unchanged distant silhouette. Optional defects may be deferred by
an explicit visibility test; unknown critical anatomy cannot be waived by an
agent's optimistic prose. Existing finite effort/method stops still apply if
evidence remains ambiguous. Infinite checking is not an alternative to a bounded
method decision.

Extra viewpoints can disagree because of projection, intended stylization or
different physical loads. Resolve the specific reference role and actual3D
interface; do not force every image to match every other image or impose a
universal elbow angle. A stylized film can exaggerate motion while preserving
recognizable weight, gesture and causal order.

The author and reviewer can share blind spots even with separate prompts.
Independent measured witnesses reduce some shared failure modes; they do not
make model opinions independent. A genuinely held-out semantic challenge needs
labels withheld from the reviewing runtime and new source families. Known cases
already in this chat are regressions. Once a test failure informs a prompt or
method change, keep that case as a regression and reserve another untouched
challenge; do not report tuning accuracy as validation accuracy.

The additional source/claim manifest must replace repeated summaries, not add a
second growing history to every stage. Preserve canonical records and archived
failures on disk; carry a small current slice with explicit retrieval pointers.
Review-output changes should be implemented as one bounded extension to the
existing controller, with negative controls, rather than another broad workflow
rebuild. Measure actual escaped defects and effort before claiming improvement.

## Recommended next package and exit criteria

**Reference-and-review contract hardening, followed by a non-production proof.**
Connect reference coverage, allowed-change influence region, actual evidence
metadata, claim-specific verdicts and retrospective cause/effect in the existing
controller. Reconcile stale interpreted current-state capsules against dynamic
source-bound authority. Test deterministic omissions and preserve a well-formed bad-method
negative control to expose the semantic boundary. Prepare the exact existing
Nihang reference ranges and accepted static grasp as inputs for the later drop
unit; do not author that motion yet.

Deliver a concise proof matrix showing what is mechanically enforced, what
remains human/model judgment, which adversarial controls were caught, and what
the next real production review can legitimately establish. Exit requires no
lost histories/limits/deferrals, no bypass of485/313, passing relevant software
regressions, and candidly reported semantic failures. No claim of fewer Director
inputs until a prospective production trial demonstrates it. Then resume the
initial-drop micro-motion with its original phase reference, followed by hoist;
upper-arm torsion must be included before those moving claims can pass.

## Research sources

Checked2026-11-06; technical recommendations above are our inferences from the
documented capabilities, not endorsements or qualification by their authors.

1. [VideoPhy-2, authors' paper](https://arxiv.org/abs/2503.06800).
2. [VBench, authors' paper](https://arxiv.org/abs/2311.17982).
3. [Time Blindness / SpookyBench, authors' paper](https://arxiv.org/abs/2505.24867).
4. [Blender motion paths manual](https://docs.blender.org/manual/en/4.4/animation/motion_paths.html). Versioned official documentation; local exact-version integration not tested.
5. [Google MediaPipe Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker).
6. [DeepLabCut official project](https://github.com/DeepLabCut/DeepLabCut), pretrained quadruped/custom-model documentation.
7. [OpenRV official review/wipes documentation](https://aswf-openrv.readthedocs.io/en/latest/rv-manuals/rv-user-manual/rv-user-manual-chapter-four.html).
8. [OpenRV official repository](https://github.com/AcademySoftwareFoundation/OpenRV), [top-level license](https://raw.githubusercontent.com/AcademySoftwareFoundation/OpenRV/main/LICENSE); third-party terms require separate review for an actual installation.
9. [GVHMR current project license](https://raw.githubusercontent.com/zju3dv/GVHMR/main/LICENSE). Project's stated restriction; no legal conclusion about rendered-output ownership is inferred.
