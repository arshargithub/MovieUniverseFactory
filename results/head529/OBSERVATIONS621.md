#621failed-guard localization and actual three-view diagnosis

Four source poses276/296/301/302reproduce620exact outside-head failures while retaining guardFAIL. All non-head bones, hand/shaft/horse and raw geometry/materials remain unchanged. No complete artistic result or motion candidate qualified.

Actual worst evaluated vertices are16413,42441,25312,7510. Each lies only25.5..25.7mmbelow the neck01cutoff landmark, at0.123..0.134mfrom the head pivot. At276the source witness is[7.43219,-28.96505,5.28221], while actual clavicle heads are at5.22984and neck01at5.30792: this vertex is lower-neck skin52.37mmabove the clavicles, not torso/arm. The previous sphere/neck01minus25mmplane cut through this intended cervical transition. Do not change the1e-5max numeric transport bound.

All ten returned matched/reverse/torso-front images inspected in DIAGNOSTIC_VIEWS.jpg, including full296matched,reverse and front. Facing reads coherent with torso; eyes/beard/turban stay joined and no visible new neck kink or loose accessory appears at these poses. The existing raw face/outfit/material quality remains outside this correction. This diagnostic cannot qualify timing or the untested full140frame effect.

Next full trial keeps head-yaw authoring unchanged but anchors the finite anatomical neck/skull region above actual clavicle centres, with a narrow115mmcervical radius excluding shoulder/arm sites; collar/torso below stay frozen. This is a source-evidenced domain correction, not tolerance widening or a hidden mesh/body repair. Actual outside-region vertices, all non-head bones, world clasp and horse must pass across140frames before dense footage. Original620FAILand exact621source snapshots retained; same task/grant626ceiling.
