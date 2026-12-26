# a17-trade-round17 — independent compact elimination of a=17 nonpartial trades (scratch only)

Task-77. Scratch-only new files under `scratch/a17-trade-round17/`; **no tracked
edits and no commits**. Geometry is the tracked canonical `quotient.geometry(7)`
ordering used by round9/round16 (`common.py` copied from round16; `ROOT` resolves
correctly when run from this scratch directory).

## Bottom line

* **Independent compact pattern CP-SAT: all 25 = 5 degree patterns x 5 R-pair
  reps are INFEASIBLE** (exact, no timeouts). Solve wall 0.155–3.038 s;
  process wall 0.335–5.062 s; 0–204 conflicts. Summary
  `output/compact_results.json`; per-case JSON `output/cpsat/*.json`.
* This is a **second, independent reduction** from the root's normalized direct
  model. Root direct CP-SAT reports 25/25 INFEASIBLE too (21 cases <=45 s;
  remaining four n4 rep26/46, n5 rep26/46 at 163.31/80.30/108.10/210.81 s,
  artifacts in `scratch/lead-r17/`). The two formulations share only the
  normalized definition; the compact one additionally assumes and enumerates
  the proved Gamma degree pattern.
* Own independent direct model `direct_normalized.py` reproduced the five
  `n2=1` cases **INFEASIBLE x5** in 0.169–0.425 s solve (0 conflicts), matching
  root (`output/direct/n1_*.json`).
* Own direct PySAT CNF cross-check (`direct_cnf.py`) pilot: `n2=1, rep(2,3)`
  **CaDiCaL153 UNSAT** in 5.471 s (45,944 vars, 181,271 clauses, 54,291
  conflicts). This encoding uses no degree/pattern reduction.
* No a=17 trade was found. Combined with tracked round9 exact partial-spread
  a17 INFEASIBLE, no a17 trade of any kind exists **computationally**;
  combined with round16, general lower bound moves computationally to
  **a>=18** (strict rigorous bound remains a>=15). Open: general a=18..23,
  partial-spread a=20..23. This is finite computation, not a hand-checkable
  proof; no DRAT proof checking was done here.

## 1. Normalisation independently re-verified

`structure17.py`/`pattern_model.py` reuse the normalisation certificate:
any nonpartial a=17 trade has `n2>=1`, so pick a double point `p0`. Its two
A-lines are ordered and its two R-lines form an unordered pair. Re-running
`scratch/a17-trade-round17/symmetry_reps.py` (copy of round16 script, H=<8
random symplectic transvections>, seed 20261226, each generator asserted to
preserve all point-line incidences) reproduced `output/symmetry_orbits.json`:
H-orbits have sizes 400 points, 400 lines, 3200 flags, 22400 ordered
intersecting line pairs (equals all 400*8*7 such pairs, hence transitive), and
five orbits of size 67200 partitioning all 400*8*7*15=336000 local
configurations `(p, ordered A-pair, unordered R-pair)`. In the fibre
`(p0=0, A-pair=(line0,line1))` the five R-pair reps are
`{2,3},{2,4},{2,6},{2,7},{4,6}` covering all 15 pairs among the remaining six
lines through p0. Thus every trade maps to `P0=P1=1`, `N_{r1}=N_{r2}=1` for one
of five reps, with no assumption on other lines. Root's direct model uses
exactly this fix; the audit of its encoding is in REPORT section 3.

## 2. Exact fixed-configuration structure (`structure17.py`)

Let `r0,r1d,s1,s2` be the Gamma degrees (number of double points on the line)
of the four fixed lines `(line0,line1,r1,r2)`.

1. For `a<=23`, round9/K3390 give `k_p<=2`. Gamma is triangle-free in a GQ:
   three pairwise-intersecting lines are concurrent, which would force
   `k_p>=3`. At a double point `p` with A-lines `u,v` and R-lines `x,y`, the
   R-neighbours of `u,v` outside `{x,y}` are disjoint (an R-line meeting both
   outside p would make a triangle), so
   `(d(u)-2)+(d(v)-2)<=a-2=15`, i.e. `r_u+r_v<=3`; dually for R.
2. Every positive Gamma degree is therefore in `{1,2}` (adjacent to a positive
   degree at most 3-1=2). In particular each fixed line has degree in `{1,2}`
   (p0 ensures positive). Gamma components are `K2` and `K_{1,2}`.
3. The 392 lines other than the four fixed lines and the four further lines
   through p0 split by the **unique** fixed line they meet outside p0 (a line
   meeting two fixed lines would form a triangle): classes `a0,a1,r1,r2` have
   49 lines each, class `none` has 196. Each candidate meets at most one fixed
   line.
4. Counting selected other A-lines meeting each fixed line at its points:
   * class a0: `r0-1`; class a1: `r1d-1`;
   * class r1: at points of r1 outside p0, `sum inc_A = sum inc_R = 7+(s1-1) =
     6+s1`; class r2: `6+s2`.
   Dually selected other R-lines:
   * class a0: `6+r0`; class a1: `6+r1d`; class r1: `s1-1`; class r2: `s2-1`.
   Both sides have the same class-none count `5-S`, where
   `S=r0+r1d+s1+s2`. Positivity forces `S<=5`; since each degree >=1,
   `S in {4,5}`.
5. Hence exactly five degree patterns occur, in order `(r0,r1d,s1,s2)`:
   A=(1,1,1,1), B=(2,1,1,1), C=(1,2,1,1), D=(1,1,2,1), E=(1,1,1,2).
   Required selected counts (each row sums to 15 other lines):
   | pattern | P a0,a1,r1,r2,none | N a0,a1,r1,r2,none |
   |---|---|---|
   | A | 0,0,7,7,1 | 7,7,0,0,1 |
   | B | 1,0,7,7,0 | 8,7,0,0,0 |
   | C | 0,1,7,7,0 | 7,8,0,0,0 |
   | D | 0,0,8,7,0 | 7,7,1,0,0 |
   | E | 0,0,7,8,0 | 7,7,0,1,0 |
   `structure17.py` asserts the 49x4+196 partition, per-pattern universes and
   point-candidate incidence statistics for every rep; stats are identical
   across reps: A has 343 points on 6+6 candidate incidences and 28 on 7+7
   (plus 28 uncovered); B/C have 343 on 3+2; D/E have 343 on 2+3; fixed-line
   points force the class counts through point equality.

## 3. Compact CP-SAT model (`pattern_model.py`)

For each of the 25 `(pattern, rep)` cases, variables only for selectable
candidates (`nP,nN` = A:294/294, B:147/98, C:147/98, D:98/147, E:98/147;
shared universes 196 or 49). Constraints:
* required selected count in every class (and total 15 each side);
* `P_l+N_l<=1` on shared candidates;
* at all 400 points, equality of A and R incidence sums (`fixed + selected`)
  and `k_p<=2`; `x_p` Bool with `x_p=1 <=> k_p=2` (`k_p>=2x_p`,
  `k_p<=1+x_p`), constants fixed where forced;
* `sum_{p in l} x_p` exact for fixed lines and equals `r0,r1d,s1,s2`;
* for every selectable line, `P_l=1 => r_l<=2` (and dually), necessary from
  step 1 above;
* optional edge inequalities `r_l+r_m<=3` enforced when adjacent selected
  same-side lines share a double point.
All are necessary; base constraints are the definition of a normalized trade,
so the model is necessary and sufficient in each pattern. No solution was
found; hence `FOUND`/`verification` did not trigger. As an implementation
sanity check, disabling edge constraints entirely (`--no-edge`) still gives
INFEASIBLE for A_23 (0.37 s, 3 conflicts), B_23 (0.08 s) and D_23 (0.07 s);
the solver is not relying on that optional encoding.

## 4. Independent direct cross-checks

* `direct_normalized.py`: own reimplementation of the normalized direct model
  (no pattern/degree assumptions): 400 P/N booleans, sizes17, disjointness,
  fixed P0=P1=N_r1=N_r2=1, kp,kn Int 0..2 equal incidence sums, zp iff kp=2,
  sum z=n2. All five n2=1 reps INFEASIBLE in 0.169–0.425 s solve.
* `direct_cnf.py`: independent PySAT CNF for the normalized direct model:
  P_l,N_l for the 392 lines not through p0; fixed lines; disjointness;
  point-wise threshold variables T1,T2 on each side, equated, with k<=2;
  direct CNF for thresholds (AMO/OR, pair-auxiliaries for >=2, triple AMO);
  PySAT CardEnc.seqcounter for sum P=sum N=15 and sum_{p!=p0} T2=n2-1.
  Cadical153 on **all five n2=1 reps: UNSAT x5**, solve 3.308–6.182 s
  (5.471/6.182/5.611/5.388/3.308 s for reps 23/24/26/27/46), each 45,944 vars,
  181,271 clauses, `output/cnf/n1_*.json`. Larger n2 were not attempted in
  CNF within this round's timebox.

## Files

* `common.py` (copy of round16 verifier/geometry), `symmetry_reps.py` (copy;
  rerun), `output/symmetry_orbits.json`.
* `explore.py` (candidate class counts), `structure17.py` (exact reduction),
  `pattern_model.py`, `run_compact_suite.py`, `output/compact_results.json`,
  `output/cpsat/*.json`.
* `direct_normalized.py`, `output/direct/n1_*.json`.
* `direct_cnf.py`, `output/cnf/*.json`.
* `output/noedge/*.json` (relaxed sanity).
* `REPORT.md`, `results_summary.json`.
