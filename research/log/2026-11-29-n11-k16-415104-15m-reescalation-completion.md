# Completion log: n11 25th selection eighth probe k16 415104 15M reescalation (2026-11-29)

Single-owner long-term-lane Part, publish-then-execute.  Declaration
commit 3996962e (canonical copy published directly at
research/log/2026-11-29-n11-k16-415104-15m-reescalation-declaration.md,
the standard location per the k15 cleanup precedent 9fa5f460; no
research/declarations/ duplicate was created this time), kit commit
200dca81, experiment dir
research/experiments/n11-twentyfifth-remainder-k16-415104-15m-reescalation-20261129/.
Fetch-back at the kit commit: 17/17 manifest-listed files plus
MANIFEST-sha256.txt byte-identical
(DECLARATION.md, README.md, batch-summary.json, MANIFEST-sha256.txt,
input/k16.input.csv, 11 raws/, scripts/gate_runner.sh,
scripts/third_impl.js) - full-length sha256 verification on every
file (in-run pure-JS sha256, calibrated on the "abc" and empty-string
vectors after fixing an hh=g2 update-order bug found this session).

## Result (all MEASURED, fail-closed; SSOT = the fresh runs)

- **k16 (s5 index 415104, key 1152921504640402465:0, legal 85,
  cost-unknown child of the serving class 12264, ladder rank 1,
  unknown_now 26) resolves LOSS(2) at nodes 3,816,042 = 25.4% of
  the 15M exact-replay budget.  EIGHTH consecutive worklist-head
  LOSS of the chain (k09 first, k10 second, k11 third, k12
  fourth, k13 fifth, k14 sixth, k15 seventh, k16 eighth).
  WIN-stop did NOT fire (WIN-specific).**  All pre-registered
  declaration expectations confirmed with ZERO deviation on
  (legal, budget, result, nodes).
- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694,
  sha-verified on this host; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary REBUILT on this host, sha
  78d56d0f, host-dependent bookkeeping): 4 cold passes on this
  host (pre-declaration scratch pair, formal fresh gate_runner.sh
  pair), ALL LOSS(2) nodes 3,816,042, node-identical.  Scratch
  wall_s 8/7 (the pair differs ONLY in that bookkeeping field,
  disclosed in the declaration; k15's pairs were byte-identical
  including wall_s); the formal fresh pair is byte-identical
  63b0b011759e0f85076b88565a5bf205c87dd9945e3ff805fff0cfa4dbf77a4b
  on both passes (wall_s 8/8), also byte-identical to scratch p1.
  GATE-PASS 85,15000000,2,3816042 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k15 kit runner, body
  byte-identical).
- **Gate-binary calibration (this Part): BEFORE the k16 scratch,
  the rebuilt binary reproduced the published k15 raw exactly**
  (k15 input, budget 15M, GATE-PASS 78,15000000,2,2042919, raws
  byte-identical
  e12483edb86f63d2df29488b127f46539c387ab2cf3ca2c94c39062ba9b5901b
  on both passes, matching the published k15 kit raws
  raws-at15m-k15-p1/p2.raw).
- Second implementation (AMENDMENT, disclosed in the declaration
  BEFORE execution, inherited unchanged from the k11-k15
  reescalations): the jsreplay replica runner (sha 84585617) of
  the k09/k10 template is sha-pinned in every chain kit MANIFEST
  and never republished as a tracked file in main; it was NOT
  reconstructible in this environment.  The independent
  second-implementation role is carried by the published canonical
  third_impl.js (sha 08ea958f, byte-verified against the published
  k15 reescalation kit script, republished in this kit's scripts/
  for self-containment): fresh post-publication pair LOSS(2),
  nodes 4,434,972, expansions 2,422,178, ttOverwrites 522,118,
  quads 95,670, wall_s 13.97/13.99, legalDerived 85 == legalIn,
  reason clean, identical passes on all node-level fields and
  identical to the disclosed scratch passes (wall_s differs only:
  scratch 13.80/13.94, third scratch pass 13.85).
  2-implementation LOSS agreement on the result; supersede this
  amendment if a later lane republishes the jsreplay runner.
- Head basis of this Part: 54aaa796... (6,923 rows WIN 234 /
  LOSS 6,689, k15 415103 15M canonical adoption kit commit
  65c165a0, completion log fe8bf42d, reaudit kit 4a5ebc40,
  reaudit completion log 4a5dd682).
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS), k11
  21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8% (fifth
  LOSS), k14 29.6% (sixth LOSS), k15 13.6% (seventh LOSS), k16
  25.4% (eighth consecutive LOSS).

## LOSS-row semantics

A resolved LOSS child is an experiment fact about ONE s5
position.  NOT a verdict for the serving class 12264, NOT a
win-hit, NOT a coverage event; LOSS rows do not drive owner-class
exclusion in the update8/refresh machinery.  The k16 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 26 -> 25 expectation, ladder
membership, the MEASURED owner union of s5 415104 to be
recomputed at the frozen graph per the k11 reaudit ERRATUM
precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.  The adoption Part (k15-style
premeasure with G6 expected-merged-sha gate, then adoption, then
reaudit) is the next Part of this lane.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.  This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
