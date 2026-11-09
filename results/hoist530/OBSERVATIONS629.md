#629 actual fixed three-pose proof, incomplete visual review

Native pose returned with140frame source-preservation PASS: non-arm matrix error0, horse exact, outside-pose hand exact; maximum carried-hand error8.98e-6m/enclosure8.81e-6m. Raw geometry/material/UVpreserved. These are transport conditions, not art acceptance.

Actual330side image inspected: upright spear and side high carry instead of old forward diagonal; shoulder/forearm form is promising. Palm and dorsal evidence and314/348forms remain NOT_RUN. No moving hoist exists yet.

highPalmar failed at camera construction before rendering: legacy527hand-delta metadata only covers276..301, so looking up330raisesKeyError. This is a diagnostic-camera implementation failure, not an artistic pose failure. Preserve this native attempt and629pose. New530palmar/dorsal route obtains the actual accepted276camera and remaps it through actual donor-hand transforms, restoring the target frame; it does not hide geometry or change actor/camera-track keys. Reopen with the same629pose, no variant or reauthoring.
