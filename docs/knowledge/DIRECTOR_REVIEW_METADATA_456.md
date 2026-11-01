# Director-review video metadata

Director456 requires frame numbers and technical metadata on **every clip
presented for Director review**, including progress and failure demonstrations.
This makes feedback reproducible without guessing which pose a timestamp means.

Create a derivative review copy; keep clean source footage and native masters.
The picture stays uncropped. An information gutter prints the clip/shot ID,
revision, review status, zero-based clip frame, elapsed clip time, actual playback
fps, source animation frame and picture resolution. Retain a hash-bound explicit
clip-index to source-frame map. Across cuts, reset source numbers according to
the actual mapping; never infer one contiguous animation range for a montage.
For generated footage without a native frame, print source N/A and retain the
provider asset/variant identity in the mapping. Clip frame remains exact.

Use `python -m movie_factory.review_metadata456` through the project venv with
`--source`, `--manifest`, `--output`, `--clip-id`, `--revision`, `--status`.
The manifest contains `fps` and `frames` with `index`, `frame` and, when needed,
`source_id`/native ownership. Existing native-frame manifests are accepted.
Validate frame count/rate, full decode and audio preservation; visually check
labels at the beginning, a transition and the end for legibility, correctness and
no picture obstruction. Only then record `visual_label_check: PASS` in the receipt.

New manual AV queues bind the annotated candidate and its `review_metadata`
receipt. The supported438 Director-review handoff validates those bindings and
blocks clean/uncovered video or unverified labels. Historical455 receipts and
clean files remain evidence; do not rewrite them or infer renewed acceptance.
Strict307 check/deliver semantics remain unchanged. Arbitrary chat embeds are not
OS-intercepted: the agent must also apply this rule to lightweight displays,
progress reports and failure audits. Test counts/metadata do not prove movement,
anatomy or audio quality. Burn-in copies are never release masters.

456 also records a review escape: matching a previous action or maintaining an
elbow angle is insufficient. Inspect newly exposed boundary frames, compare wrist
alignment to the forearm, and review shoulder/elbow/forearm/wrist contributions
through the whole action. A previously frozen rejected symptom may need an
explicit scope revision; source preservation is not positive performance proof.
