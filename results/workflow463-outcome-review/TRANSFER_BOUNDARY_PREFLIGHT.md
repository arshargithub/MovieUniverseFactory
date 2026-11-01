# Transfer boundary and cloth warm-up — prospective interface check

Static tests intentionally author only selected target frames; they cannot qualify
motion. The initial transfer design would alter276..367but return immediately to
the old arms/pole at275/368. That unseen preclip pole jump would drive the cloth
solver at276and could also contaminate future handle reuse. Do not repair this by
loosening solver limits or hiding the first frames.

After398hoist closes and BEFORE399transfer admission, extend only the new arm/pole
trajectory across the existing252..391authoring domain, clamping the existing
276start and367settle keys through the extra handles. Keep every already proved
plant/rein/hoist target exact, body/horse/tail/camera unchanged, local digits and
shaft-relative clasp fixed. Existing solver warm-up230..418clamps to252before
that, so the prepared initial pose is stable instead of jumping at276. Same
closed transfer recipe/method, no new target variant or native payload.

Implementation: transfer TARGETS=FRAMES(252..391), calculate prospective new chain
for everyFRAMESf (interpolate already clamps outside keys). Static phase TARGETS
unchanged. Full140frame preservation, target drift and contact/source checks
remain. Required clip and artistic review remain276..367; outer handles are
technical simulation preparation, not newly accepted footage. Source-reconcile,
test and admit before execution. No code mutation during398jobs.
