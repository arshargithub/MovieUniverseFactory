#622false region cap rejected, pose held

Full trial again preserves raw source geometry/materials, every non-head bone, actual world hand/shaft/bridge, evaluated hand and horse. Source-facing error remains under0.019degrees. No new pose method was needed or promoted.

The revised region FAILS by incorrectly excluding a lower-jaw point, not by causing a new deformation. Actual vertex310before[7.43346,-28.86245,5.38183]is0.1294mfrom the head pivot and73.9mmABOVE neck01; it lies inside620original whole-head sphere/plane, which did not fail for this point.622replaced that valid skull coverage with a cap at the head-bone pivot and a115mmcylinder, which incorrectly treats lower jaw/chin as frozen. Result60.05mmis the intended head yaw of that face vertex. Both failures and byte-exact code snapshots remain; no accepted native changed.

Retrospective: the two guard-region trials were inconclusive for complete readiness, not evidence that the source head turn cannot work. Stop substituting bone pivots for anatomical skin boundaries. Retain the valid620whole-skull envelope and add only621measured lower-neck extension anchored above actual clavicles. Keep shoulder/lower torso protection and numeric tolerance. Save full source/current/mask arrays at276/296/301/302so any further region issue can be analyzed offline rather than consuming repeated native trials. Actual revealing/film observation still vetoes a numerically valid but unnatural pose. No source-region or threshold change can create artistic acceptance.

Next623is same head pose with corrected union of known skull plus bounded cervical region;140frame full guard then four-pose review. Same task, existing626ceiling; no new spending/model calls or whole-leader/hoist claim.
