#409 — why the inherited horse chest forms a projecting fold

Status: completed diagnostic, not a repaired horse or production/form/motion pass.
One Director-approved diagnostic cycle270; no new sculpt, pose animation, asset,
model escalation, provider, cloud call, spending or upload. AWS remains parked.

## Conclusion and confidence

The lower chest is a connected skin junction between relatively torso-bound chest
mass and strongly articulating foreleg/shoulder tissue. In descent those regions
follow different transforms. Their connecting surface stretches/changes direction
without an active pose-specific shape correction to preserve a convincing pectoral
attachment. The earlier resting-shape reductions removed protruding volume but
left this deformation relationship intact. Their result can be a flatter ledge
instead of a rounded bulge. This is a strongly supported explanation of the
observed failure, not proof of one uniquely sufficient bone/weight repair.

The fold was not newly created by the final landing micro-motion. Matched controls
show lower-chest overhang in the pre113 geometry under the older motion too.
Fairing113 changes the manifestation, and the newer descent exposes the junction
more sharply. The evidence does not date the very first introducing edit in the
entire asset history, nor does it establish that another anatomy campaign will
succeed. Original raw restoration184 and later failed controls remain relevant.

## Completed counterfactual experiment

Actual source110 supplies pre113 shape-key arrays; this already includes earlier
106 chest reduction and must not be called the untouched raw donor. Current42 and
80 sources contain flat113. The diagnostic read actual110 rather than assuming an
offline reconstruction was correct. Replaying fairing113 on110 matches stored113
with maximum component error5.96e-8model-local metres.

|Actual shape|Old motion42 descent326|Accepted motion80 descent339|
|---|---|---|
|Before fairing113, actual110|Rounded/lower projecting chest; underside overhang at foreleg junction already present.|Lower mass/overhang persists as the foreleg and neck relationship changes.|
|After fairing113|Front/lower bulk reduced; flatter undercut/ledge remains.|Sharper projecting shelf remains at the lower chest/foreleg junction.|

See `matched-four-controls.png`: identical orthographic body-local projections,
lighting calculation, crop and triangle coverage across all four measured cages.
These are scientific visualizations of actual evaluated arrays, not Blender beauty
renders. Subdivision is omitted to expose the indexed underlying skin; existing
408native/shot evidence establishes the production-visible symptom. The chosen
old/new frames are representative descent samples, not perfectly identical body
postures or a calibrated perceptual-severity score.

Controls verified across source pairs:22514indexed vertices; exact pre113 and
flat113 shape arrays,84group names/weights,456rest-bone matrices, edges and triangles.
Changing only the shape leaves all evaluated rig matrices identical at each pose.
Every source file is hash-pinned; transient shape/modifier changes were restored.
New339flat export is bit-for-bit identical to retained124posed339. Both files'
64reported drivers are valid, with no known-source-defect entries. Embedded scripts
were disabled. A historical invalid-driver diagnosis is not evidence of this fold's
cause in these sources.

Fairing113 changes733vertices above1micrometre and moves the most-affected rest
vertex85.55mm in model-local coordinates. Maximum paired posed displacement is
83.86mm under each descent; changed-vertex means31.56mm(old) and28.70mm(new).
These are geometric measurements in asset coordinates, not physiological strain,
world-space forces, perceptual scores or progress credits.

## How this surface actually moves

A mesh is a connected set of points and faces. Bones supply coordinate transforms,
not flesh. Skin weights assign fractions of each point's response to different
bones. Conceptually ordinary weighted skinning evaluates a weighted combination
of transformed rest points; this rig also contains segmented B-bones whose local
bending transforms matter. The diagnostic retained531segment-joint matrices as
well as whole-bone matrices rather than assuming one rigid matrix per bone.

The actual skin is continuous across the chest/foreleg junction. When one part
follows the trunk and the next follows a rotating limb, their connecting faces
must bridge those positions. A sharp change in response or unsupported rest
contour can produce a stretched web, overhang or ledge. The engine has no general
instruction saying 'redistribute a horse's pectoral muscle naturally here.'
Subdivision can smooth that surface but cannot supply missing tissue behavior.

The retained accepted-action export193 isolates this response in horse-local
coordinates, excluding global/root movement. From crest333 to descent339:

- Breast support endpoints change only about0.006mm; their orientation is virtually
  unchanged. Across the183sampled half-frames their endpoint drift stays below0.049mm.
- Upper-arm bone orientations change about23.37degrees(left) and68.04degrees(right).
  Forearm root points move about131mm and363mm respectively.
- In a declared1608vertex connected chest-region mask,978points have both breast
  and forelimb influence. Those points move81.95mm on average from333to339.
  The303breast-majority points still move32.47mm on average: static support bones
  do NOT imply that all chest skin is rigid or purely chest-owned.
- Forty connected edges cross a breast-weight difference greater than0.2. One
  becomes2.86times its333length by339. This is a measured edge-length change, not
  evidence of tearing, a calibrated strain limit or a claim every crease lies on
  that particular edge.

These measurements support relative tissue-region response as the mechanism.
They do not isolate whether changing weights, anchor articulation, rest form,
segmented interpolation or a pose-specific corrective would be the sufficient
solution. Those independent interventions were not part of this diagnostic.

## Why removing the bulge did not remove the fold

Two distinct earlier operations matter.106moved lower-front points posteriorly
using a chest/breast-weighted spatial field (up to161mm from raw in the replay).
113then smoothed the actual Basis through100local neighbor-average iterations,
with limb-dominant points fixed and a spatial/weight falloff. It reduced mass but
neither redesigned the attachment nor changed weights, bone behavior or action.

The same displacement was added to every shape key, preserving their relative
corrective offsets rather than authoring new pose-specific corrections. In both
actual tested descent poses `corr.neck`, `corr.chin` and `corr.neck.2` evaluate to
zero. Therefore these stored correctives do not counter the fold at those poses.
Their existence is not evidence of an active correction or an active cause.

A rest surface can consequently become smoother/flatter while the moving
junction remains wrong. Removing a rounded protrusion can also make the remaining
underside read more sharply as a shelf. That is consistent with the four actual
controls; it is not evidence that restoring the old bulge is sufficient.

A further inspection trap: raw `mesh.vertices` and the evaluated shape-key Basis
are not the same surface here (up to168.87mm discrepancy in retained124). Reasoning
from the raw coordinates alone can describe the wrong resting shape.409uses the
actual110/Basis arrays and evaluated native cages explicitly.

## What this does and does not explain about earlier failures

Rest fairing addresses contour, not the entire pose-dependent deformation field.
Volume-preserving interpolation cannot guarantee correct anatomy or attachment.
Moving weights can remove a shelf while deforming a shoulder or damaging accepted
motion. Adding a pectoral mass/cage can fit an incorrect target more accurately.
Those are reasons the prior strategies were vulnerable; this diagnostic does not
retroactively prove a single cause for every failed cycle.

In particular,223's rigid-upper-arm control retained the shelf. We must not present
segmented upper-arm bending alone as the cause or simply repeat that failed test.
The evidence points to a coupled skin/attachment/form problem, not one magic
B-bone setting. No claim that all rigs, all agents or Blender are incapable is
supported. The bounded production conclusion remains that this crafting family
has not delivered our required horse/pose/quality envelope and stays retired.

## Process consequence and next decision

The micro-motion units were useful for getting bracing, rise and impact accepted,
but gross moving-form failure at their interfaces should not have been deferred
as optional appearance. Test the final action's revealing pose before declaring
a rest-shape or local-motion proof reusable. Reference-matched motion plus broken
skin is still a failed integrated result.

The next possible work package is a **proposal**, not automatic execution: define
one visible chest/foreleg-attachment target at339 and a genuinely discriminating
intervention/exit test that is different from the already failed ownership,
rigid-support, shape-fitting and donor methods. Exit requires natural connected
mass at339 plus unchanged accepted performance and revealing neighboring poses.
If no such new mechanism is available, do not renew general anatomy crafting;
present production alternatives and their creative compromises. This report does
not justify another unbounded repair grant merely by explaining the failure better.

## Tooling, effort and limitations

The first admission rejected a missing transport classification before a worker
existed. The next worker stopped at `PATCH_EXISTING_MESH`, before the diagnostic
handler or mutation loop. A missing closed-export ownership branch was repaired;
a regression test now exercises it. Failed records remain. Existing bounded
technical recovery retained task270/max270 and allocation7; no artistic slot reset.
The final two native exports succeeded. No new beauty frames or full clips were
rendered. This pass incurred disproportionate registration/planning/accounting
work relative to the diagnostic; record that as workflow overhead, not production
progress or a reason to broaden the framework again here.

Full offline regression:3086passed,16skipped,11deselected. Tests verify software
boundaries; they do not establish anatomy or motion acceptance. Strict307media
approval remains untouched. This is a specifically requested failed-asset audit,
not review-ready footage. Four-cell results and restoration are technically
verified; no new Director AV/form approval is claimed.
