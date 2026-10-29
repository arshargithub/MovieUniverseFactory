#285 applied reassessment

336.5 hoof rotation drift indicates endpoint-only FK compensation did not survive interpolation. Add computed half-frame pose compensation using original source FK matrices at335.5 and336.5, with5-degree midpoint and10-degree target. Preserve previous335 prefix and original distal-matrix bound; inspect actual data. This is temporal interface repair of the same single scalar elbow-plane experiment, not a new artistic hypothesis or generalized motion PASS.
