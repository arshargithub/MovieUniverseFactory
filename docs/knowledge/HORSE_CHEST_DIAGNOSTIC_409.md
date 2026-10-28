# Horse chest diagnostic409 — scoped findings for future work

Read [the actual diagnostic](../../results/horse409/DIAGNOSIS.md) and its bound
measurements before proposing further inherited-horse chest/foreleg work.
This is evidence, not a new construction grant, successful repair or global rule.

- Actual pre113 shape (source110, already corrected106) and flat113, each evaluated
  at old326 and accepted339, both retain a lower-chest overhang. Do not attribute
  the entire issue to final landing80 or say flattening alone introduced it.
- Actual Basis differs materially from raw mesh vertices. Inspect the evaluated
  surface and shape-key arrays, not only raw coordinates.
- Same shape arrays, weights, rest bones and topology across source pairs; rig
  unchanged within each shape pair. Inherited correction values are zero at both
  tested descent poses. Both current source driver reports show64valid/0invalid.
- Near-stationary breast support relative to the torso plus strongly articulating
  foreleg influence explains a coupled junction failure. It does not prove that
  another weighting, B-bone, volume or sculpt variant will solve it.223's rigid
  upper-arm negative control still applies.
- Gross skin collapse is a motion/form interface, not optional appearance polish.
  An accepted action cannot qualify a failing surface; a rest edit cannot qualify
  a moving attachment.
- All anatomy-method retirements remain. Diagnostic270/max270 is exhausted. No
  automatic repair, trial, model escalation or new cycle follows from this note.
- The diagnostic exposed excessive registration/accounting overhead. Closed
  handler registration needs end-to-end ownership/classification coverage; tests
  now exercise the missed preflight branch. More bookkeeping is not footage.

Retrieval: the current release status409 points to this diagnostic. This note is
not automatically promoted into the frozen pilot corpus; future task grounding
must explicitly reconcile it with392/397/401and the exact proposed scope.
