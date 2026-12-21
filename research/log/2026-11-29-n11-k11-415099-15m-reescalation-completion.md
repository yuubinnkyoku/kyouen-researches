# Completion log: n11 25th selection third probe k11 415099 15M reescalation (2026-11-29)

Single-owner long-term-lane Part, publish-then-execute.  Declaration
commit e0b4c728 (HEAD pin 07ccccf9, re-fetched immediately before
that push), kit commit 49621ffa, experiment dir
research/experiments/n11-twentyfifth-remainder-k11-415099-15m-reescalation-20261129/.
Fetch-back at the kit commit: 18/18 files byte-identical
(DECLARATION.md, README.md, batch-summary.json, MANIFEST-sha256.txt,
input/k11.input.csv, 12 raws/, scripts/gate_runner.sh,
scripts/third_impl.js).  Between the declaration and the kit push
two path-independent fast-lane commits (35db1d0d, b777b668, ag2q
primepower K1414) landed; no conflict.

## Result (all MEASURED, fail-closed; SSOT = the fresh runs)

- **k11 (s5 index 415099, key 1152921504606856225:0, legal 91,
  cost-unknown child of the serving class 12264, ladder rank 1)
  resolves LOSS(2) at nodes 3,288,564 = 21.9% of the 15M
  exact-replay budget.  THIRD consecutive worklist-head LOSS of
  the chain (k09 first, k10 second).  WIN-stop did NOT fire
  (WIN-specific).**  All pre-registered declaration expectations
  confirmed with ZERO deviation on (legal, budget, result, nodes).
- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694, raw-fetched
  and sha-verified on this host; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary sha 42df2fc1, host-dependent
  bookkeeping): 6 cold passes on this host (pre-declaration scratch
  pair, fresh post-publication pair, formal gate_runner.sh pair),
  ALL LOSS(2) nodes 3,288,564 wall_s 6, ALL raws byte-identical
  (af90905e...).  GATE-PASS 91,15000000,2,3288564 (gate_runner.sh,
  FAIL-closed, machine-adapted from the published k10 kit runner
  99bf2c4c, body byte-identical).
- Second implementation (AMENDMENT, disclosed in the declaration
  BEFORE execution): the jsreplay replica runner (sha 84585617) of
  the k09/k10 template is sha-pinned in every chain kit MANIFEST
  and never republished as a tracked file in main; it was NOT
  reconstructible in this environment.  The independent
  second-implementation role is carried by the published canonical
  third_impl.js (sha 08ea958f, byte-verified against the k07
  thirdimpl kit script, republished in this kit's scripts/ for
  self-containment): fresh post-publication pair LOSS(2), nodes
  3,811,931, expansions 2,131,491, ttOverwrites 211,267,
  quads 95,670, wall_s 11.49/11.30, legalDerived 91 == legalIn,
  reason clean, identical passes on all node-level fields and
  identical to the disclosed scratch pair (wall_s differs only).
  2-implementation LOSS agreement on the result; supersede this
  amendment if a later lane republishes the jsreplay runner.
- Head basis of this Part: 4dced109... (6,918 rows WIN 234 /
  LOSS 6,684, k10 415098 15M canonical adoption kit 57b1a7fa,
  reaudit kit fef94632, completion log a166d087).
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS),
  k11 21.9% (third consecutive LOSS).

## LOSS-row semantics

A resolved LOSS child is an experiment fact about ONE s5 position.
NOT a verdict for the serving class 12264, NOT a win-hit, NOT a
coverage event; LOSS rows do not drive owner-class exclusion in the
update8/refresh machinery.  The k11 LOSS row's canonical adoption
effects (census unknown/loss-known deltas, serving-class 12264
unknown_now 31 -> 30 expectation, ladder membership) MUST be
pre-measured fresh at the then-current head before any adoption
declaration.  The adoption Part (k10-style premeasure with G6
expected-merged-sha gate, then adoption, then reaudit) is the next
Part of this lane.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
