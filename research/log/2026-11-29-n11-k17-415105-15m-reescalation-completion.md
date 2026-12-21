# Completion log: n11 25th selection ninth probe k17 415105 15M reescalation (2026-11-29)

Single-owner long-term-lane Part, publish-then-execute.  Declaration
commit 98663118 (canonical copy published directly at
research/log/2026-11-29-n11-k17-415105-15m-reescalation-declaration.md,
the standard location per the k15 cleanup precedent 9fa5f460; no
research/declarations/ duplicate was created), kit commit a86f6c64,
experiment dir
research/experiments/n11-twentyfifth-remainder-k17-415105-15m-reescalation-20261129/.
Fetch-back at the kit commit: 17/17 manifest-listed files
byte-identical (DECLARATION.md, README.md, batch-summary.json,
input/k17.input.csv, 11 raws/, scripts/gate_runner.sh,
scripts/third_impl.js) - full-length sha256 verification on every
file (sandbox-side bash sha256sum against the pushed blobs;
MANIFEST-sha256.txt itself verified by recomputation).

## Result (all MEASURED, fail-closed; SSOT = the fresh runs)

- **k17 (s5 index 415105, key 1152921504606848033:8192, legal 88,
  cost-unknown child of the serving class 12264, ladder rank 1,
  unknown_now 25) resolves LOSS(2) at nodes 3,052,694 = 20.4% of
  the 15M exact-replay budget.  NINTH consecutive worklist-head
  LOSS of the chain (k09 first, k10 second, k11 third, k12
  fourth, k13 fifth, k14 sixth, k15 seventh, k16 eighth, k17
  ninth).  WIN-stop did NOT fire (WIN-specific).**  All
  pre-registered declaration expectations confirmed with ZERO
  deviation on (legal, budget, result, nodes).
- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694,
  sha-verified on this host; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary REBUILT on this host, sha
  63bc69a4, host-dependent bookkeeping): 4 cold passes on this
  host (pre-declaration scratch pair, formal fresh gate_runner.sh
  pair), ALL LOSS(2) nodes 3,052,694, and ALL FOUR raws
  byte-identical
  f9fbc1cc3be8f525b79f233f369b5814f07edf60d2f5108b26175f81e759378d
  including the wall_s 6/6 field (like k15's chain, k16's
  wall_s-straddling scratch pair did not recur).
  GATE-PASS 88,15000000,2,3052694 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k16 kit runner with the k17
  evidence in the comment block).
- **Gate-binary calibration (this Part): BEFORE the k17 scratch,
  the rebuilt binary reproduced the published k16 raw exactly**
  (k16 input, budget 15M, GATE-PASS 85,15000000,2,3816042, raw
  byte-identical
  63b0b011759e0f85076b88565a5bf205c87dd9945e3ff805fff0cfa4dbf77a4b
  including the wall_s 8 field, matching the published k16 kit
  raws raws-at15m-k16-p1/p2.raw).
- Second implementation (AMENDMENT, disclosed in the declaration
  BEFORE execution, inherited unchanged from the k11-k16
  reescalations): the jsreplay replica runner (sha 84585617) of
  the k09/k10 template is sha-pinned in every chain kit MANIFEST
  and never republished as a tracked file in main; it was NOT
  reconstructible in this environment.  The independent
  second-implementation role is carried by the published canonical
  third_impl.js (sha 08ea958f, byte-verified against the published
  k16 reescalation kit script, republished in this kit's scripts/
  for self-containment): fresh post-publication pair LOSS(2),
  nodes 3,513,901, expansions 1,980,524, ttOverwrites 127,587,
  quads 95,670, wall_s 11.54/11.61, legalDerived 88 == legalIn,
  reason clean, identical passes on all node-level fields and
  identical to the disclosed scratch passes (wall_s differs only:
  scratch 11.49/11.59, third scratch pass 11.57).
  2-implementation LOSS agreement on the result; supersede this
  amendment if a later lane republishes the jsreplay runner.
- Head basis of this Part: a0aeb868... (6,924 rows WIN 234 /
  LOSS 6,690, k16 415104 15M canonical LOSS-row adoption
  declaration 8e1a7e1e, kit 4373d013, completion log 2317c929,
  adoption reaudit kit parts af9a15d7, e685bdeb, 59e1bcb4,
  bd4384ee, 8c1e97d4, 53b41901, 5d4a3254, reaudit completion
  log 57e4b7b4; declaration HEAD pin re-fetched immediately
  before the declaration push).
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS),
  k11 21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8%
  (fifth LOSS), k14 29.6% (sixth LOSS), k15 13.6% (seventh LOSS),
  k16 25.4% (eighth LOSS), k17 20.4% (ninth consecutive LOSS).

## LOSS-row semantics

A resolved LOSS child is an experiment fact about ONE s5
position.  NOT a verdict for the serving class 12264, NOT a
win-hit, NOT a coverage event; LOSS rows do not drive owner-class
exclusion in the update8/refresh machinery.  The k17 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 25 -> 24 expectation, ladder
membership, the MEASURED owner union of s5 415105 to be
recomputed at the frozen graph per the k11 reaudit ERRATUM
precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.  The adoption Part (k16-style
premeasure with G6 expected-merged-sha gate, then adoption, then
reaudit) is the next Part of this lane; the k16 adoption
(increment 182f805b, merged head a0aeb868, maker b4dd0c30,
battery cb933903) is the mold.  Per the k16 chain experience,
the adoption-side premeasure of the NEXT row (s5 415106, key
1152921504606848033:268435456, legal 88) is the worklist second
row; the premeasure must re-derive the worklist head fresh at
the then-current head before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.  This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
