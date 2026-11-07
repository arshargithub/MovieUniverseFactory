#521 actual-prejoin correspondence review

569aborted before welding because armature-only source body positions did not match the visible forearm; bridge rim29matched. The correct interface is the evaluated input immediately before504join, including every upstream modifier. Preserve that failure and original569review.

Add an integer raw-body vertex-ID attribute, sample actual prejoin geometry with504anddownstream modifiers transiently disabled/restored, and map its near-boundary points through propagated IDs. Add the proximal boolean rim tag to exactly those source IDs and29matching bridge vertices. Reevaluate prejoin geometry and require exact selected count, physical-position agreement<=1e-6m and matching ID set before creating a weld. Write the actual mapping checkpoint before guards. Mesh data updates are explicit; no raw coordinates or hand attributes change.

The second rim-only merge, original broader weld, same-pose muted-node counterfactual, strict final-fist/outside-wrist distance checks, source/other-bone preservation and zero-open-edge veto remain unchanged. Unknown/missing IDs or tag propagation abort; no fallback to a spatial broad-hand mask. The fixed SHA-pinned567boundary evidence, matched source views and existing110tests ground this bounded correspondence repair. No native data/path/code injection, model calls or spend.
