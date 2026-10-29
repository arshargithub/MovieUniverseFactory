#424 camera transport review

The new handler creates only a temporary named perspective camera from a fixed,
source-bound numeric case file. It reads evaluated bike/horse positions and
projects landmarks; it does not edit actors, geometry, lights, materials, actions,
cloth or the tail. The normal source camera is restored and the temporary camera
removed after every render. Existing save/reopen/Bridge provenance stays binding.

The existing nihang_frames vocabulary is narrowly extended with three named
coverage views and their frame windows84..108,276..293 and294..367. Source saves
may carry the same named envelope to select a required source frame outside the
old252..441 inspection interval. Generic production/diagnostic views retain their
old frame bounds. No code, arbitrary module, file path or install is accepted in
recipes. Camera numbers reside in the pinned case file and invalidate the plan
if changed. The frame manifest records actual camera matrices and projected
horse/crowd/bike landmarks.

Coverage uses the saved film's EEVEE route with explicit sample count, rather than
the Cycles diagnostic route that produced the prior field-backed comparison.
Persistent-data reuse is disabled for this new route. This is a proposed shared
look match, not a visual qualification; actual representative frames decide it.
Native masters remain unchanged. The change has focused validation/legacy-bound
tests; no claim of new artistic judgment, universal animation or render profile.
