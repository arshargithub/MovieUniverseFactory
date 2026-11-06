#539NOT_RUN: pre-execution API-domain rejection

539completed planning but no native job was launched. Official Blender5.2manual explicitly states that Blur Attribute does not handle face-corner attributes. The admitted trial still evaluated blur directly in the CORNER context of Set Mesh Normal, so it could silently leave input normals unchanged. Reject that known ineffective configuration before spending another render. The reserved cycle is retained/charged; no refund, native replay or allowance reset.

Source: https://docs.blender.org/manual/nl/5.2/modeling/geometry_nodes/attribute/blur_attribute.html

540must force blur evaluation on POINT through Evaluate on Domain before converting the result to corner normals. Keep typed active sockets, evaluate/read back support and compare to Python selection, and guard positions/outside shading. These are API/field-qualification requirements, not artistic proof. The538support picture remains ambiguous until scalar readback; no claim it proved spatial misalignment. No production candidate or progress from539.
