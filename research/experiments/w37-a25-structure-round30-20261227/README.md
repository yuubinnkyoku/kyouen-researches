# a25-structure-round30 (task-142)

Round30 exploration of the tracked a25 partial-spread trade sides P,N and the
T0/T1/T2 sides, and of every route from them to a new 100-line 2-cover of
W(3,7). Scratch only (`scratch/` is gitignored); **no tracked edits, no
commits**, no new cover found.

## Headline results

* **All 8 tracked sides are maximal partial spreads of size 25** (25 skew
  lines, 200 support points once each, **0** skew completion candidates).
  Stronger: every one of the 400 lines meets the 200-point support `S` in at
  least **2** points. Exact line-intersection spectrum `|L∩S|`:
  * type A (hint_P/N, T0_P/N, T1_P/N): `{2:75,3:150,4:50,5:50,6:25,8:50}`;
  * type B (T2_P/N): `{2:100,3:100,4:50,5:100,8:50}`.
  Exactly 50 lines lie inside `S`, namely `P∪N`; they give the **only two
  25-line resolutions** of `S`. `S` is a non-uniform 2-fold blocking set, its
  complement `T` (200 points, not 150) contains no full line. P/N are **not**
  spreads (50 lines), ovoids (50 points), hemisystems or m-ovoids; the
  supports are not m-ovoids (nonconstant line intersections).
* **P–N incidence graph:** 25+25 vertices, 200 simple edges, 8-regular both
  sides, connected, girth 4. Type A (hint/T0/T1): common-N-neighbour
  histogram of P-pairs `{0:25,1:25,2:125,3:75,4:50}`, 650 four-cycles,
  spectrum ±8 once and every other eigenvalue multiplicity 2. Type B (T2):
  `{1:50,2:150,3:50,4:50}`, 600 four-cycles, ±8 once and 12 other ± pairs
  each multiplicity 4. Neither is a generalized-quadrangle incidence graph.
* **Exact stabilizer of normalized hint P (and N): dihedral `D25` of order
  50 inside `PSp(4,7)`.** `Stab(P)=Stab(N)` because P∪N is exactly the set of
  50 full lines in the support. All 50 color-preserving graph automorphisms
  lift to unique projective symplectic similitudes (multipliers
  `{1:15,2:22,4:13}`, all squares mod7), with projective orders
  `{1:1,2:25,5:4,25:20}`. The group is transitive on P, N and all 200 support
  points (C25 regular on each side). Tracked T sides are p5-invariant (≥C5);
  T0/T1 graph Aut order50 follows from the tracked isomorphism to hint.
  T2 graph Aut enumeration was stopped on wrap (no order claimed).
* **No 2-cover contains any full side — decisive negative.** Fix a side and
  solve the exact residual load system for a 100-line 2-cover. All eight
  sides are **INFEASIBLE** in OR-Tools CP-SAT (1.5–5.1 s, ≤29,864 conflicts)
  and independently **INFEASIBLE** in SciPy/HiGHS MILP (6–23 s). Hence no
  PGSp/Sp collineation image of any side is contained in any 2-cover, known
  or unknown (transport a containing cover back).
* **P∪N cannot be extended at all** (human proof): it has load2 on S/load0
  on T, and every remaining line meets S in ≥2 points, so adding any line
  creates load≥3 on S. A 50-line set also has only 400 incidences, not the
  800 needed for a 2-cover.
* **Near-containment 24/25 is also impossible for hint sides:** CP-SAT
  INFEASIBLE in 8.93 s (hint_P omit line0) and 10.14 s (hint_N omit line7).
  D25 transitivity on each side makes every omitted-line choice equivalent,
  so any 2-cover overlaps hint_P and hint_N in at most 23 lines. Known10080
  attain 19/17; 60 s overlap maximization only confirmed 19 achievable
  (bound25), exact max UNKNOWN in [19,23].
* **Known10080 (all 10,080 re-parsed and load-2 verified):** overlap maxima
  with the eight sides are hint_P 19, hint_N 17, T0_P 18, T0_N 18, T1_P 17,
  T1_N 16, T2_P 17, T2_N 18; 0 covers contain a whole side; 0 contain P∪N.
  Union overlap ranges hint 3–22, T0 3–22, T1 4–20, T2 3–21; every known
  cover meets the union. Full histograms in `results/analysis.json`.
* Residual system is linearly consistent mod 2,3,5,7,11,13 (rank free =
  augmented =225); infeasibility is integral/binary, not a modular-linear
  obstruction. No new2cover, no membership walk needed.

## Files

| path | role |
|---|---|
| `REPORT.md` | full evidence, tables, proofs, limits, reproduction |
| `results/summary.json` | compact machine-readable verdict + invariants + statuses |
| `results/analysis.json` | full side arrays, spectra, overlap histograms, graphs |
| `results/stabilizer_hint*.json`, `results/aut_hint.json` | lifted D25 matrices, orders, orbits; 50 graph autos |
| `results/milp_crosscheck.json`, `results/cpsat_*.json`, `results/modular_span.json` | raw solver outputs |
| `core.py`, `analyze.py`, `lift_aut.py`, `cpsat_extend.py`, `crosscheck_milp.py`, `cpsat_near.py`, `opt_overlap.py`, `modcert.py`, `final_summary.py`, `t2aut.py` | scratch scripts |
| `*.log` | captured runs; `t2aut.log` empty and optional near23/overlap stopped |

Reproduce from repo root (system `python`, numpy/networkx/scipy/ortools):

```powershell
python scratch/a25-structure-round30/analyze.py
python scratch/a25-structure-round30/lift_aut.py
python scratch/a25-structure-round30/cpsat_extend.py quick 45
python scratch/a25-structure-round30/crosscheck_milp.py
python scratch/a25-structure-round30/cpsat_near.py near24 30 hint_P hint_N
python scratch/a25-structure-round30/final_summary.py
```

Limits: only the eight tracked sides and all 10,080 literal known covers are
classified; containment negatives are solver-reported (two independent
solvers, no DRAT); T0/T1/T2 stabilizers not independently lifted; no global
classification of a25 trades or nonexistence of new2covers claimed.
