# Arm-performance review escape460

Director verdict: FAIL. The457–458rearing correction recommendation is withdrawn.
The459comparison exposed the existing defect; it did not create it. The source
clip/camera/horse motion have not changed. This pass audits and proposes; no scene
edits, new artistic cycles, spending or model escalation.

## What the reference actually shows

Actual supplied reference frames471/480/489/498/510/549were re-inspected, retained
in reference-arm-phases.jpg with source clocks. At the ground-tap/loading phase,
the spear hand is low and that arm visibly lengthens downward, rather than
holding the hand at chest height on a shelf-like forearm. The rein arm reaches
forward toward the horse with an open, responsive elbow. Through the upward
command, the spear hand rises and its elbow changes with the task; the rein
hand follows the horse/head relationship without forming a second rigid bracket.
These observations govern physical performance, not identity/costume/camera.
Blur/occlusion and2Dprojection prevent claiming exact reference3Djoint angles.

## Concrete source causes

1. Historical anchor: nihang_spear455.station_candidates has angle=90 as its
   default. The earlier station solution explicitly targeted a right-angle
   elbow. There is no current general rule requiring every elbow to be90, but
   the later construction inherited that source posture.
2. Local perturbation instead of re-established performance: lift457 adds small
   pulling/lifting offsets to the old hand/pole path. At303it adds zero offset,
   preserving the bad plant silhouette. It then pulls6cm toward the body and
   lifts at most12cm, with a bounded elbow-plane preference. Target poses were
  310/324/333; the actual plant303was not a discriminating static target.
3. Actual recorded lift metrics are78.45–103.76degrees at314–333, forearm
   elevation approximately0–15.45degrees above horizontal. At303the elbow is
  98.58degrees and the forearm elevation−11.27degrees. Those are variations of
   the rejected bent-arm family, not the near-straight plant seen in the reference.
4. wrist457 primarily neutralizes wrist rotation and adds a temporary4.5cm
   supporting-arm clearance shift in303–333. Outside that interval the shoulder,
   elbow and wrist positions are unchanged. At276/333/343/367the retained rein
   elbow angles are91.30/91.52/89.66/90.22degrees. The hand alignment correction
   did not establish a natural rein-arm performance. Middle-interval rein values
   in evidence.json are explicitly source-only, not falsely labeled new measurements.
5. Whole-chain geometry was constrained to the old endpoint solutions. Reach
   and body/pole contact were solved around that inherited posture. Larger
   purposeful hand-path changes, a new grip station if needed, and natural
   shoulder support were not actually demonstrated. Retaining digit shape is
   reasonable; retaining an unapproved arm/prop path is a method choice.

## Why internal review did not reject it

This is a planning/method/judgment failure under already existing rules367/386/
397/456, not a missing knowledge source or a new creative preference.

- The positive target was watered down to “not exactly locked at90” and “forearm
  changes elevation.” Numerical variation was accepted as evidence of natural
  motion. Reference phase silhouettes and functional hand placement were not
  enforced as separate acceptance cells.
- The reference was named in planning and assessment prose, but the actual
  reference plant pose was not demonstrated against the candidate plant pose
  before handoff. The side-by-side video was only made after Director request.
- The right-arm micro-unit was scoped around wrist alignment/clearance. The
  final integrated review nevertheless described natural supported arm behavior
  without qualifying the elbow's reference-driven support motion.
- Actual frames were viewed, but interpreted with the builder's small-change
  rationale and scalar ranges as anchors. Viewing92frames does not compensate
  for asking the wrong question about each frame. The previous claim that the
  forearm no longer looked horizontal and the elbow was now coordinated was
  too strong and is withdrawn.
- The proof writer accepts a status string/no-open-defect assertion; it cannot
  visually compare reference anatomy. The final close helper applies a shared
  success observation across non-AVrequirements. The current integrated leader
  requirement says “retain qualified poses,” so preservation propagated a false
  artistic premise instead of testing original positive performance again.
- Useful collision, ownership, cache and transport checks passed. They could
  not test this pose mismatch. The manual DirectorAVqueue was therefore reached
  with a frame-visible failure that should already have blocked it. Deferring
  full-speed judgment to the Director does not excuse that escape.

## Repair plan — proposed, not executed

Keep accepted horse rear80, tail430, camera425, timing, appearance, local finger
forms and bit endpoints. Reopen human shoulder/elbow/wrist paths, the spear's
hand/shaft station and trajectory, and hand-end reins where needed. Pole-input
changes invalidate the old dependent flag cache. Do not relax body collision,
segment lengths or hand/shaft contact to obtain a straight-looking arm.

A. Spear plant/loading: first prove the low hand and almost extended arm at
   actual ground contact, with shoulder, elbow, wrist, full shaft and tip visible.
   Bind corresponding reference tap frames and mark observed landmarks. Choose
   the grasp station and shaft placement from this whole pose, rather than
   imposing90degrees or preserving the old hand endpoint. Retain the fist's local
   anatomy only where it remains compatible. If grip needs a changed station,
   choose a consistent station or explicitly animate an open-hand regrip; never
   slide a closed fist along the shaft.
B. Rein support: prove the straighter forward/downward reach at loading, crest
   and landing, with a responsive elbow and neutral wrist. Derive hand travel
   relative to the fixed horse/head, not a static right-angle pose. Permit the
   hand-end rein curve to change, preserve bit endpoints, and test horse/arm/cuff
   clearance. Wrist alignment alone cannot pass this unit.
C. Spear hoist and settle: connect the accepted plant to the reference command,
   using a purposeful hand/shaft arc and coordinated shoulder/elbow motion.
   The forearm must visibly leave its shelf-like presentation where the reference
   does. A passing plant or one well-posed crest cannot qualify the transition.
D. Integration: verify phase boundaries, both arms together, fingers/reins/shaft,
   face occlusion and costume deformation; rebuild the flag only after primary
   pose/motion-source checks pass. Render the complete action once those proofs
   pass; compare reference/current at1x with source labels before handoff.

These are independently judged micro-proofs within the original task and shared
allowance. Do not force all four into the one remaining cycle or infer any new
budget from this audit. No need for a new reference provider or Astra at this
stage: the reference is adequate; translation into targets/method/review failed.

## Review changes proposed for this repair

Use a compact phase/arm acceptance matrix with distinct cells:
reference frame/observed feature → candidate frame/observation → relevant metric
and camera → verdict and largest mismatch. Both arms and plant/hoist/hold/landing
must be covered. A clear frame-visible mismatch vetoes all preservation/transport
success. A missing/occluded critical landmark remains NOT_RUN.

Start with target poses and film-size overlays beside the actual reference,
then revealing diagnostic views. Quantify internal elbow angle, normalized reach,
forearm inclination in world AND projected camera space, hand position relative
to shoulder/withers and shaft-tip contact. Establish phase-specific bands from
reference interpretation and plausible3Dform; do not turn an illustrative angle
or uncertain2Dmeasurement into another global joint lock. A changing value is
not by itself a PASS.

Use the actual394candidate as a negative control. If the proposed review still
accepts its high bent-arm plant, horizontal-looking spear forearm or rigid rein
support, the review is not calibrated. Stage contracts can require evidence and
reject absent cells; they still cannot make same-agent visual judgment infallible.
This is an application/acceptance correction, not a reason to build another
large workflow or claim a software validator can decide human naturalness.
