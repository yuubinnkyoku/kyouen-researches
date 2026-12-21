# Completion log: n11 25th selection fifth probe k13 415101 15M reescalation (2026-11-29)

Single-owner long-term-lane Part, publish-then-execute.  Declaration
commit 99adbc35 (HEAD pin 412c81a1, re-fetched immediately before
that push; the path-independent fast-lane ag2q even-characteristic
direction-coverage declaration 6ad260fc / kit 412c81a1 landed
between the k12 reaudit completion log c0180efd and this
declaration; no conflict), kit commit ed1ac668, experiment dir
research/experiments/n11-twentyfifth-remainder-k13-415101-15m-reescalation-20261129/.
Fetch-back at the kit commit: 18/18 files byte-identical
(DECLARATION.md, README.md, batch-summary.json, MANIFEST-sha256.txt,
input/k13.input.csv, 12 raws/, scripts/gate_runner.sh,
scripts/third_impl.js).

## Result (all MEASURED, fail-closed; SSOT = the fresh runs)

- **k13 (s5 index 415101, key 1152921504611042337:0, legal 87,
  cost-unknown child of the serving class 12264, ladder rank 1,
  unknown_now 29) resolves LOSS(2) at nodes 3,565,863 = 23.8% of
  the 15M exact-replay budget.  FIFTH consecutive worklist-head
  LOSS of the chain (k09 first, k10 second, k11 third, k12
  fourth).  WIN-stop did NOT fire (WIN-specific).**  All
  pre-registered declaration expectations confirmed with ZERO
  deviation on (legal, budget, result, nodes).
- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694,
  sha-verified on this host; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary REBUILT on this host, sha
  1529307f, host-dependent bookkeeping): 4 cold passes on this
  host (pre-declaration scratch pair, formal fresh gate_runner.sh
  pair), ALL LOSS(2) nodes 3,565,863 wall_s 7, ALL raws
  byte-identical (dddafcc2...).  GATE-PASS
  87,15000000,2,3565863 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k12 kit runner e1bf44b4,
  body byte-identical).
- Second implementation (AMENDMENT, disclosed in the declaration
  BEFORE execution, inherited unchanged from the k11/k12
  reescalations): the jsreplay replica runner (sha 84585617) of
  the k09/k10 template is sha-pinned in every chain kit MANIFEST
  and never republished as a tracked file in main; it was NOT
  reconstructible in this environment.  The independent
  second-implementation role is carried by the published canonical
  third_impl.js (sha 08ea958f, byte-verified against the published
  k12 reescalation kit script, republished in this kit's scripts/
  for self-containment): fresh post-publication pair LOSS(2),
  nodes 4,131,156, expansions 2,271,027, ttOverwrites 355,215,
  quads 95,670, wall_s 12.91/12.65, legalDerived 87 == legalIn,
  reason clean, identical passes on all node-level fields and
  identical to the disclosed scratch passes (wall_s differs only:
  scratch 12.47/12.70, third scratch pass 12.50).  2-implementation
  LOSS agreement on the result; supersede this amendment if a
  later lane republishes the jsreplay runner.
- Head basis of this Part: ad76f552... (6,920 rows WIN 234 /
  LOSS 6,686, k12 415100 15M canonical adoption kit commits
  4dce7a04 + 2d9356a2, completion log 86175b2e, reaudit kit
  5b6307d9, reaudit completion log c0180efd).
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS),
  k11 21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8%
  (fifth consecutive LOSS).

## LOSS-row semantics

A resolved LOSS child is an experiment fact about ONE s5
position.  NOT a verdict for the serving class 12264, NOT a
win-hit, NOT a coverage event; LOSS rows do not drive owner-class
exclusion in the update8/refresh machinery.  The k13 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 29 -> 28 expectation, ladder
membership, the MEASURED owner union of s5 415101 to be
recomputed at the frozen graph per the k11 reaudit ERRATUM
precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.  The adoption Part (k12-style
premeasure with G6 expected-merged-sha gate, then adoption, then
reaudit) is the next Part of this lane.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
