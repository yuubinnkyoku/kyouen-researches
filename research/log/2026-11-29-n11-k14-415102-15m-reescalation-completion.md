# Completion log: n11 25th selection sixth probe k14 415102 15M reescalation (2026-11-29)

Single-owner long-term-lane Part, publish-then-execute.  Declaration
commit 87f0b47b (canonical copy relocated by commit f06249a4 to
research/log/2026-11-29-n11-k14-415102-15m-reescalation-declaration.md;
the nonstandard research/declarations/ duplicate of 87f0b47b removed
by commit efe6b494), kit commit 926572e6, experiment dir
research/experiments/n11-twentyfifth-remainder-k14-415102-15m-reescalation-20261129/.
Fetch-back at the kit commit: 18/18 files byte-identical
(DECLARATION.md, README.md, batch-summary.json, MANIFEST-sha256.txt,
input/k14.input.csv, 11 raws/, scripts/gate_runner.sh,
scripts/third_impl.js).

## Result (all MEASURED, fail-closed; SSOT = the fresh runs)

- **k14 (s5 index 415102, key 1152921504615236641:0, legal 92,
  cost-unknown child of the serving class 12264, ladder rank 1,
  unknown_now 28) resolves LOSS(2) at nodes 4,440,435 = 29.6% of
  the 15M exact-replay budget.  SIXTH consecutive worklist-head
  LOSS of the chain (k09 first, k10 second, k11 third, k12
  fourth, k13 fifth, k14 sixth).  WIN-stop did NOT fire
  (WIN-specific).**  All pre-registered declaration expectations
  confirmed with ZERO deviation on (legal, budget, result, nodes).
- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694,
  sha-verified on this host; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary REBUILT on this host, sha
  1529307f, host-dependent bookkeeping): 4 cold passes on this
  host (pre-declaration scratch pair, formal fresh gate_runner.sh
  pair), ALL LOSS(2) nodes 4,440,435 wall_s 9, ALL raws
  byte-identical (460945906b9db8947281096eea4c980d910e9740562be95b2105933e7855988a).
  GATE-PASS 92,15000000,2,4440435 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k13 kit runner 554a0f75,
  body byte-identical).
- Second implementation (AMENDMENT, disclosed in the declaration
  BEFORE execution, inherited unchanged from the k11/k12/k13
  reescalations): the jsreplay replica runner (sha 84585617) of
  the k09/k10 template is sha-pinned in every chain kit MANIFEST
  and never republished as a tracked file in main; it was NOT
  reconstructible in this environment.  The independent
  second-implementation role is carried by the published canonical
  third_impl.js (sha 08ea958f, byte-verified against the published
  k13 reescalation kit script, republished in this kit's scripts/
  for self-containment): fresh post-publication pair LOSS(2),
  nodes 5,168,826, expansions 2,897,660, ttOverwrites 1,064,701,
  quads 95,670, wall_s 16.31/16.61, legalDerived 92 == legalIn,
  reason clean, identical passes on all node-level fields and
  identical to the disclosed scratch passes (wall_s differs only:
  scratch 16.45/16.27, third scratch pass 16.79).  2-implementation
  LOSS agreement on the result; supersede this amendment if a
  later lane republishes the jsreplay runner.
- Head basis of this Part: a53b5863... (6,921 rows WIN 234 /
  LOSS 6,687, k13 415101 15M canonical adoption kit commits
  eee95d36 + 601f73f6 + 0362ef27, completion log b6dfd24d,
  reaudit kit c21f2a67, reaudit completion log 2aba4a10).
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS),
  k11 21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8%
  (fifth LOSS), k14 29.6% (sixth consecutive LOSS).

## LOSS-row semantics

A resolved LOSS child is an experiment fact about ONE s5
position.  NOT a verdict for the serving class 12264, NOT a
win-hit, NOT a coverage event; LOSS rows do not drive owner-class
exclusion in the update8/refresh machinery.  The k14 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 28 -> 27 expectation, ladder
membership, the MEASURED owner union of s5 415102 to be
recomputed at the frozen graph per the k11 reaudit ERRATUM
precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.  The adoption Part (k13-style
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
