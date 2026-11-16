# Drive-first production storage

Adopted implementation scope: results/storage545/DIRECTOR545.md, approving
the storage544 recommendation. The existing project root and source bindings stay
at `/Volumes/MovieFactorySSD/MovieUniverseFactory` on volume UUID
`B9B76D54-D06F-4EA3-8BD0-470945BE8EF1`.

## Roles and commands

`production-inbox` holds incoming production material; `asset-library` holds reusable
assets/licenses; `production-history` holds selected history exports and Git bundles.
`.scratch` is for disposable job data; `.cache` for reproducible tools/weights;
`.backup-staging` for recovery preparation. Existing native masters, references and
evidence under `.runtime` remain recoverable, not disposable.

Run `.venv/bin/python -m movie_factory.storage545 status` before production-owned
tool work. It checks actual mounted UUID, project device and write access before
creating paths. Only after that succeeds, production shells can source
`.runtime/storage545/tool-env.sh`. This sets external TMPDIR, uv/pip cache,
Hugging Face hub weights and XDG cache. It deliberately does not change host HOME,
CODEX_HOME, Hugging Face credential home, application auth or the macOS swap location.
It does not automatically reconfigure every preexisting desktop application.

Native runner545 now checks the drive before creating a production output directory.
This is a technical engine change: fresh admission/source reconciliation still
applies when native work resumes; no old capability or failed918batch may be reused.
No new artistic cycle or acceptance follows from the guard.

## Existing-cache relocation

Exact scopes/receipts are in results/storage545. Only verified reproducible caches
can cut over without new off-device recovery. Required checks: no open source,
source identity and complete file hashes stable; copied file/hash/mode/link entries
match; destination outside source; explicit rebuild recipe; existing source path
becomes an alias; original data migrates to a separate drive rollback folder.
No broad deletion, reinstall, inference, credential relocation or application-state
move is part of cache relocation. Any failed/open/ambiguous source stays put.

The complete uv cache contains absolute links. Its package archive is separately
qualified so those original index links keep working through the old archive alias.
Other uv metadata and installed environments remain unchanged. Do not retry the
rejected whole-cache method by weakening external-link checks.

Migration manifests are bulky local/recovery records excluded from Git, not from
recovery by default. Private raw chat history is excluded from both Git and cloud.
Retain hash-bound staged manifests and cutover receipts, including any reconstruction
explicitly labeled as such. Do not present a reconstructed timestamp as historical.

## History security blocker

The inactive production-chat file contains1322 known-pattern credential-like matches.
That does not establish1322actual credentials, but it blocks plaintext relocation or
upload. The active continuation file is open and must not be moved live.

Proposed consequential route: a separate encrypted disk image on the external drive,
without formatting that drive, with a Director-owned password/recovery arrangement.
Do not create it or move history before the pending decision. Raw history remains
out of S3 under existing policy; separately sanitized/scanned exports may be eligible.
Any future encrypted raw-history cloud backup needs explicit authority to change
the credential-transfer boundary. Do not request a password in chat/tool text.

## Periodic backup implementation and current activation boundary

Local LaunchAgent `com.moviefactory.verified-backup545` ticks every15minutes, coalesces
four-hour work and requested pass/checkpoint backups, and catches up while mounted
and awake. It invokes no LLM. Credentials are not embedded. Read actual status with:

```
.venv/bin/python -m movie_factory.backup_service545 status
.venv/bin/python -m movie_factory.backup_service545 checkpoint --reason "accepted production pass"
```

The second command is the supported pass hook; it must be invoked at meaningful
completed passes/acceptances. Merely documenting it is not an automatic controller
callback. The timer is real; automatic detection of every Director acceptance is not.

One lock prevents overlapping backups. Native busy/unknown state blocks capture.
Failed auth is visible and retried no more often than hourly; the service never
starts interactive login or embeds long-lived keys. Last verified receipt survives
failure. No upload/cleanup succeeds merely because a timer started.

Initial `max_new_bytes` is deliberately unset. Normal timer ticks cannot start a
large unattended baseline capture/transfer until a concrete scope/remote-reuse
inventory and finite byte authority are reconciled. A manual `prepare` is local
only. Do not mark cloud backup operational/verified before actual sign-in, current
scope, remote validation and restore receipt. Current sign-in545 expired.

Existing397 content-addressed uploads, private-bucket controls, SHA256 checks,
representative restore and Director396single-latest reference-checked retention
are reused. New `.scratch`, `.cache`, `.backup-staging` and private raw history are
explicit exclusions. The actual sample restore remains limited; it is not a full
scene-dependency/database recovery drill. Such a drill remains a live completion item.

## Large database snapshots

Current canonical workflow DB is90,658,549,760bytes, with DELETE journaling.
Normal online-backup capture was stopped and its incomplete staging evidence kept
after its physical-copy cost became apparent. Do not count that attempt as backup.

For large same-volume macOS databases, sqlite_snapshot545 uses actual clonefile
(not cp's potential physical-copy fallback), under a bounded SQLite BEGIN IMMEDIATE
reservation. Only DELETE journal is qualified; active/hot journal, existing writer,
wrong device, WAL mode, failed clone, source stamp or schema/page mismatch fails.
No canonical rows, schema or journal mode are modified. Smaller/other-platform
databases retain SQLite online backup. Unknown large modes block for reassessment.

Actual external fixture passed byte equality/full integrity checks and writer-lock
tests. The actual84.4GiB canonical file was cloned in approximately0.03seconds;
source stamps and schema/page readback matched. This qualifies snapshot mechanics,
not full canonical integrity, off-device restoration, total backup speed or savings.
Hashing/transferring the snapshot still reads its data. Local APFS clones are not
independent backups, do not protect against drive loss and may grow after writes.

Keep previous verified S3 recovery until replacement verification completes, then
apply exact older-version cleanup. Never delete current/shared archive objects,
infer remote protection from a local clone, or upload raw credentials to solve space.

References: SQLite https://www.sqlite.org/backup.html and
https://www.sqlite.org/lang_transaction.html; local clonefile ABI and cp manual
inspected. Apple encrypted disk-image guidance:
https://support.apple.com/en-ca/guide/disk-utility/dskutl11888/mac
