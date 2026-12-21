# n11 25th selection second probe k10 415098 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's second probe
reescalation, declared single-owner publish-then-execute
(declaration commit `d2dabdeb`, kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k10-415098-15m-reescalation-20261129/DECLARATION.md,
HEAD pin `9e49f34a`), escalating the new worklist probe_order 1
row k10 (s5 index 415098, key `1152921504606880801:0`, legal 85,
cost-unknown child of the serving class 12264 per the published
k09 adoption reaudit kit `2fb0350c`, completion log `9e49f34a`)
at the 15M exact-replay budget on head basis `f532e6ed...`
(6,917/234/6,683, the k09 415097 15M head of record).

## Result (all MEASURED, fail-closed)

- **k10 resolves LOSS(2) at nodes 3,787,250 = 25.2% of the 15M
  budget.  This is the SECOND consecutive worklist-head row of
  the chain to resolve LOSS (k09 was the first); WIN-stop did
  NOT fire (it is WIN-specific).**  Fresh post-publication
  jsreplay replica pair (runner sha `84585617`, byte-identical
  to the published k09 reescalation kit's pinned runner; fresh
  cold solver per pass, --only=5 --memo=22): p1 = p2 = LOSS(2)
  nodes 3,787,250 (wall_s 19 / 18), node-identical; fresh p2
  byte-identical to the disclosed scratch pair (`9ddb7f44`),
  fresh p1 (`ed5eb2bb`) differs only in wall_s - exactly the
  pre-registered allowance, ZERO deviation on (legal, budget,
  result, nodes).
- **C++ scrutiny gate cross-check: 2-implementation node-exact
  LOSS agreement.**  The pinned gate binary (built from the
  pinned gate sources at commit `154f3b7a`: root `9193f5b6`,
  residual micro `5976935d`, quarantine `2e36d694`; zig 0.13.0
  tarball `d45312e6`; `zig c++ -std=c++20 -O2`) ran BOTH a
  pre-declaration scratch pair and a fresh post-publication
  pair: p1 = p2 = LOSS(2) nodes 3,787,250 (wall_s 7/7) on all 4
  passes, raws byte-identical (`255af8f9`).  GATE-PASS
  `85,15000000,2,3787250` on the fresh pair (gate_runner.sh,
  FAIL-closed).
- There is NO earlier stage-1 2M record for k10 (fresh
  selection row); this kit is the first published record for
  this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), **k10 25.2% (second
  consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k10 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 32 -> 31 expectation, ladder
membership) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
