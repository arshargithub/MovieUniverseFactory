# Ascent versus descent: foreleg extension warning

Read-only inspection of the original source, with no new native work or correction grant.

The concern is supported, particularly for the rig's right foreleg. Its shoulder–elbow–carpus chain becomes more folded during early descent before opening later. The left starts extending earlier. This is not a simple reversal of the lift.

At ascent318 and descent338, the body's root orientation differs by only about0.25degrees, yet upper-arm bone directions differ by36.7degrees(left) and61.0degrees(right). The original shape-key values arezero across all183source samples. Chest supports stay essentiallyfixed in armature-local coordinates. Thus a similar whole-body tilt conceals substantially different inputs to the skin deformation.

A segment-chain measure (zero deviation means collinear points, not a prescribed equine anatomical joint angle) increases on the right from about99degrees at333 to137at338 and162at340, then opens later. Left reaches about60at342 while right remainsabout138. These measurements establish folding/extension timing differences; they do not establish physiological joint limits or uniquely diagnose an IK bug.

The supplied reference-descent image shows a more extended/reaching foreleg configuration. That strengthens the concern, but this static comparison is not a fresh full-speed reference qualification. The full original92-frame action clip is available and hash-verified. The earlier short comparison omitted standing/preparation and was insufficient context for this question.

Interpretation: delayed/excessive foreleg folding can amplify the poor chest/leg attachment deformation. It does not prove that correcting extension alone fixes the chest. The409controls found an overhang under older motion too. Prior416isolatedangle controls did not establish a solution; do not blindly repeat them or simply reverse the entire ascent as a landing.

Recommendation before more chest sculpting: a bounded coordinated descent-trajectory/contact versus skin-response control, preserving the reference's forceful landing intent. Current336–338skin proofs are pose-specific and must be reopened if their bone motion changes. This is a recommendation, not new authority or an approved production-strategy change. The task remains at315with0remainingcycles.

Evidence: pose-comparison.json; foreleg-extension.json; ascent318-descent338.jpg; results/horse409/DIAGNOSIS.md; results/horse408/TRACE.md; results/workflow378/reference-descent.png; results/sikh373/media-manifest80.json. General skinning reference: https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/armature.html
