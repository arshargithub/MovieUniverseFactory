# Local normal-surface trial: source review before execution

One primary outcome: remove the near-cuff hard shading strip while retaining exact534geometry, skin materials, fist and rig.535actual flat and no-bump controls retained the strip; a new UV transfer alone is unsupported.

Method: a post-merge node modifier sets only selected wrist faces/edges smooth. Selection uses the posed wrist, its actual parent forearm axis, body local transform and a finite axial/distance band. Geometry sockets are identified by type, avoiding unsupported display-name assumptions. The body, fist and bridge data are not rewritten. The original native body/rig remain intact.

Counterexamples/vetoes: all local faces may already be smooth; custom normals may remain discontinuous; normal averaging may alter outside shading; the real surface may lack tangency. Any of these can defeat the trial. Do not use a clean position hash to pass the actual appearance. Compare exact evaluated topology/positions and outside corner normals before rendering; ambiguous/missing checks fail. Inspect axial first, then palm/thumb/dorsal, and if viable all six fresh saved-scene controls. No motion qualification.

API source consulted: Blender's Set Shade Smooth writes face/edge smoothness, with FACE/EDGE domains and selection. This documents the API, not the outcome.
https://docs.blender.org/manual/en/5.4/modeling/geometry_nodes/mesh/write/set_shade_smooth.html
https://docs.blender.org/api/4.5/bpy.types.GeometryNodeSetShadeSmooth.html
Actual native5.2behavior must still be proven by536; code tests are insufficient.
