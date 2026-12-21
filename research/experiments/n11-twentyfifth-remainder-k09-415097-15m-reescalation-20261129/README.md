# n11 25th selection k09 415097 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's first probe
reescalation, declared single-owner publish-then-execute
(declaration commit `ab038dd2`, kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k09-415097-15m-reescalation-20261129/DECLARATION.md,
HEAD pin `4ac73cc0`), escalating the new worklist probe_order 1
row k09 (s5 index 415097, key `1152921504606864417:0`, legal 87,
cost-unknown child of the new rank-1 serving class 12264 per the
published 25th selection premeasure commit `12f732fd`) at the 15M
exact-replay budget on head basis `420644be...` (6,916/234/6,682,
the k08 958143 15M head of record).

## Result (all MEASURED, fail-closed)

- **k09 resolves LOSS(2) at nodes 2,373,383 = 15.8% of the 15M
  budget.  This is the FIRST worklist-head row of the k01-k09
  chain to resolve LOSS; WIN-stop did NOT fire (it is
  WIN-specific).**  Fresh post-publication jsreplay replica pair
  (runner sha `84585617`, byte-identical to the published k08
  reescalation kit's pinned runner; fresh cold solver per pass,
  --only=5 --memo=22): p1 = p2 = LOSS(2) nodes 2,373,383 (wall_s
  11 / 12), node-identical; fresh p2 byte-identical to the
  disclosed scratch pair (`6deed7ba`), fresh p1 (`a74f0aff`)
  differs only in wall_s - exactly the pre-registered allowance,
  ZERO deviation on (legal, budget, result, nodes).
- **C++ scrutiny gate cross-check: 2-implementation node-exact
  LOSS agreement.**  The pinned gate binary (built from the
  pinned gate sources at commit `154f3b7a`: root `9193f5b6`,
  residual micro `5976935d`, quarantine `2e36d694`; zig 0.13.0
  tarball `d45312e6`; `zig c++ -std=c++20 -O2`) ran BOTH a
  pre-declaration scratch pair and a fresh post-publication
  pair: p1 = p2 = LOSS(2) nodes 2,373,383 (wall_s 4/4) on all 4
  passes, raws byte-identical (`11ce1897`).  GATE-PASS
  `87,15000000,2,2373383` on the fresh pair (gate_runner.sh,
  FAIL-closed).  The pre-declaration scratch pair's raws were
  verified byte-identical (`11ce1897`) before being superseded
  by the fresh pair's identical raws; the disclosed scratch
  shas in the declaration stand.
- There is NO earlier stage-1 2M record for k09 (fresh
  selection row); this kit is the first published record for
  this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, **k09 15.8% (first LOSS)**.

## First-in-chain LOSS semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k09 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 33 -> 32 expectation, ladder
membership) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
