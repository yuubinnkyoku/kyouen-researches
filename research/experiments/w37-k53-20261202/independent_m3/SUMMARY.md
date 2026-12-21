# 3-ovoid of W(3,7): independent spread-CSP attack (2026-12-02)

**VERDICT: NO WITNESS.** No set of 150 points meeting all 400 lines in exactly 3 points was
found. Best near-miss: **14 defective lines out of 400** (7 lines with 4 points, 7 with 2),
|S| = 150 exactly. This is a heuristic exclusion attempt, *not* a proof of non-existence.

Headline of the run: the *same* code, run with target multiplicity m = 2 and m = 4 on the same
board, **found** a 100-point 2-ovoid (47.7 s) and two 200-point 4-ovoids (46.0 s, 85.6 s),
each verified line by line against all 400 lines — but for m = 3 it never went below 14 bad
lines in 6.24 M moves over 9 independent runs. The m = 3 hardness is thus specific, not an
artefact of a broken search.

## 1. Board and machinery (verified)

Inputs (read only):
`research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt` (400 points, 400 lines,
8 points per line, 8 lines per point) and
`.../independent_q7_machinery/spread_w37.txt` (50 lines).

`python w37_m3.py verify` checks, from the raw file:

- 400 lines of 8 distinct points, every point on exactly 8 lines;
- every unordered pair of points on **exactly one** line (GQ(7,7) axiom) — checked for all
  C(400,2) = 79 800 pairs;
- the 50 spread lines are pairwise disjoint and cover all 400 points;
- each of the 350 non-spread lines meets **8 distinct spread classes**, one point each.

Board and spread are therefore consistent with W(3,7) = GQ(7,7).

## 2. Spread formulation (the CSP actually searched)

Fix the spread Σ. Every spread class is a line, so a 3-ovoid must meet each class in exactly
3 points. Conversely, a choice of one 3-subset per class that satisfies all 350 non-spread
lines is a 3-ovoid. Hence:

- **50 variables**, domain C(8,3) = **56** values each;
- **350 exact-3 constraints** (lines), each line involving exactly 8 variables;
- search space 56^50 ≈ 10^87; `sum_L (|S∩L| − 3) = 0` identically, so the cost
  F = Σ_L |dev_L| is always even and F = 0 ⇔ 3-ovoid.

Implementation `w37_m3.py`: per (class, candidate) an int8 (56 × 350) incidence block `Ci`,
so a full neighbourhood scan of one variable is one vectorised expression
`|base + Ci[i] − 3|.sum(axis=1)` (56 × 350 int16, ≈ 0.3 ms). Tabu search over the
single-variable neighbourhood (tenure tabu, aspiration-free, rare noise, iterated
perturbation of the incumbent best). ~2 100 moves/s per process.

## 3. Search budget actually spent (honest accounting)

Six processes, 16 cores, wall clock ≈ 11 min of search plus a second short wave.

| run | seed | tenure | iters | best F | histogram of line sizes |
|-----|------|--------|-------|--------|--------------------------|
| probe1 | 1 | 7–13 | 73 k (25 s) | 24 | {2:12, 3:376, 4:12} |
| sa11 | 11 | 7–13 | 1 308 096 | **14** | {2:7, 3:386, 4:7} |
| sa12 | 12 | 3–6 | 1 268 352 | **14** | {2:7, 3:386, 4:7} |
| sa13 | 13 | 20–31 | 1 221 408 | 84 | {2:42, 3:316, 4:42} |
| sa15 | 15 | 10–21 | 1 084 096 | 24 | {2:12, 3:376, 4:12} |
| sa16 | 16 | 7–13, point-fixed | 655 776 | 24 | {2:12, 3:376, 4:12} |
| sa21 | 21 | 4–9 | 158 560 | 24 | {2:12, 3:376, 4:12} |
| sa23 | 23 | 6–11 | 84 096 | **14** | {2:7, 3:386, 4:7} |
| sa25 | 25 | 5–10, point-fixed | 383 712 | **14** | {2:7, 3:386, 4:7} |

**Total 7 113 824 tabu moves over 12 independent runs** (5 long runs × 620 s and 7 short runs
× 150 s, 6 processes on 16 cores). F = 14 was reached 7 times, always with the *same* profile
{2:7, 3:386, 4:7}; F = 0 never.
**This is ~140× less than the existing attempt** recorded in `K1474` (272 seeds, 851 M steps,
also F > 0 everywhere) — so the present run is an *independent method check*, not a
budget improvement.

Long tenure is clearly harmful at this scale (sa13, tenure 20–31, stalls at 84); short tenure
(3–6) reaches F = 14 fastest (2.2 s).

## 4. Best near-misses: one rigid family (7/7 runs, identical shape)

All seven F = 14 solutions found (seeds 11, 12, 22, 23, 24, 25, 26) have *exactly* the same
combinatorial shape — it is a strict local minimum, and it is the deepest attractor reached:

- 386 of 400 lines carry exactly 3 points; 7 lines carry 4 and 7 carry 2 (the mandatory
  zero-sum pairing);
- all 14 defective lines are the 14 non-spread lines through **two points p, q of one single
  spread class** (so p, q are collinear only on the class line, and the 14 lines split 7/7
  between them);
- that class absorbs 14 of the 112 class-incidences on the bad lines; each of the other 49
  classes appears exactly twice;
- both p and q are points *omitted* from S in 6 of the 7 cases (sa12 is the mirror case: both
  are included).

Instances (the class index and hot pair differ from run to run, the pattern does not):

| file | spread class | hot pair {p,q} | p,q ∈ S ? |
|------|--------------|----------------|-----------|
| sa11 | 42 | {109, 384} | no |
| sa12 | 9 | {172, 286} | yes |
| sa22 | 28 | {142, 162} | no |
| sa23 | 10 | {17, 332} | no |
| sa24 | 27 | {34, 149} | no |
| sa25 | 9 | {58, 115} | no |
| sa26 | 21 | {28, 136} | no |

All 56 candidate replacements of the offending class were evaluated (vectorised full scan) and
none lowers F, so the defect is not repairable by one variable: the obstruction is the interaction
of one spread class with the 14 lines through its two omitted points, not a global obstruction.
The next lower profiles would be F = 8 (4 over / 4 under) and F = 2; we never reached F < 14.

## 4b. Recurring identical profile across independent seeds

Every F ∈ {14, 24} solution has the pattern "one class wrong, its two/three pinning points
carrying the whole defect":
F = 14 (7/7 defect pairs on 2 points of one class) and F = 24 (12/12 pairs, spread over the
points of 2 classes, 42 classes appearing 4 times each). No solution was found whose defects
were spread uniformly over the board, which suggests the CSP has no "diffuse" local optima —
the only way to be wrong is to be wrong about a single spread class.

## 5. ILP / LP: the LP bound is vacuous (why ILP cannot work here)

`lp_gap.py` verifies on the real board that the uniform point **y[i,c] = 1/56 is
LP-feasible** for the class/triple formulation: every line meets 8 classes, the point of the
line in a class lies in C(7,2) = 21 of that class's 56 triples, and 8 · 21/56 = 3 exactly.
Max deviation over all 350 lines is 4.4e-16, per-class mass is exactly 1, total mass 50
(⇒ |S| = 150). Hence:

- the LP relaxation value equals the target 150, i.e. **the LP gap is zero in both the point
  formulation (x_p = 3/8 uniform is feasible) and the spread formulation**. No LP bound, no
  cutting-plane from these constraints, and HiGHS' root node cannot prune anything.

`python w37_m3.py ilpspread 600` (HiGHS via `scipy.optimize.milp`, 2 800 binaries, 400
equalities, 600 s) returned **HiGHS status 13 = time limit reached, primal_status None, no
incumbent, no bound** — consistent with the zero LP gap plus perfect symmetry. The
formulation is therefore useless as an exclusion tool at this scale; we report it as a
negative methodological result rather than as evidence.

## 6. Calibration of the search (what a NO-WITNESS is worth here) — the decisive part

The same code, same board, same generic parameters, with the target multiplicity m as a
parameter (`M_OVOID` env var), was run on m = 2 and m = 4. Both **provably exist** at q = 7
(BLP: m-ovoids of W(3,q) for all even m; and m = (q+1)/2 = 4 is the hemisystem case):

| m | budget | best F | F = 0 reached? | independent check |
|---|--------|--------|-----------------|-------------------|
| 2 | 20 s | 48 | no | — |
| 4 | 20 s | 70 | no | — |
| **2** | 150 s (seed 31) | 26 | no | — |
| **2** | 150 s (seed 32) | **0 (47.7 s)** | **YES** | `m2_32.json`: |S| = 100, **{2: 400}** |
| **4** | 150 s (seed 41) | **0 (46.0 s)** | **YES** | `m4_41.json`: |S| = 200, **{4: 400}** |
| **4** | 150 s (seed 42) | **0 (85.6 s)** | **YES** | `m4_42.json`: |S| = 200, **{4: 400}** |

So this exact search **does** find 2-ovoids and 4-ovoids of W(3,7) in under 90 s from a random
start, verifying that the machinery, the spread decomposition, the cost function and the
acceptance rule are all sound. It nonetheless never came near F = 0 for m = 3 in 6.24 M moves,
stalling at the same F = 14 attractor family. That asymmetry (2 and 4 trivial, 3 unreachable)
is the actual content of this run, and it is consistent with the BLP conjecture.

Caveat that must travel with this: a heuristic cannot exclude a 3-ovoid. If a 3-ovoid exists
it is evidently far rarer (relative to the 56^50 space) than the 2- and 4-ovoids, and a
millions-of-moves tabu search has no completeness guarantee. This is a NO-WITNESS, not a
proof, and it does not supersede `K1474` (which spent ≈140× more steps and also found none).

## 7. Status of m-ovoids of W(3,7) (what is settled)

| m | status at q = 7 | reason |
|---|------------------|--------|
| 0 | yes (empty set) | trivial |
| 1 | yes | ovoids of W(3,q) exist for all q (classical) |
| 2 | yes | BLP: all even m |
| **3** | **OPEN** | this target; BLP Q9.1; no construction, no exclusion |
| 4 | yes | BLP even m; also the (q+1)/2 = 4-ovoid ("hemisystem") construction of BLP |
| **5** | **OPEN, equivalent to m = 3** | complement of a 3-ovoid is a 5-ovoid since q+1 = 8 |
| 6 | yes | BLP even m (also complement of a 2-ovoid) |
| 7 | yes | complement of the 50-point ovoid (350 points) |
| 8 | yes (all 400 points) | trivial |

**Largest m-ovoid known at q = 7:** m = 7, i.e. 350 points (complement of an ovoid); the
largest one produced by the BLP even-m construction is m = 6 (300 points). Only **m = 3 and
m = 5 remain open**, and they are a complement pair. Finding either would refute BLP's
conjecture that no 3-ovoid exists for q > 5 (their Q9.1, Combinatorica 29 (2009)).

## 8. Files

- `w37_m3.py` — board/spread loader, hard invariant checks, CSP builder, tabu search,
  ILP modes, independent witness checker (`check <file>`). `M_OVOID` selects m.
- `analyze.py` — recomputes the full line histogram and the defect structure from the raw
  board only (independent of the CSP machinery).
- `lp_gap.py` — proves/verifies the zero LP gap numerically.
- `sa*.json`, `m2_*.json`, `m4_*.json` — point sets (full witness candidates) with histograms.
- `log_*.txt` — raw run logs.

Reproduce: `python w37_m3.py verify`, then
`python w37_m3.py sa 11 620 nofix0 sa11 7 13`, then `python analyze.py sa11.json`.
