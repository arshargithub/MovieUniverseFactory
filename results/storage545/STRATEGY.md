# Storage545 implementation strategy

Keep canonical production/native paths and grants unchanged. Implement/test drive identity and explicit paths, safe manifest-based relocation, scheduler and existing backup exclusion integration. No raw native execution. Current auth requires existing hindsight-sso sign-in. Inactive18.3GBhistory file is not open; current5.59GBfile is open. Never cut over an open file. Stage history privately/excluded from Git/S3 until scanned and separately protected. Native scenes untouched.

First proof: tiny relocation fixtures test checksum mismatch, symlink escape, changed/open source and rollback safety, then real eligible copy verification. Establish exact local migrations (no unrelated application state); verify source plus destination, existing path resolution and writes, retain exact rollback. No unbounded directory delete. Cold history cutover requires verified off-device protection or explicit material exception; active history requires cold app restart.

Backup: extend existing397 machinery, one lock, mounted UUID, native-idle check, four-hour due/catch-up/checkpoint request, status reflecting auth/scope/failure; mock AWS tests. New snapshot capture fully bound and source-stable; no transfer before concrete prepared scope and limits. Preserve old verified backup on failures; cleanup only existing396 exact reference-checked policy. Raw private chat history never blindly uploaded. No global credential relocation.

No new dependency/provider/model/calls/spend mechanism. Existing S3 only under bound payload and recorded authority; get actual initial changed-byte inventory before enabling unlimited unattended baseline. No broad Git push or native task/source update.
