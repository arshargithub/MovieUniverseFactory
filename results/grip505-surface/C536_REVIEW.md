#536FAIL: smooth flags do not change the strip

Inspected axial/palm/thumb controls; the near-cuff strip remains. Pixel comparison534→536: thumb pixels identical; axial1pixel differs by1channel level, palm16pixels differ by1level. PNG file hashes differ, but there is no meaningful visible progress. Early impression of improvement in axial was incorrect; paired controls prevented promotion. Do not credit this as a repair.

536reports all7861local faces already smooth, no custom normals before/after, position error0, outside-support normal error0 and source geometry/rig unchanged. Thus face-smooth flags alone cannot resolve the surface transition. Next537tests a local smooth normal field on the same fixed geometry; outside normals and all positions remain guarded. No UV/palette edits or motion fitting. Preserve535/536evidence and original source; no art acceptance.
