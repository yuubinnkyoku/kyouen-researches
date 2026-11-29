# Completion log: n11 25th selection k09 415097 15M reescalation COMPLETE (2026-11-29)

Single-owner publish-then-execute Part COMPLETE.  Declaration
`ab038dd2` (HEAD pin `4ac73cc0`); kit `86d329b2`; fetch-back
13/13 files byte-identical (DECLARATION, README, batch-summary,
MANIFEST-sha256.txt, input, 6 raws + gate-status log,
gate_runner.sh; MANIFEST self-consistent).

## Measured result

- **k09 (s5 index 415097, key `1152921504606864417:0`, legal 87,
  cost-unknown child of the new rank-1 serving class 12264 per
  the published 25th selection premeasure `12f732fd`) resolves
  LOSS(2) at nodes 2,373,383 = 15.8% of the 15M budget.**
- **FIRST worklist-head LOSS of the k01-k09 chain; WIN-stop did
  NOT fire (it is WIN-specific).**  The row is an experiment fact
  about one s5 position: NOT a class verdict, NOT a win-hit, NOT
  a coverage event (LOSS rows do not drive owner-class exclusion
  in the update8/refresh machinery).
- Fresh post-publication jsreplay replica pair (runner
  `84585617`, fresh cold solver per pass): p1 = p2 = LOSS(2)
  nodes 2,373,383 (wall_s 11 / 12), node-identical; fresh p2
  byte-identical to the disclosed scratch pair (`6deed7ba`),
  fresh p1 (`a74f0aff`) differs only in wall_s - exactly the
  pre-registered allowance, ZERO deviation on
  (legal, budget, result, nodes).
- **C++ scrutiny gate cross-check: 2-implementation node-exact
  LOSS agreement**, scratch pair AND fresh pair (4 passes
  total): p1 = p2 = LOSS(2) nodes 2,373,383 (wall_s 4/4), raws
  byte-identical `11ce1897` on all 4 passes; GATE-PASS
  `87,15000000,2,2373383` FAIL-closed.  Gate sources pinned at
  commit `154f3b7a` (root `9193f5b6`, residual micro
  `5976935d`, quarantine `2e36d694`), zig 0.13.0 `d45312e6`,
  `zig c++ -std=c++20 -O2`.
- Fresh selection row: NO earlier stage-1 2M record; this Part
  is the first published record for k09.
- Chain resolution-cost record: k01 36.4% @50M-budget lane,
  k02 53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%,
  k07 31.3%, k08 14.9%, k09 15.8% (first LOSS).

## Next (owning lane continues)

1. k09 LOSS-row canonical adoption premeasure at the
   then-current head (census unknown/loss-known deltas,
   serving-class 12264 unknown_now 33 -> 32 expectation, ladder
   membership; LOSS-row adoption semantics have no precedent in
   the k01-k08 chain and MUST be pre-measured fresh before any
   adoption declaration).
2. Then the k09 adoption Part (maker/battery/merger on the
   pinned k08 adoption kit template `33d7f16d`), followed by a
   flip-census reaudit Part (template k08 reaudit kit
   `5762112e`).

NO verdict claimed or consumed.  The standard 11x11 empty
board: UNKNOWN.  All 19 central-reply roots: UNKNOWN.
Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 and 34269 included):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.
