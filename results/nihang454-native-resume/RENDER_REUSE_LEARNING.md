# Avoid duplicate diagnostic renders

Cycle 375 produced eight contact-control frames again in its dense preview:
303, 314, 318, 319, 320, 321, 350 and 367. Comparing their RGB pixels against
the already rendered controls gives exactly zero difference in all eight.
The native source, view, frame, dimensions and samples were the same.
See repair375/overlapping-control-images.json for both bindings and measurements.

For the next micro-unit, plan one source/frame/view/profile map before dispatch.
Reuse reviewed outputs where all those inputs and the required evidence route
match. Keep a separate repeated source-frame control where it tests fresh-process
consistency. Do not reuse an unqualified scene or rejected pose proof merely
because an image looks similar. Native-output dependency and source qualification
must remain intact.

This is a measured opportunity in this pass, not an implemented general render
cache or a general replay qualification. Eight duplicate frames were observed;
no percentage or exact elapsed-time saving is established. No current recipe,
quality criterion, proof or cycle limit was changed to obtain these comparisons.
