#521closed weld correction review

New carry_weld521phase uses exact556source and unchanged25frame carry. It requires exactly one MergeByDistance in the existing504static welded wrist node group and original distance1e-5. Only that scalar changes to3e-5local units. Source selection graph, mesh coordinates, shader, relative input ownership and other actor domains are untouched.

The existing zero-local-open-edge guard is unchanged. New guards preserve body/hand/bridge coordinates exactly, all other bones and actual final fist geometry. At each frame, compare corrected evaluated surface to original-distance counterfactual at exactly the same pose using nearest-surface trees; final fist and bidirectional outside-wrist errors must remain<=1e-5m. Record all measurements before abort. Failure cannot earn a verified-motion marker. No adaptive distance search, arbitrary parameters, geometry code or extra model calls.

Actual567coordinates/owner groups and palm/back/axial/reverse images informed this single parameter trial. Tests enforce closed phase/no parameter injection and preserve diagnostic-versus-verified rendering guards. This review qualifies the planned operation, not output anatomy/performance.
