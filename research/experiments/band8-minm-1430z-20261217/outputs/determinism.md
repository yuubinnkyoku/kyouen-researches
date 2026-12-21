# Determinism record (band8 minM kit)

All artifacts in this kit were executed multiple times; every semantic field
agreed across executions.

| artifact | executions | agreement |
|---|---|---|
| scan4_band8.py (34-target walk) | 3 (pre-reset main, pre-reset det re-run, post-reset re-run) | all 34 firstAdmissible values, walkedM 86,518,389, candidates 19,218,811, oddHit {}, unsolved [] identical; only wallclock/stretch bookkeeping differs |
| valley5.py | 3 (pre-reset main, pre-reset det2 re-run, post-reset re-run) | byte-identical, sha256 3bbc5c56... |
| sieve8.js | 3 (pre-reset 2x, post-reset 1x) | byte-identical, sha256 5f272d04... |
| xcheck4_node.js | 2 (pre-reset, post-reset) | allMatch 34/34 both, walkedM identical |
| battery.py | 2 (pre-reset, post-reset) | ALL PASS, identical values |
| filter_validate.py | 2 (pre-reset, post-reset) | ALL OK |
| mutations (base/MUT-A/MUT-B) | 2 (pre-reset, post-reset) | identical values (26884225 / 1638325 / 1456985) |

## Environment reset event

At 17:18Z on 2026-12-17 the execution environment was reset (5th reset of the
day); all bash-created local files were wiped. Every output above was rebuilt
from the published scripts and re-executed from scratch; all values matched the
pre-reset records. This constitutes a pre/post-reset agreement test across a
full environment rebuild: the pipeline is deterministic with respect to
everything except wallclock bookkeeping.

## Own-bug disclosure

1. nohup background processes do not survive between bash invocations in this
   environment; a backgrounded run was silently killed. Fixed by foreground
   execution with explicit timeouts.
2. During the det2 valley re-run, wv2core.py was not copied into the det
   directory first (import error); re-run after copying succeeded.
3. A local wv2core.py differed from the published version by 12 bytes of
   trailing-newline normalization (logically identical); published bytes were
   verified independently via git blob sha 60150e10.
4. The first MANIFEST-sha256 generation included the manifest's own hash
   (self-reference); regenerated excluding MANIFEST itself.
