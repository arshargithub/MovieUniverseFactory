# Pending consequential decision: encrypted history storage

Do not execute before Director approval of the pending encrypted-history route.

Proposed artifact: a new64GB sparse encrypted disk image at
`/Volumes/MovieFactorySSD/MovieUniverseFactory/production-history/raw-private/MovieFactoryHistory.sparsebundle`,
mounted as `/Volumes/MovieFactoryHistory`. This creates a file-backed container;
it does not erase, repartition or reformat the production SSD. Its physical use
grows with stored data, subject to a capacity check before each stage.

The Director enters a strong password in a secure Mac dialog, never in chat or
tool arguments/output, and keeps an independent recovery copy in their password
manager. No credential/password is embedded in scripts, Git or ordinary backups.
Losing the password would make the contents unrecoverable.

First qualify the image, lock/unlock, mount identity, ordinary path aliases and
byte-for-byte readback using a small nonsensitive fixture. Then stage only the
two explicitly identified production-session files, with full hashes, source
identity/readback checks and retained rollback/protection evidence. The active
file must be closed by a clean app shutdown before staging/cutover; an open-FD
failure cannot be waived. Verify current-chat reopening and subsequent new writes
before claiming completion. Do not relocate wholeCODEX_HOME or app auth databases.

Raw history remains excluded from S3 under current policy even if locally
encrypted. Separately sanitized and scanned exports may be backed up, with
original/derivative hashes and restoration limits explicit. Authorizing an encrypted
raw-history off-device backup would be a separate credential-transfer decision;
do not infer it from the local encrypted-image choice.

Remaining cloud prerequisite: fresh hindsight-sso sign-in, exact initial recovery
scope/remote-reuse inventory and finite transfer authority. No existing S3 backup
or archive is removed before a replacement passes actual verification/restore.

Reference: Apple, create a secure disk image:
https://support.apple.com/en-ca/guide/disk-utility/dskutl11888/mac
