# W(3,5) 28-point blocking set --- complete C search (pair-major + orbit reduction)

**Status: EXHAUSTIVE (negative). No 28-point blocking set exists in W(3,5)=GQ(5,5);
since a 29-point blocking set exists, tau(W(3,5)) = 29.**

The decisive run does **not** use the E <= 18 collinear-pair filter, so the verdict does
not depend on that filter. Its only external input is the pair-orbit reduction
(7 orbits), which was re-computed independently in this directory (see below).

Machine: AMD Ryzen 7 5800HS, 16 logical CPUs; compilers present: gcc 15.2.0 (used,
`-O3 -march=native`), clang 22.1.8, MSVC cl. The search is written in C.

## Reduction

Board = 156 points / 156 lines / 6 per line, srg(156,30,4,6). Fix the greedy spread
of 26 pairwise disjoint lines (line indices
`0 7 14 21 28 35 58 62 66 75 79 83 87 91 100 104 108 112 116 125 129 133 137 141 150 154`).

For `C = T u {e1,e2}` with `|C| = 28`:

* C meets all 26 spread lines, `sum_L (c_L - 1) = 2`, so `T` is a transversal
  (one point per class) and `e1,e2` are the two remaining points;
* `T(class(e1)) != e1` and `T(class(e2)) != e2` (the extras are **not** transversal
  points --- forcing them into T would search for 26-point ovoids instead);
* every non-spread line not met by `{e1,e2}` must be met by `T`.

Conversely, any transversal `T` (avoiding `e1,e2`) that meets all those lines gives a
28-point blocking set, because each unassigned class can always be filled (at least 4
admissible points remain), and the spread lines are then met by construction.

**Pair-major search.** Fix an unordered pair `{e1,e2}`. The required lines are the
non-spread lines not covered by the pair (120, or 121 if the pair is collinear on a
non-spread line). A complete DFS assigns classes through these lines with
MRV-on-lines: branch on a required line with the fewest still-unassigned classes, over
its 6 points. The 12090 unordered pairs fall into **7 orbits** under a 12-element
subgroup of the spread stabiliser, so 7 solves decide the question.

## Pruning rules and why each is sound

1. **Dead required line (the main prune).** When the last class of a required line is
   assigned to a point not on that line, no future point can ever meet it: the only
   remaining points would be the two extras, which are already fixed and do not meet it.
   Immediate backtrack. (This is the "no <=10 allowance" prune: it exists only because
   `e1,e2` are fixed.)
2. **MRV-on-lines branching.** Any completion must meet the chosen required line by one
   of its points; a class already assigned to a different point can no longer meet it,
   so branching over the 6 points (skipping already-assigned classes and the two extras)
   covers every extension. One point per class is enforced by construction.
3. **E <= 18 budget (cross-check run only).** `curE` counts collinear pairs among the
   assigned transversal points, pairs from them to `e1,e2`, and `[e1 collinear e2]`;
   it is a lower bound for `E(C)` and is pruned above 18. Only used in the
   `useE=1` run; the decisive `useE=0` run has no E filter.
4. **Spread lines** are met by the transversal by construction, so only non-spread
   lines are tracked.

Completeness of the orbit sweep: every 28-set C has 26 classes, hence class sizes
(3,1,...,1) or (2,2,1,...,1); picking any two points of C from different classes leaves
a transversal `T = C \ {e1,e2}`, and such a pair belongs to one of the 7 orbits. The
stabiliser elements are automorphisms fixing the spread setwise, so they permute the
classes, map non-spread lines to non-spread lines, and preserve collinearity; the CSP
(and the E <= 18 filter) for a pair is isomorphic to that of its representative.

## Results (decisive run, no E filter)

| pair (orbit rep) | required lines | nodes | wall ms | status |
|---|---|---|---|---|
| {0,1} | 120 | 8,718,806 | 6753 | UNSAT |
| {0,6} | 120 | 7,552,960 | 5782 | UNSAT |
| {0,7} | 120 | 7,951,763 | 5987 | UNSAT |
| {0,9} | 120 | 10,111,089 | 7587 | UNSAT |
| {0,31} | 121 | 7,975,163 | 5806 | UNSAT |
| {0,36} | 120 | 9,145,808 | 6672 | UNSAT |
| {0,51} | 120 | 9,469,354 | 6901 | UNSAT |
| **total** | | **60,924,943** | **45,488** | **all UNSAT** |

Cross-check with the E <= 18 budget (`useE=1`): all 7 orbits UNSAT, 50,906,695 nodes total
(per-orbit counts in `result.json` / `pair_e1_*.txt`). Consistent with the decisive run.

**Orbit reduction verified here:** `pair_orbits_check.py` (copy of the experiment's
`pair_orbits.py`, only paths changed) was re-run in this directory. It found 12
spread-fixing transvections and exactly 7 pair orbits with sizes
78+156+156+1950+1950+3900+3900 = 12090 = C(156,2), representatives
{0,1}, {0,6}, {0,7}, {0,9}, {0,31}, {0,36}, {0,51} --- identical to
`../pair_orbits.json`. Output: `pair_orbits_check.json`, `orbit_check.log`.

## Controls

* **Positive control (search must be able to say SAT).** Same solver, pair {57,90}
  fixed, but the 15 lines covered by the third point 99 excluded from the
  requirements. It found a transversal covering the remaining 115 lines in 2,398,581
  nodes and the resulting **29-point set**
  `8 31 80 97 106 152 137 100 91 14 145 124 84 34 63 136 21 76 75 139 133 130 27 77 29 30 57 90 99`
  was directly verified: all 156 lines met, E = 26, histogram {1:145,2:5,3:5,4:1} ---
  the same profile as the known W29. This validates the MRV covering search, the
  transversal extension, and the verifier.
* **Known W29 verified independently** from the board: blocking, E = 26,
  histogram {1:145,2:5,3:5,4:1}; under the fixed spread it decomposes as
  T u {57,90,99} with E_T = 22, 15 uncovered non-spread lines, and the cover search
  recovers the extras (`w29_verify.txt`).
* Control with the plain pair {57,90} (no free third point) is UNSAT, as required.

## Not done / honest caveats

* The 27-point target control was not re-run in the pair-major form; "no 27-point
  blocking set" is taken from the task's exact MIP result. The decisive search does not
  rely on it: it decides the 28-point question directly, and the 29-point existence is
  verified directly.
* The 29-point question was not searched from scratch; a 29-set was constructed and
  verified by the positive control, and the known W29 was verified.
* A superseded class-order DFS is kept as `w35_dfs.c`: classes 0..25 in order, prune
  `E_T <= 16` and at most 10 complete-uncovered non-spread lines. Branch 0 was capped at
  2e8 nodes after 16.5 s (`cal_b0.txt`); the complete tree is far larger, which is why
  the pair-major formulation (fixed pair => dead-line prune with zero allowance) was
  used for the decisive run. Its partial histogram is in `cal_b0.txt`/`result.json`;
  it is **not** used for the verdict.
* The verdict is exhaustive over all 12090 unordered pairs only through the orbit
  reduction; if that reduction were wrong the sweep would be incomplete. It was
  re-computed here and matches the parent artifact exactly.

## Files

* `w35_pair.c` --- decisive pair-major C search (MRV on lines; optional E budget;
  positive-control mode via a 6th argument).
* `w35_dfs.c` --- superseded class-order C search (kept for completeness).
* `run.log` --- consolidated log of every run.
* `result.json` --- machine-readable result (per-orbit nodes, verdict, controls).
* `pair_e0_*.txt`, `pair_e1_*.txt` --- per-orbit logs (no E / E <= 18).
* `poscontrol_57_90_free99.txt`, `w29_verify.txt`, `pc29_verify.txt` --- controls.
* `pair_orbits_check.py`, `pair_orbits_check.json`, `orbit_check.log` --- independent
  orbit-reduction recomputation.
* Compiled executables were deleted; sources only.
