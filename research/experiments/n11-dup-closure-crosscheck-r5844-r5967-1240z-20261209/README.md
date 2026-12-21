# Independent second-implementation cross-check: r5844==r5791 and r5967==r5910 dup closures (2026-12-09 ~12:40Z)

## Positioning

The 12:2xZ parallel session published both dup closures with its own
machine checks (r5844: commit bb4a3b9d, CHECK_R5844_OK=16/BAD=0;
r5967: commit 224c4d05, CHECK_R5967_OK=24/BAD=0). This kit is an
**independent cross-check by a second session with a different
implementation** (bash/awk/sha256sum, not Python; no shared code, no
use of the parallel session's scripts or outputs). Conclusions agree
on every point: both closures FULL, zero WIN/LOSS conflicts, zero
node-exact violations. Dual independent verification of the two
closures that discharge the 14165/14170 queues' most important pending
dup obligations, including the only WIN(1) reproduction (r5844).

## What is verified (from primary raws, both sides)

1. **r5844 (14165) == r5791 (14161)**, FULL two-impl closure:
   gate `1 14107041 15000000` byte-exact both sides, 4/4 passes
   node-exact per side and cross-lane; third
   `1 16848100 30000000 pair-identical` byte-exact both sides, A/B
   node-identical per side, cross-lane third raw identity (second
   8,598,880 / ttOverwrites 12,653,796 / quads 95670 / memoPower 22;
   row id and wall excluded by design); identical 15M->30M escalation
   history (runlimit:cap @15,000,001, second 7,688,456, tt 10,805,686).
   Pinned predictions matched exactly (14165 dup-partner-predictions
   pinned 08:52:00Z, third-party verified 2bcb3210).
2. **r5967 (14170) == r5910 (14168)**, FULL two-impl closure:
   gate `2 14766033 15000000` byte-exact both sides, 4/4 node-exact;
   third `2 17614366 30000000 pair-identical` byte-exact both sides,
   A/B node-identical, cross-lane third raw identity (second 8,886,423
   / tt 13,420,062); identical escalation history (runlimit @15,000,001,
   second 7,525,598, tt 10,805,688). Pinned predictions matched exactly
   (14170-side predictions pinned 09:04Z per bb4a3b9d/224c4d05 lineage;
   the 14170 dup prereg kit, pinned 09:36Z, carries the same
   expectation strings; both predate the 12:09Z measurement).

## Result

**VERIFY_DUPCLOSURE_OK=50 / BAD=0, two runs byte-identical (exit 0
both).** WIN/LOSS conflicts: 0. Node-exact violations: 0.

Checks F1-F13 include, beyond the parallel session's checks: worklist
sha pin re-verified (202992f5...fdb0aa) and s5_index equality within
each pair (483900 / 483959); input CSV byte-identity within each pair
(sha256 c8b0008a... / 9d39bc8f...); third_impl engine pin 08ea958f...
identical on ALL FOUR lanes; escalation-history raw identity
cross-lane; all gate pp .err files empty; lane-log line corroboration
(12:10:04 / 12:15:20 / 12:13:55 / 12:19:09 entries).

## Census effect

Closed dup groups 43 -> 45 expected at the next coverage census
(r5844==r5791, r5967==r5910). Remaining open: 14165 r5850==r5906,
r5851==r2775, r5853==r5964 reverse (check-r5853-dup.py f181dcc5);
14170 r5969==r2779.

## Honest disclosures

- Verifier is bash, not the usual Python: this session's sandbox has
  no python3/node (lightweight environment; env upgrade deliberately
  not performed to protect the two live lane drivers). TS-runner /
  non-Python precedent exists (c59e81e6, 302e4d70, gather v3 bash).
- host_bin (14.5MB gate engine binary) could NOT be re-hashed in this
  sandbox (stat succeeds, open fails ENOENT - lightweight-env read
  restriction). Fleet pin 36542394eb3f7ab0... inherited from today's
  reclaim claims (c2afcfe4, 9e0bbc8b, 526dd133, 109e3e17), which
  re-verified it at relaunch time. The 4/4 per-side node-exact gate
  passes and cross-lane node-exact agreement carry the gate provenance.
- Both lane drivers (14165 on r5845+, 14170 on r5968+ at verify time)
  are owned by other sessions; this kit is read-only with respect to
  the lanes.
- Standard 11x11 empty board, 19 roots, two-stone root {60,27},
  third-move {100,108}, S2, and all closure classes remain UNKNOWN at
  all times; no verdicts consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is chain-owner only; nodes are df-pn
  bookkeeping, not game outcomes or distances; check.py / build.py not
  run (no repo checkout, customary disclosure); computer unreachable
  (scheduled-task run).

## Files

- `verify_dup_closure.sh` - independent verifier (F1-F13)
- `output/verify-run1.txt` - run 1 (exit 0)
- `output/verify-run2.txt` - run 2 (exit 0, byte-identical)
- `MANIFEST-sha256`
