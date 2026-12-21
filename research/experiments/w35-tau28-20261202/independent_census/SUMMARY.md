# W(3,5) blocking-set census via spread reduction — 2026-12-02

Directory: `research/experiments/w35-tau28-20261202/independent_census/`
Board: `research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt`
(156 points `0..155`, 156 lines, 6 points/line, 6 lines/point — the file is 0-indexed;
this was verified, not assumed). No PDFs/HTML, no git operations.

## 0. Structure verified from the board

| property | value |
|---|---|
| points / lines | 156 / 156 |
| points per line / lines per point | 6 / 6 |
| two distinct lines meet in | at most 1 point (checked on all 156·155/2 line pairs) |
| collinear point pairs | 2340 of 12090 (so **not** a 2-design; λ = 30/155 ∉ ℤ) |
| parameters | consistent with the generalised quadrangle GQ(5,5) = W(3,5): (s+1)(st+1) = 6·26 = 156 |

Consequence used throughout: a line outside the spread meets **6 distinct spread
classes, exactly one point in each**, so a non-spread line never repeats a class.

## 1. Spreads fixed

* **S0** — generic spread, exact cover from the deterministic MRV backtracking in
  `common.find_spread` (26 disjoint lines partitioning the 156 points).
* **S1** — spread forced through the 4-point line of the known W29
  `[24, 39, 77, 95, 108, 146]`, the remaining 150 points exact-covered by 25 lines
  (`run_census.spread_containing`).

W29 class profile: under **S0** = 3+2+1+…+1; under **S1** = 4+1+…+1 (by construction).
W29's line histogram is {1:145, 2:5, 3:5, 4:1} and its collinear-pair count is 26.

## 2. Results

| task | coverage | status | result |
|---|---|---|---|
| 1. control m=1 (K=27) | **3 of 156** single extras refuted: (S0,0), (S1,0), (S1,4) | **PARTIAL** | every attempted case **UNSAT** (Cadical153: 44.3 s for (S0,0), 25 s for the two S1 cases). **Zero 27-point blocking sets found.** No case produced a witness. |
| 2. control/positive m=3 (K=29), 4+1+…+1 pattern | **147 of 520** cases attempted (8 of 26 classes); 373 cases not started | **PARTIAL** | 43 attempted cases yielded ≥1 transversal; 569 (E,T) solution records; **142 distinct 29-point blocking sets**. 0 cases closed as UNSAT (all 147 hit the 150 000-node cap), so the pattern is **not** exhausted. |
| 3. decode of every found 29-set | **142 / 142 found sets decoded** | **EXHAUSTIVE over found sets** | **94 double pencils** (type A, profile {1:145,2:5,3:5,4:1}) and **48 of a second type** (type B, profile {1:150,4:6}); **0 unclassified**. ⇒ **the double pencil is NOT the only type.** |
| 4. distinct 29-set count in the m=3 pattern | 147/520 cases | **PARTIAL (lower bound)** | **142 distinct sets** found. The pattern family is finite (520 cases × finitely many transversals), but the exact count is **not determined** here. |

### Task 3 details (the decisive result)

* **Type A — double pencil, 94 sets.** Profile {1:145, 2:5, 3:5, 4:1}; 11 multi-lines;
  26 collinear pairs. There is one 4-point line; its two off-points x,y satisfy:
  the five other lines through x each carry exactly 2 points of C, the five other
  lines through y each carry exactly 3 (4+5·2+5·3 = 29).
  **W29 is of this type**: axis `[24,39,77,95,108,146]`, x = **77** (2,2,2,2,2),
  y = **146** (3,3,3,3,3).
* **Type B — sixfold 4-pencil, 48 sets.** Profile {1:150, 4:6}; 6 multi-lines; 36
  collinear pairs. There is a point **x ∉ C such that all six lines through x carry
  exactly 4 points of C** (24 points, pairwise disjoint since the 6 lines through x
  meet only in x), plus **5 isolated points** of C each of whose six lines is a
  1-line. Incidence check: 24 + 150 = 174 = 6·29. ✔
  10 distinct centres x occur among the 48 sets; each set has exactly 5 isolated points.
* **Type C — unexplained:** 0 sets. Every one of the 142 sets is A or B.

### Soundness check of the reduction on the known W29

Under S1 with E = {24, 39, 95} (three of the four W29 points in the 4-class) and
T = W29 \ E: T is a legal transversal (26 points, all 26 classes), T ∩ E = ∅, and
**0 of the 115 required non-spread lines are unhit**. So W29 is a legal solution of
the S1 sub-problem — the reduction contains the known 29-set. (The search itself
did not reach W29 within its node budgets.)

## 3. Honest status labels

* **EXHAUSTIVE:** the *decoding* of the 142 found 29-sets (all decoded, all classified).
  Also the structural facts in §0 (all line pairs checked).
* **PARTIAL:** task 1 (3/156), task 2 (147/520 cases; 0 cases closed as UNSAT),
  task 4 (142 is a lower bound).
* **WITNESS:** all 142 sets are witness sets; none is claimed exhaustive for its pattern.

## 4. What blocks full exhaustiveness (measured, not guessed)

The UNSAT side is genuinely hard for off-the-shelf engines at this size:

* pysat **Cadical153**, 156 vars / ~550 clauses, one m=1 case: **44.3 s** to UNSAT.
  156 cases ⇒ ≈1.9 h of CPU (≈28 min on 4 cores) — the reason task 1 is partial.
  (Cadical195 / Glucose4 / Minisat22 / MapleChrono were also tried; all exceeded a
  20 s-per-case budget.)
* scipy **HiGHS MILP** on the same case: 23.4 s (status 2 = infeasible).
* purpose-built **DFS with line-branching** (`transversal_dfs.py`): 2 000 001 nodes /
  184 s on (S0,0) *without* closing it.
* SAT side is cheap by comparison (a 4-class case returned 30 transversals in seconds),
  which is why the positive control and the census are the productive part.

Recommended next step for a full answer: add the m=1/m=3 sweeps with per-case CPU
budgets of ~60 s spread over ≥4 cores (≈2 h wall for task 1, ≈4 h for the 520 m=3
cases), or add symmetry breaking / the geometric automorphism group of W(3,5) to
collapse equivalent cases.

## 5. Files

| file | content |
|---|---|
| `common.py` | board parsing, structural checks, spread construction, pysat model enumeration |
| `transversal_dfs.py` | purpose-built DFS (line-branching, bitmask) for the transversal sub-problem |
| `run_census.py` | spread building (S0/S1), W29 checks, pysat sweep driver |
| `sweep_chunk.py` | budgeted chunk of the 520-case m=3 sweep |
| `control_m1.py` | budgeted m=1 control (Cadical + watchdog interrupt) |
| `decode.py` | per-set decoder (profile, multi-lines, collinear pairs, pencil scan) |
| `analyze.py` | type classification (A/B/C), W29 soundness check, final tallies |
| `results/census_29.json` | all 142 sets with type, profile, axis/centre, provenance |
| `results/census_raw.json` | raw pysat sweep records (§2 task 1/2, S0 and S1) |
| `results/control_m1.json` | m=1 control per-case statuses |
| `raw/s1_chunk*.json`, `raw/m1_chunk*.json` | raw per-chunk logs |
