# Verification

The active-checkout regression run passed 268 of 269 tests across checkpoint decisions, governance, workflow, output review, retrospective, native evidence, fault recovery and parent handoff. A separate run passed all 38 context-hygiene tests. The one failing test expects the workflow517 C4 native producer receipt to be current. Its archived digest starts e6c4641d and the installed producer digest starts 324132ae. The checkpoint changes do not modify an input to that digest. The old qualification remains stale.

An isolated copy of the staged source with its matching Git-base fixtures passed all 42 checkpoint and governance tests. The live read-only admission probe allowed the named winding operation on the C307 parent and rejected the old shell operation. Repeating activation was idempotent. A fresh full replay of the canonical ledger matched the cached result, including prior spending and open C309 bookkeeping. No Blender launch or art promotion occurred.
