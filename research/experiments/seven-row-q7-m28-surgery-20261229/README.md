# Seven-row q=7, 7x28: witness surgery at the (7,7) frontier — COMPLETE 1-move and 2-move sequentially-safe negatives, m=27 and m=26 seed families (2026-12-29 fast lane)

Single-owner lane declared in
`research/log/2026-12-29-seven-row-q7-m28-surgery-declaration.md`
(declaration commit immediately after 55b3a13b, the (7,8) m26 surgery
part-2 completion of the same session).

## Method

Witness surgery, identical machinery to the (7,8) m26 kit
(`research/experiments/seven-row-q8-m26-surgery-20261229/`, same
session): the published dual-verified 7x27 witness (41 stones, rows
[6,6,6,5,6,6,6],
`research/experiments/seven-row-q7-m27-class-split-20261128/output/w77_27.json`,
copied as `output/w77_27_witness_source.json`) is placed onto the 7x28
board and repaired by exact stone-move search. All arithmetic is exact
integer (circle x^2+y^2+Dx+Ey+F=0 canonical integer form; lines
primitive integer form), reusing the pinned `sat.js` primitives
verbatim (sha256 fcc0cfd8..., byte-identical to the q7 m27 class-split
kit pin AND the (7,8) m26 kit pin — one pinned verifier across lanes).

Placement equivalence: the 8 placements of the m=27 witness on 7x28
(4 reflections x offsets dx=0,1) fall into exactly two board-symmetry
classes — {id@0, H@1, V@0, HV@1} (class A) and {id@1, H@0, V@1, HV@0}
(class B). Both are safe with exactly ONE unblocked cell, in the
deficient row 3 at the free-column side: class A = id@0 (target
(27,3)), class B = id@1 (target (0,3)). This reproduces the
disclosure of the 2026-11-28 m28 class-split declaration
(`output/seeds_placements.json`). Note the two classes are
board-isomorphic (H_board maps one to the other), so their search
statistics are near-identical by structure; the underlying first-move
key sets overlap in only 97 of 852 keys.

## Headline results

1. **1-move (2-edit) surgery: complete negative on both classes.**
   For each placement: the unique unblocked cell t has exactly one
   (q-2)-stone curve (the deficient row line y=3), giving 23 candidate
   add-cells; with the exact safety filter (every 6-stone curve through
   s must contain the removed stone r: 675 rejects) and the exact
   t-block filter (110 rejects), 158 (r,s) candidates reached the
   pinned verifyConfig decider; 0 hits.
   `output/repair1_classA_dx0.json`, `output/repair1_classB_dx1.json`.
2. **2-move (4-edit) sequentially-safe surgery: complete negative on
   both classes.** Every safe first move over all 155 empty cells (no
   target-blocking requirement), exact uncovered set U1 per
   intermediate config, exact per-target help-set intersection for the
   second move (necessary condition: a target unblocked in C1 can only
   become blocked by a curve through the new stone s2 carrying exactly
   q-2 = 5 stones of C1, or by occupying the target itself), r2 on
   every 6-stone curve of C1 through s2 (safety of move 2), fast-decider
   exact evaluation with the pinned verifyConfig as final decider for
   every would-be hit (MISMATCH guard; none occurred; at q=7 no
   special-case target-occupied removal ever reached verifyConfig:
   specialVerifyCalls = 0).
   Class A: 852 safe first moves / 13,725 s2 candidates / 76,675 exact
   second-move evaluations / 0 hits. Class B: 852 / 13,727 / 76,662 /
   0. Totals: 1,704 safe first moves, 27,452 s2 candidates, 153,337
   exact second-move evaluations, **0 hits** (`output/p2c_summary.json`,
   per-move progress `output/p2c_A.jsonl`, `output/p2c_B.jsonl`).
3. **A/B validation of the fast decider** (`scripts/ab.js`,
   `output/ab_classA.json`, `output/ab_classB.json`): for every safe
   first move of both seeds (852/852 each), the incremental uncovered
   set from `uncoveredMove(P, r1, s1)` equals the from-scratch reference
   (full curve re-enumeration of C1, independent code path), and the
   pinned `verifyConfig(C1)` is consistent in every case. Verdict PASS
   on both seeds.
4. Calibration: native 7x27 census of the witness source reproduces
   the dual-verified published record bit-exact (safe, maximal,
   unblocked [], 22 blockers, rows [6,6,6,5,6,6,6]);
   placement censuses reproduce the m28 class-split declaration
   disclosure; negative controls: rm(0,3) -> safe but not maximal
   (cell (0,3)); add(27,3) -> maximal safe but 42 stones
   (rows [6,6,6,6,6,6,6], not row-deficient, hence not a witness).

## Part 2: m=26 witness seed family (secondary seeds)

The published 7x26 rowY3 witness (41 stones, rows [6,6,6,5,6,6,6],
`output/w77_26_witness_source.json`, dual-verified in the q7
witness-search kit) placed on 7x28: all 12 placements (4 reflections
x dx in {0,1,2}) are safe with exactly TWO unblocked cells, both in
row 3 (`output/seeds_w26_placements.json`), falling into THREE
board-symmetry orbits — {id@0, H@2, V@0, HV@2} (targets (26,3),(27,3)),
{id@1, H@1, V@1, HV@1} (targets (0,3),(27,3)), {id@2, H@0, V@2, HV@0}
(targets (0,3),(1,3)). All three representatives searched with the
same complete 2-move machinery (multi-target help-set intersection;
a 1-move repair of a 2-target seed is caught as HIT1 by the phase-1
uncovered-set check — none occurred):

- id@0: 905 safe first moves / 13,533 s2 candidates / 73,416 exact
  second-move evaluations / 0 hits.
- id@1: 905 / 13,533 / 73,416 / 0.
- id@2: 905 / 13,533 / 73,441 / 0.
- A/B validation on the id@0 seed: 905/905 PASS
  (`output/ab_w26_id0.json`).
- Key sets are distinct searches (pairwise common first-move keys
  164/42/164 of 905; 143 vs the m=27 class-A run).

## Grand totals (both seed families)

5 non-equivalent placements searched: 4,419 safe first moves,
68,051 s2 candidates, 373,610 exact second-move evaluations,
0 special-case verifyConfig calls, **0 hits**
(`output/p2c_summary.json`).

## Combined statement

Within the space of configs reachable from the m=27 OR m=26 witness
placements on 7x28 by at most two sequentially safe stone moves (edit
distance <= 4, intermediate config safe), there is NO row-deficient
maximal-safe 41-stone configuration. This is the first quantitative
isolation bound at the (7,7) frontier width 7x28, and the q=7
analogue of the (7,8) 7x26 result (K3755) established by the same
machinery in the same session. Together with the 2026-11-15 result
(the m=26-seed neighborhood at 7x27 is exhausted up to sd 4 plus
line-3-additions), every surgery neighborhood tested at the (7,7) and
(7,8) frontiers is negative: consecutive-width witness jumps are
never small. M_{7,7} ∈ [28,708] unchanged.

## Scope and non-claims

- Surgery negatives are **edit-distance-bounded statements only**.
  NOT width absence: no claim that 7x28 has no witness.
- "Jump" pairs where both single moves are individually unsafe but the
  pair is jointly safe are NOT covered and are not claimed.
- 3-move search not attempted.
- The 2026-11-28 SAT-side m28 declarations (class-split / classes012 /
  deep-deficiency) are untouched; this kit is disjoint in method.
- Standard 11x11 empty board: UNKNOWN at all times; verdicts not
  consumed; WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `scripts/surgery.js`: census/curves-through/repair1/seeds + the exact
  move-evaluation core (prep/uncoveredMove).
- `scripts/phase2c.js`: complete 2-move sequentially-safe driver
  (w=7, m=28, q=7; resumable, budget-capped).
- `scripts/ab.js`: A/B validation driver (w=7, m=28, q=7).
- `scripts/sat.js`: pinned repo verifier/primitives (sha256 fcc0cfd8,
  byte-identical to the q7 m27 class-split kit and the (7,8) m26 kit).
- `output/`: both witness sources (m=27, m=26), all five seeds,
  placement censuses, repair1 records, negative controls, the five
  complete 2-move progress JSONLs (one line per safe first move: key,
  U1 size, s2cand, nres, nmove, hit), the aggregate `p2c_summary.json`,
  and the three A/B records.
- `MANIFEST-sha256.txt`: sha256 of every file in this kit.
