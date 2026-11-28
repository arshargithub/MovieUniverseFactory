# Checkpoint 550 — build the recurring Sikh rider

The Director accepted the C114 crowd clearance in the playback comparison. The accepted crowd and take-off give the rider an established scene to inhabit. The next-item recommendation at 549 skipped a prerequisite. The motorcycle carries a stand-in. The recurring rider still needs his own 3D face and body. Keep the original crowd approval as a record of what the Director saw. This checkpoint supersedes its suggested next step.

## Available sources

- The Director-approved v03 portrait defines the long rugged face, strong brow and nose, broad dark beard with an irregular rounded end, and wrapped indigo turban. The approved Pashtun is the co-star comparison for modelling and rendering quality. [Sikh identity brief](../SERIES_01_SIKH_BASELINE_V01.md)
- The repaired 512 TRELLIS head captured broad shapes. The eyes are fused and the beard reads as a solid mass. It can inform shape. The later 1024 recovery produced no comparable mesh. [Head assessment](../../../results/trellis298/ASSESSMENT.md) and [recovery result](../../../results/trellis303/REVIEW.md)
- The existing adult body mesh has editable proportions, an armature and joints for the hands. Its suitability as this particular man on this motorcycle has yet to be demonstrated. The stand-in supplies seat, peg and bar positions. [Body inventory](../../../results/trellis298/body-inventory.json)

### What blocked the higher-resolution head

The 1024 run on a 48 GB L40S completed sampling and decoding. Mesh repair then ran out of GPU memory before a mesh could be exported. On the separate recovery attempt, the AWS quota checks passed but neither of the two eligible instance sizes was available in any of the four US East zones tried. All eight requests failed before a GPU started. We cannot judge the 1024 head's appearance from those runs. On November 28 the local pre-decode checkpoint still matched the recorded SHA-256. [Run and export evidence](../../../results/trellis301/CASCADE_REVIEW.md) and [recovery attempt](../../../results/trellis303/REVIEW.md)

The body-fit work below can proceed on the existing motorcycle while the face-source decision is open. Use the approved portrait for identity and the 512 model only for the broad forms it captured. If higher-resolution geometry is worth pursuing, the bounded experiment is to resume the saved checkpoint, isolate repair and export, and compare the resulting head to 512 and v03 before investing in facial rigging. A future run depends on a fresh capacity and budget check. Current capacity is unknown.

## Next work package

1. Establish the uncovered head in 3D against v03, using front, profile and three-quarter views. Prove credible eyelids, the beard growing from the cheeks and jaw, and the turban framing the face. Test the broad forms under neutral light so a flattering angle or moonlight cannot hide a weak likeness. Use prior failures as controls.
2. Fit a body to the character and the bike. Try the existing rigged adult base for scale, shoulder breadth and reach. Test a neutral standing pose and the riding pose with real contact at the seat, bars and pegs. Check shoulders, elbows, wrists and knees before clothing conceals them. If the candidate cannot carry the proportions and poses, revisit the body source before detailed dressing.
3. Judge the same assembled character standing and seated, including a torchlit three-quarter still from the existing reveal camera. First director review is the character foundation, with the v03 portrait and Pashtun comparison. The exit requires a recognizable individual and a credible body that can perform in the shot. Once accepted, the uninterrupted cloth release and greeting become a separate motion task.

This planning correction uses existing records. It adds no asset, construction grant, GPU job or artistic review. The earlier builder and critic findings stay attached to the crowd footage. The next ten-exchange checkpoint is 560.
