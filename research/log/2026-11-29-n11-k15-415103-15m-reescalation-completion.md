# Completion log: n11 25th selection seventh probe k15 415103 15M reescalation (2026-11-29)

Single-owner long-term-lane Part, publish-then-execute.  Declaration
commit 1786518f (canonical copy relocated to
research/log/2026-11-29-n11-k15-415103-15m-reescalation-declaration.md
by this lane; the nonstandard research/declarations/ duplicate of
1786518f removed with this completion commit), kit commit
f3309e02, experiment dir
research/experiments/n11-twentyfifth-remainder-k15-415103-15m-reescalation-20261129/.
Fetch-back at the kit commit: 17/17 manifest-listed files plus
MANIFEST-sha256.txt byte-identical
(DECLARATION.md, README.md, batch-summary.json, MANIFEST-sha256.txt,
input/k15.input.csv, 11 raws/, scripts/gate_runner.sh,
scripts/third_impl.js) - full-length sha256 verification via the
raw CDN on every file.

## Result (all MEASURED, fail-closed; SSOT = the fresh runs)

- **k15 (s5 index 415103, key 1152921504623625249:0, legal 78,
  cost-unknown child of the serving class 12264, ladder rank 1,
  unknown_now 27) resolves LOSS(2) at nodes 2,042,919 = 13.6% of
  the 15M exact-replay budget.  SEVENTH consecutive worklist-head
  LOSS of the chain (k09 first, k10 second, k11 third, k12
  fourth, k13 fifth, k14 sixth, k15 seventh).  WIN-stop did NOT
  fire (WIN-specific).**  All pre-registered declaration
  expectations confirmed with ZERO deviation on (legal, budget,
  result, nodes).
- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694,
  sha-verified on this host; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary REBUILT on this host, sha
  2a36a50b, host-dependent bookkeeping): 4 cold passes on this
  host (pre-declaration scratch pair, formal fresh gate_runner.sh
  pair), ALL LOSS(2) nodes 2,042,919 wall_s 4, ALL raws
  byte-identical (e12483edb86f63d2df29488b127f46539c387ab2cf3ca2c94c39062ba9b5901b).
  GATE-PASS 78,15000000,2,2042919 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k14 kit runner 011dc188,
  body byte-identical).
- **Gate-binary calibration (this Part): BEFORE the k15 scratch,
  the rebuilt binary reproduced the published k14 raw exactly**
  (k14 input, budget 15M, GATE-PASS 92,15000000,2,4440435, raws
  byte-identical
  460945906b9db8947281096eea4c980d910e9740562be95b2105933e7855988a
  on both passes, matching the published k14 kit raws
  raws-at15m-k14-p1/p2.raw).
- Second implementation (AMENDMENT, disclosed in the declaration
  BEFORE execution, inherited unchanged from the k11-k14
  reescalations): the jsreplay replica runner (sha 84585617) of
  the k09/k10 template is sha-pinned in every chain kit MANIFEST
  and never republished as a tracked file in main; it was NOT
  reconstructible in this environment.  The independent
  second-implementation role is carried by the published canonical
  third_impl.js (sha 08ea958f, byte-verified against the published
  k14 reescalation kit script, republished in this kit's scripts/
  for self-containment): fresh post-publication pair LOSS(2),
  nodes 2,308,800, expansions 1,417,116, ttOverwrites 3,855,
  quads 95,670, wall_s 7.82/7.72, legalDerived 78 == legalIn,
  reason clean, identical passes on all node-level fields and
  identical to the disclosed scratch passes (wall_s differs only:
  scratch 7.75/7.76, third scratch pass 7.67).  2-implementation
  LOSS agreement on the result; supersede this amendment if a
  later lane republishes the jsreplay runner.
- Head basis of this Part: 2aa66d04... (6,922 rows WIN 234 /
  LOSS 6,688, k14 415102 15M canonical adoption kit commits
  5785b832 + 6778fc57, completion log 1c3ecf6e, reaudit kit
  4d58ff6c, reaudit completion log 2c57dcdf).
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS), k11
  21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8% (fifth
  LOSS), k14 29.6% (sixth LOSS), k15 13.6% (seventh consecutive
  LOSS).

## LOSS-row semantics

A resolved LOSS child is an experiment fact about ONE s5
position.  NOT a verdict for the serving class 12264, NOT a
win-hit, NOT a coverage event; LOSS rows do not drive owner-class
exclusion in the update8/refresh machinery.  The k15 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 27 -> 26 expectation, ladder
membership, the MEASURED owner union of s5 415103 to be
recomputed at the frozen graph per the k11 reaudit ERRATUM
precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.  The adoption Part (k14-style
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
