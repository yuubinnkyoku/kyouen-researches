# Completion: n11 25th selection second probe k10 415098 15M reescalation (declared d2dabdeb, kit 759a839e fetch-back 13/13 byte-identical)

## Outcome (all MEASURED, fail-closed)

The 25th selection's second probe k10 (s5 index 415098, key
`1152921504606880801:0`, legal 85, cost-unknown child of the
serving class 12264, ladder rank 1, unknown_now 32 after the k09
adoption) resolved **LOSS(2) at nodes 3,787,250 = 25.2% of the
15M budget** - the SECOND consecutive worklist-head LOSS of the
k01-k10 chain.  WIN-stop did NOT fire (it is WIN-specific).

- Declaration `d2dabdeb` (HEAD pin `9e49f34a`, this lane's own
  k09 reaudit completion log) published BEFORE all fresh runs;
  pre-declaration scratch pairs disclosed there and republished
  in the kit.
- Fresh post-publication jsreplay replica pair (runner sha
  `84585617`, fresh cold solver per pass, --only=5 --memo=22):
  p1 = p2 = LOSS(2) nodes 3,787,250, node-identical; p2
  byte-identical to the disclosed scratch pair (`9ddb7f44`), p1
  (`ed5eb2bb`) differs only in wall_s (19 vs 18) - exactly the
  pre-registered allowance, ZERO deviation on (legal, budget,
  result, nodes).
- C++ scrutiny gate (pinned sources at commit `154f3b7a`, zig
  0.13.0 `d45312e6`, `zig c++ -std=c++20 -O2`, binary sha
  `febd3167` host-dependent): fresh post-publication pair p1 =
  p2 = LOSS(2) nodes 3,787,250 (wall_s 7/7), raws
  byte-identical (`255af8f9`) and identical to the scratch gate
  pair.  GATE-PASS `85,15000000,2,3787250` (gate_runner.sh,
  FAIL-closed).  **2-implementation node-exact LOSS agreement,
  4 cold passes + 4 scratch passes.**
- No earlier stage-1 2M record exists for k10; this Part is the
  first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second
  consecutive LOSS).

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event; LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  Before
any k10 adoption declaration, the canonical adoption effects
(census unknown/loss-known deltas, serving-class 12264
unknown_now 32 -> 31 expectation, ladder membership, worklist
64,237 -> 64,236 with the new head row) MUST be pre-measured
fresh at the then-current head, and the adoption Part must
follow the published k09 adoption + reaudit kits as molds.

## Kit

research/experiments/n11-twentyfifth-remainder-k10-415098-15m-reescalation-20261129/
(declaration `f7faf04d`-style single-file DECLARATION commit
`d2dabdeb`, kit commit `759a839e`, 12 kit files + DECLARATION,
MANIFEST-sha256 self-consistent, runner-jsreplay.js sha-pinned
replica NOT republished).  Fetch-back 13/13 byte-identical
(DECLARATION included).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
