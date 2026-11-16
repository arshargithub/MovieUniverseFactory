# Drive-first production storage — proposed, not implemented

Director544 requested a recommendation. This document does not adopt new retention,
authorize deletion/migration, schedule jobs, renew production cycles, or unpark S3.
Read-only findings: [FACTS.json](FACTS.json), [LOCAL_INVENTORY.json](LOCAL_INVENTORY.json).

## Findings and limits

- The active project is already `/Volumes/MovieFactorySSD/MovieUniverseFactory`.
  The former internal project path is absent. Existing native workers already put
  HOME, TMPDIR, XDG_CACHE_HOME and Blender user paths beneath the external job's
  `.worker_runtime`. Moving outputs there again would not solve the present issue.
- This mounted volume is external USB/APFS, not a network share. It has about
  294GiB free (315,754,012,672 bytes at inspection). Preserve its volume UUID.
- Internal free space was about5.3GiB at inspection and varies with activity.
- Two session files whose filenames contain this production thread's ID occupy
  23,899,439,104 allocated bytes, about22.26GiB. Metadata association is established;
  no inference was made about every record inside them. They are application state,
  not disposable logs. No live-session file has been moved, truncated or uploaded.
- The whole user `.cache` is about7.07GiB, including uv2.67GiB, codex-runtimes2.38GiB,
  Hugging Face1.26GiB, Whisper0.59GiB and Cycles0.17GiB. These are shared consumers,
  not an established MovieFactory-only reclaim estimate. Respect active runtimes,
  hard links, model dependencies and other projects.
- Two clearly named production downloads total about0.91GiB: a horse blend and
  music-stem ZIP. Copy/deduplication checks still needed before removing originals.
- Readable Library/Caches total about10.87GiB; thirteen denied locations make that
  incomplete. Browser, Spotify, app state, AWS and unrelated caches are not cleanup
  authority. No broad cache deletion is proposed.
- APFS clones/shared extents can make summed per-path allocated totals exceed actual
  physical use. Use `df`/container space for capacity; do not sum overlapping `du`
  scans or claim exact reclaim from source sizes alone.
- macOS swap uses the startup disk. External production storage cannot promise zero
  internal writes. The actual918free-space drop was observed, not causally proven
  to be exclusively swap. Preserve resource guards and measure workload memory.

## Recommended layout: keep existing bindings intact

Under `/Volumes/MovieFactorySSD/MovieUniverseFactory/`:

| Location | Role | Recovery treatment |
| --- | --- | --- |
| Existing source/docs/results/.runtime | Current code, canonical DB/ledgers, scenes, references, review evidence and renders | Preserve current paths. Back up irreplaceable data regardless of hidden/runtime naming. |
| `production-inbox/` | New model, image, audio and video downloads, organized by source/date | Back up originals, licenses and provenance; deduplicate after verified ingestion. |
| `asset-library/` | Reusable models, textures, audio, references and licenses | Back up; dependencies address explicit project-relative paths. |
| `production-history/` | Verified project conversation/export records, with restoration instructions | Back up only explicitly selected, scanned/sanitized noncredential material. Not a license to copy all app state. |
| `.scratch/<job-id>/` | Tool temp files, intermediate encodes, disposable worker outputs | Not backed up only after actual classification; preserve failures/critical evidence elsewhere before reclamation. Existing job scratch paths can remain valid. |
| `.cache/<tool>/` | Download/build/model caches and reproducible tooling | Explicit tool settings, dependencies and rebuild recipes. Exclude reproducible payloads from S3; retain pinned versions/checksums/licenses. |
| `.backup-staging/<snapshot-id>/` | Consistent DB copies, Git bundle, manifests and verification work | Keep on drive, not internal `/tmp`; exclude recursive staging. Keep compact durable receipts in results. |

These are proposed roles, not a bulk rename. Do not move accepted .blend files,
canonical SQLite state, raw references or historical evidence en masse: many paths
are currently bound into contracts. Phase in new locations, retain existing ones,
and migrate individual dependencies only with source/provenance and reopen tests.
Heavy data should remain outside Git objects via explicit ignore rules, without
excluding it from the recovery manifest. Git remote and S3 have different jobs.

The entire production data hierarchy stays inside the existing project root so the
backup scanner need not silently follow external symlinks. Its current exclusion
rules still require explicit review for new scratch/cache/staging directories;
no folder is safe to exclude merely because its name sounds temporary.

## Prevent renewed internal growth

1. Require mounted expected volume identity, write access and headroom. If absent,
   stop; never create a fallback project folder on internal `/Volumes` or in HOME.
2. Route production-owned Python tempfile/package/model/provider/ffmpeg writes and
   interactive Blender preferences explicitly, not only the existing native worker.
   Preserve credential allowlists; never hand a worker the host environment wholesale.
3. Prefer documented per-tool cache configuration. Do not repurpose host HOME or
   wholesale move Library/Caches, `.codex`, application containers or macOS swap.
4. For production application history, official documentation establishes CODEX_HOME
   for local Codex state and separate log/SQLite settings. It does NOT demonstrate
   safe relocation of this running ChatGPT-hosted session's two JSONL files. Neither
   log_dir nor history.max_bytes is evidence of a session-file relocation feature.
   Qualify a cold, reversible move/link or supported app route using a noncritical
   test, then verify reopening, history access and new writes before touching these
   live files. A clean app shutdown/relaunch may be a necessary user-owned step.
   Keep auth/keychain/internal private settings separate. Do not upload raw app
   history until privacy/credential scanning and exact scope are settled.
5. Export new production visuals/review artifacts to drive paths directly where
   supported; capture provider-managed internal outputs into the project promptly.
   Preserve viewer dependencies before reclaiming internal copies.
6. Measure internal storage and process memory around a representative render.
   Aim for20GiB internal operating headroom as an operational target, not a new
   arbitrary artistic limit or promise. If memory still forces excessive swap,
   reduce scene/controller working set within quality constraints. Do not lower
   existing guards or attempt an OS swap relocation as a substitute.

## S3 cadence and verified replacement

Keep the existing private `movie-factory-archive` bucket in ca-central-1 and its
content-addressed object layout. This turn did not authenticate or inspect S3;
no claim is made about current remote completeness or current auth validity.

Proposed schedule: check for changed recoverable data every4hours while active,
back up at completed meaningful passes/acceptances and before migrations or risky
changes, and use a nightly catch-up opportunity. Coalesce triggers; one backup
worker only, preferably between render jobs. Mac/drive must be awake/mounted.
Show last successful verification time, bytes waiting, failure reason and next retry;
no green success from a started job. Authentication expiry must produce a visible
pending state and resume after normal sign-in, not embedded long-lived keys.

Per backup:

1. Capture stable source/native files at a safe boundary; use SQLite online backup
   for live canonical state and reconcile cross-file consistency. Include uncommitted
   recoverable work, source assets, references, licenses, accepted AND needed failed
   evidence, plus a verified Git bundle. Exclude credentials and reproducible tooling.
2. SHA256 manifest, scan for credentials/privacy exclusions, upload only new digest
   objects. Whole-file deduplication does not merge merely similar .blend files;
   large near-identical native variants remain a real cost. Do not silently discard
   mandated historical evidence to reduce it.
3. Verify remote inventory, sizes/checksums, manifest round-trip and representative
   scene/dependency plus DB/Git restoration. Record the scope of checks; a sample
   restore is not an exhaustive full-snapshot restore.
4. Only then promote the new current manifest. Retain the previous verified one
   if any stage fails. Honor adopted Director396single-latest retention: temporary
   overlap during replacement, then exact superseded versions and unreferenced
   content removed after reference checks. Shared archive/latest objects stay.
5. Verify the surviving active generation and record actual retained/deleted bytes.
   S3 delete markers alone do not release previous-version storage. Do not set a
   broad age-based lifecycle on shared payloads that could invalidate the latest copy.
6. Restore drill before relying on the migrated layout, after major storage changes,
   and a regular sampled shot restore (suggest monthly). Restore dependencies and
   canonical state, not just a playable MP4. Separate closed archives remain distinct.

The current backup code has consistent SQLite capture, digest objects, credential
scanning, representative restores and single-generation retention. It is NOT a
periodic scheduler; the scheduler, offline/auth failure handling, state reporting,
expanded scope and scene-dependency restore test still need implementation/tests.
Only after verified backup + source/destination equality + dependency/reopen checks
and a concrete approved removal list should internal originals be deleted.

## Recommended first implementation package

1. Qualify safe history placement/restart behavior and tool cache ownership using
   small tests; these are the largest candidate sources of internal relief.
2. Copy eligible production files/caches/history to drive with a per-file manifest,
   route future writes, verify tools and current-chat continuity; retain rollback.
3. Integrate new scope/exclusions and periodic verified backup using the current
   backup machinery. Mock AWS for tests; live S3 remains subject to actual authority.
4. Establish and verify an off-device backup, then remove only enumerated internal
   originals. Measure actual recovered bytes and internal growth through a render.

Exit: accepted project/native/canonical state unchanged; normal tools/chat continue;
controlled bulk writes land on drive; actual internal space recovered is measured;
newest S3 snapshot independently restorable; old active generation removed safely;
failure/offline/auth handling tested. Approx22.26GiB history is an opportunity,
not a guaranteed reclaim estimate until qualification succeeds.

Sources read:
- Existing docs/operations/ACTIVE_S3_BACKUP_POLICY.md (adopted396); current runner
  and active_backup397.py inspected. Current backup status not verified remotely.
- https://learn.chatgpt.com/docs/config-file/config-advanced
- https://learn.chatgpt.com/docs/config-file/config-reference
- https://support.apple.com/en-il/guide/activity-monitor/actmntr1004/10.14/mac/27
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html
- Blender official directory-layout search result supports configurable temporary
  paths; full-page fetch failed. Current worker routing is verified from local code,
  not inferred from that unavailable page.
