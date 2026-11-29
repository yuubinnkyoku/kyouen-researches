# Completion log: n11 25th selection fourth probe k12 415100 15M reescalation (2026-11-29)

Single-owner long-term-lane Part, publish-then-execute.  Declaration
commit dc4347ed (HEAD pin 6c135cf2, re-fetched immediately before
that push; one path-independent fast-lane commit 6c135cf2, ag2q
primepower K1416, landed between the reaudit completion log
d7e36ac8 and this declaration; no conflict), kit commit 9b652393,
experiment dir
research/experiments/n11-twentyfifth-remainder-k12-415100-15m-reescalation-20261129/.
Fetch-back at the kit commit: 18/18 files byte-identical
(DECLARATION.md, README.md, batch-summary.json, MANIFEST-sha256.txt,
input/k12.input.csv, 12 raws/, scripts/gate_runner.sh,
scripts/third_impl.js).

## Result (all MEASURED, fail-closed; SSOT = the fresh runs)

- **k12 (s5 index 415100, key 1152921504606852129:0, legal 78,
  cost-unknown child of the serving class 12264, ladder rank 1,
  unknown_now 30) resolves LOSS(2) at nodes 2,367,729 = 15.8% of
  the 15M exact-replay budget.  FOURTH consecutive worklist-head
  LOSS of the chain (k09 first, k10 second, k11 third).  WIN-stop
  did NOT fire (WIN-specific).**  All pre-registered declaration
  expectations confirmed with ZERO deviation on (legal, budget,
  result, nodes).
- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694,
  sha-verified on this host; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary REBUILT on this host, sha
  451ab641, byte-identical to the standing host binary,
  host-dependent bookkeeping): 6 cold passes on this host
  (pre-declaration scratch pair, fresh post-publication pair,
  formal gate_runner.sh pair), ALL LOSS(2) nodes 2,367,729
  wall_s 4, ALL raws byte-identical (e317c1e0...).
  GATE-PASS 78,15000000,2,2367729 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k11 kit runner 0caa4260,
  body byte-identical).
- Second implementation (AMENDMENT, disclosed in the declaration
  BEFORE execution, inherited unchanged from the k11 reescalation):
  the jsreplay replica runner (sha 84585617) of the k09/k10
  template is sha-pinned in every chain kit MANIFEST and never
  republished as a tracked file in main; it was NOT
  reconstructible in this environment.  The independent
  second-implementation role is carried by the published canonical
  third_impl.js (sha 08ea958f, byte-verified against the published
  k11 reescalation kit script, republished in this kit's scripts/
  for self-containment): fresh post-publication pair LOSS(2),
  nodes 2,697,131, expansions 1,618,196, ttOverwrites 15,303,
  quads 95,670, wall_s 8.25/8.26, legalDerived 78 == legalIn,
  reason clean, identical passes on all node-level fields and
  identical to the disclosed scratch pair (wall_s differs only:
  scratch 8.38/8.35).  2-implementation LOSS agreement on the
  result; supersede this amendment if a later lane republishes
  the jsreplay runner.
- Head basis of this Part: dd36b1df... (6,919 rows WIN 234 /
  LOSS 6,685, k11 415099 15M canonical adoption kit commits
  c5d75b85 + ec643fc6, completion log 9c43ae03, reaudit kit
  2c261504, reaudit completion log d7e36ac8).
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS),
  k11 21.9% (third LOSS), k12 15.8% (fourth consecutive LOSS).

## LOSS-row semantics

A resolved LOSS child is an experiment fact about ONE s5
position.  NOT a verdict for the serving class 12264, NOT a
win-hit, NOT a coverage event; LOSS rows do not drive owner-class
exclusion in the update8/refresh machinery.  The k12 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 30 -> 29 expectation, ladder
membership, the MEASURED owner union of s5 415100 to be
recomputed at the frozen graph per the k11 reaudit ERRATUM
precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.  The adoption Part (k11-style
premeasure with G6 expected-merged-sha gate, then adoption, then
reaudit) is the next Part of this lane.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
