#604local wrist experiment: actual geometric guard failure, no visual pass

The actual heel articulation completed and produced its26frame measurements. Raw hand basis unchanged; all protected distal coordinates unchanged by the deformation. Accepted horse and all arm matrices unchanged. Maximum evaluated hand-to-body surface error9.60micrometres; minimum local Jacobian0.1913. No image/native candidate was saved because blast-radius guard failed.

Diagnosis of that guard: it measured distance from hand.matrix_world.translation, but the donor hand coordinates are baked near(7,-29,5), so object translation is not the hand centre. That incorrectly classified wrist vertices as outside the wrist region. Fix the observation centre to actual evaluated hand centroid, keeping the same20cmradius and1micrometre outside-region bound. This does not establish that all outside-region changes are absent; the corrected check must actually run. Rerun as a charged new cycle, not startup recovery. No art readiness or visible improvement claimed yet.

The pending-review validator also had an inventory-shape integration bug: sample profiles are under conditions, not top-level frame/view fields. Correct the comparison and retain exact native-owner/frame/job verification before any queue. No acceptance receipt or queue is created by this diagnostic.
