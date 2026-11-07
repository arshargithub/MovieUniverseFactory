#521 proximal-rim repair review

568broad-mask tolerance change is rejected: it closed the seam but moved evaluated fist points27.18micrometres, outside the preserved10micrometre bound. Do not weaken that bound.

New closed carry_rim521uses exact556source and same25frame pose recipe. It preserves the original broad1e-5weld. Actual567frame300boundary positions are loaded from a fixed SHA-pinned diagnostic artifact. Stable armature-only body correspondence and bridge source points select only vertices within20micrometres of those positions. Require10..128vertices per rim and mutually matched physical mates within20micrometres; otherwise abort. Add a boolean selection attribute only to body and bridge, never hand.

A second3e-5merge consumes only these selected proximal rim vertices, spliced after the existing merge while preserving all downstream links. The hand/bridge distal join and original broader merge stay unchanged. Position/shader/source arrays and other bones are preserved. Counterfactual evaluation mutes only the new merge at exactly the same pose; strict evaluated final-fist and bidirectional outside-wrist differences<=1e-5m remain mandatory, as does zero local boundary edges.

Reviewed graph scope, fixed source/hash, bounded ownership selection, no hand attributes or coordinate edits, actual measured mate-error checks and negative near-finger/unrelated-point selection fixture. New method is an applied causal scope reassessment to the forearm/bridge interface, not broader anatomy construction. A technical success still needs revealing and continuous intended/reverse image review and Director motion judgment.
