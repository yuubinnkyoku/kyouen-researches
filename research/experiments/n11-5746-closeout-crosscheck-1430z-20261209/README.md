# n11 5746 closeout cross-check, second implementation, PRE-COMPLETION edition (script-first)

2026-12-09 ~14:3xZ long-lane session. Same shape as the 14165/14170
editions (9df5d2ad / ce00c8fe / 47fd2497): the full-class structural
cross-check is published BEFORE the remaining rows (r5415-r5447)
complete, so the closeout re-run after LANE5746_DONE is a
already-published, pre-registered verifier.

`verify_closeout_5746.sh` (bash second implementation, no
kit-generated summary trusted, all checks from primary raws):

- P-block (8 checks): the four fleet pins (host_bin 36542394...,
  third_impl.js 08ea958f..., probe-worklist.csv 202992f5...,
  k18.input.csv 40a6aa78...), the pinned dup-predictions file
  (sha256 d85079c8..., published 84402257 BEFORE the relaunch),
  k18cal gate/third calibration state, and the 58-row segment/class
  fact.
- T-block (generic, per row r5390..r5447): .done format, gate 4-pass
  node-exact at max budget, .done-vs-replay re-derivation, escalation
  ladder (15M INDET -> 30M) re-derivation, empty pp .err, third A/B
  node-identity on fields 1-8,10- (wall excluded), .third.done prefix
  re-derivation, two-impl agreement; PENDING/INFLIGHT/CLOSED/
  TWO-IMPL-OPEN/GATE-OPEN state lines. NO verdict expectations
  hardcoded.
- S-block (from the PINNED predictions file only): S1 the three
  already-measured anchor primaries (r5390/r5391/r5412) byte-exact vs
  lane raws; S2 the three ledger-verdict dup rows (r5442 expect
  LOSS(2) vs ledger r487, r5443 expect WIN(1) vs ledger r491, r5445
  expect WIN(1) vs ledger r384) with key/legal cross-checks against
  the facts file -- verdict mismatch vs the ledger is a counted FAIL
  (machine-detectable anomaly); S3 the r5414 third pin.

## Mid-lane run (this publication)

- CLOSEOUT5746_OK=262 BAD=0, two runs byte-identical
  (output/closeout5746-run1.txt, run2.txt).
- At run time the driver (relaunched 14:09Z, claim 84402257) had
  closed r5414 third (LOSS(2) @13,469,200 pair-identical @15M,
  third/gate ratio 1.1893 -- the pinned S3 expectation LOSS(2)
  pair-identical held) and r5415 (LOSS(2) @3,869,920 + third
  @4,454,120 pair-identical @15M); r5416 in flight; r5442/r5443/r5445
  correctly reported PENDING by S2.
- One checker bug found and fixed BEFORE publication: the S3 awk
  emitted the row label with the leading "r" intact, producing an
  "rr5414" path lookup (always-PENDING false signal). Fixed to
  substr($1,2); post-fix S3 verifies r5414 PASS.

## Re-run instruction

After LANE5746_DONE, re-run this script (it is resume-safe and
state-aware); the closeout kit then publishes the final two runs.
TWO-IMPL-OPEN rows take the external-battery path (r5849/r5853
precedent, fbbb3d7d); GATE-OPEN rows the indef-100M path (r5950
precedent, 216f91f6).

## Epistemic status

11x11 empty board remains UNKNOWN. Verdicts NOT consumed;
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's;
nodes are df-pn ledger bookkeeping. check.py/build.py not executed in
this sandbox (repo checkout not present, disclosed per convention).
Personal computer unreachable (scheduled task run).
