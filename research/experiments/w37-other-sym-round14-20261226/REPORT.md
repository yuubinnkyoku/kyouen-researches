# Round14 other-symplectic invariant 2-covers — REPORT (task-65)

Scratch-only study (`scratch/other-sym2covers-round14`, gitignored). **No commits, no tracked edits.**
Question: does W(3,7) have a valid line-side m=2 cover (100 isotropic lines, every point on exactly 2)
invariant under a symplectic automorphism outside the fixed B_pseudo-involution family?

## Verdict

**No valid witness found. No new orbit/profile claimed.**
- **Split diagonal involution R = diag(1,-1,1,-1): UNKNOWN (timeout), not proven infeasible.**
  CP-SAT exact feasibility returned UNKNOWN/0 solutions in every bounded run; best L1 defect incumbent 62
  (10 s, solver lower bound 0). A SAT encoding was built (22,712 vars / 77,772 clauses) but was interrupted
  before any SAT/UNSAT answer. R remains the only unresolved diagonal class.
- **All 8 nontrivial diagonal elements of projective order 3 or 6 (4+4 distinct line-orbit partitions):
  CP-SAT-reported INFEASIBLE, each solved/proved in <0.5 s** (0 solutions). Thus no invariant 2-cover exists
  for these 8 diagonal partitions (solver-reported; no independent DRAT proof emitted).
- **Identity** projective element (D(1,1), D(6,6)) is the trivial partition into 400 singletons; omitted from
  solving (it imposes no constraint).

## Geometry and symplectic checks

`symlib.py` uses tracked `wplane.build(7)` read-only; points are canonical vectors, `iso_lines` indexed 0..399,
J pairs (0,2),(1,3). Every tested matrix M was checked by exact integer arithmetic
`M^T J M == J (mod 7)`. Line action derived from images of two points per line via `pair_to_line`, asserted
a bijection and incidence-preserving. A 2-cover is verified from raw geometry: 100 distinct lines and point
loads `{2: 400}`. Exact skew profile = common-neighbor histogram on the 100-line nonadjacency graph
(known labels: H_A `{0:2356,1:1664,2:456,3:72,4:2}`, H_B `{0:2296,1:1744,2:476,3:32,4:2}`,
Y0_type `{0:2422,1:1592,2:416,3:104,4:16}`).

## Diagonal symplectic enumeration (`enum_diagonal.py`, `diagonal_partitions.json`)

All D(a,b)=diag(a,b,a^-1,b^-1), a,b in F7* (36 matrices; all symplectic since a*a^-1=b*b^-1=1).
18 projectively distinct matrices; they induce **10 distinct line-orbit partitions** (9 nontrivial):

| id | proj. order | params (a,b) | line orbits | orbit sizes | exact feasibility (CP-SAT) | L1 defect best / bound (10 s, incumbent / solver bound) |
|---:|---:|---|---:|---|---|---|
| 1 | 2 | (1,6),(6,1) = R | 232 | `{1:64, 2:168}` | **UNKNOWN**, 0 sols (10 s; also 45 s, 120 s) | **62 / 0** (10 s, not optimal) |
| 2 | 3 | (2,2),(3,3),(4,4),(5,5) | 140 | `{1:10, 3:130}` | **INFEASIBLE** (0.44 s) | 24 / 3 |
| 3 | 3 | (2,4),(3,5),(4,2),(5,3) | 140 | `{1:10, 3:130}` | **INFEASIBLE** (0.25 s) | 24 / 3 |
| 4 | 3 | (1,2),(1,4),(6,3),(6,5) | 144 | `{1:16, 3:128}` | **INFEASIBLE** (0.004 s) | 80 / 8 |
| 5 | 3 | (2,1),(3,6),(4,1),(5,6) | 144 | `{1:16, 3:128}` | **INFEASIBLE** (0.007 s) | 78 / 9 |
| 6 | 6 | (2,3),(3,2),(4,5),(5,4) | 82 | `{1:4, 2:3, 3:20, 6:55}` | **INFEASIBLE** (0.021 s) | 48 / 1 |
| 7 | 6 | (2,5),(3,4),(4,3),(5,2) | 82 | `{1:4, 2:3, 3:20, 6:55}` | **INFEASIBLE** (0.015 s) | 24 / 1 |
| 8 | 6 | (1,3),(1,5),(6,2),(6,4) | 88 | `{1:16, 3:16, 6:56}` | **INFEASIBLE** (0.002 s) | 24 / 8 |
| 9 | 6 | (2,6),(3,1),(4,6),(5,1) | 88 | `{1:16, 3:16, 6:56}` | **INFEASIBLE** (0.004 s) | 24 / 9 |

No diagonal element of projective order 4 exists (needed scalar sqrt(-1), and -1 is a nonsquare mod 7).
Order-6 partitions refine the order-3 partitions (g -> g^2); exact infeasibility at order6 is consistent.

CP-SAT model for each partition: one Bool per line orbit o, `sum_o |o| x_o = 100`, and for each of 400 points
`sum_o A[o,p] x_o = 2`; A[o,p]=number of lines of orbit o through p. `solve_orbits_cpsat` in `symlib.py`.
Defect model: same without hard load equations, minimize `sum_p |load_p - 2|` (L1). Incumbent/bounds from
`solver.ObjectiveValue()`/`BestObjectiveBound()` in `diagonal_results.json`; they are solver figures, not
independently audited, and the upper bounds are not valid covers. All runs 8 workers, OR-Tools 9.15.
Times are solver elapsed; `diagonal_results.json` has full statuses, orbit lists and objective figures.

## R = diag(1,-1,1,-1) details (`R_status.json`, `run_R.py`)

- Verified symplectic; linear order 2, projective order 2 (non-scalar). **Not projectively conjugate to
  B_pseudo**, as witnessed by different invariant-line/point-fixed structure.
- Line action: **232 orbits = 64 fixed lines + 168 pairs**; point action fixes **16 points**.
  (Fixed lines are exactly the 64 lines joining a point of the + eigenspace PG(E+) to a point of the
  - eigenspace PG(E-); every fixed point of R lies only on fixed lines.)
- Exact feasibility runs: 10 s -> UNKNOWN 0 sols (10.34 s elapsed); 45 s seed 20261226 -> UNKNOWN 0 sols,
  332,926 conflicts / 978,064 branches; 120 s seed 20261227 -> UNKNOWN 0 sols, 1,399 branches (run
  concurrently with other CPU-heavy jobs). **No R-invariant cover was found; UNKNOWN is not a negative proof.**
- Defect minimisation 10 s: FEASIBLE incumbent **L1 = 62**, solver lower bound 0, optimality gap open.
- SAT attempt `solve_R_sat.py`: point equations are exactly-2 cardinality constraints over 8 or 9 orbit
  literals (supports verified coefficients all 0/1), plus `F=16` singleton and `T=42` pair-orbit global
  cardinalities. PySAT totalizer CNF: **22,712 variables, 77,772 clauses** (`R_cnf_stats.json`). The
  Cadical195 run (planned 45 s interrupt per solver, possibly slowed by CPU contention) was killed during
  wrap-up without returning any SAT/UNSAT line; no SAT conclusion.

## B_pseudo baseline and known1428 (`pseudo_baseline.py`, `check_known_sym.py`)

- B_pseudo matrix from round12: linear order 4 (B^2=6I=-I), projective order 2. Line action:
  **204 orbits = 8 fixed lines + 196 pairs**; point action fixes **0 points**. This is structurally different
  from R (232 orbits, 64 fixed lines, 16 fixed points), consistent with R representing the split involution
  class rather than the nonsplit/pseudo class.
- Reconstructed tracked 1428-solution B_pseudo family (`reconstruct_known1428.py`, self-contained copy of
  round12 logic reading tracked inputs read-only): 1428 distinct valid 2-covers, loads `{2:400}`, profiles
  H_A 586 / H_B 428 / Y0_type 414 (matches K3316). **All 1428 are invariant under B_pseudo.**
- **Zero of the 1428 fixed known covers are invariant under any of the 9 nontrivial diagonal projective
  elements** (including R and all order3/order6 partitions). Hence if an R-invariant cover exists, it is not
  in this fixed 1428 slice; it could still be elsewhere in the Sp transport orbit and would need orbit-
  membership testing. No R-invariant cover was obtained to test.

## What was and was not covered / reproducible commands

Files: `symlib.py` (geometry, actions, orbit CP-SAT), `enum_diagonal.py`, `diagonal_partitions.json`,
`run_diagonal.py`, `diagonal_results.json`, `run_R.py`, `R_status.json`, `solve_R_sat.py`, `R_cnf_stats.json`,
`reconstruct_known1428.py`, `known1428_masks.json`, `check_known_sym.py`, `pseudo_baseline.py`.

```
python scratch/other-sym2covers-round14/enum_diagonal.py
python scratch/other-sym2covers-round14/run_diagonal.py
python scratch/other-sym2covers-round14/reconstruct_known1428.py
python scratch/other-sym2covers-round14/check_known_sym.py
python scratch/other-sym2covers-round14/pseudo_baseline.py
```

Limits: diagonal (split maximal-torus) elements only, plus B_pseudo baseline. Non-diagonal semisimple classes
(e.g. nonsplit tori/order4 outside pseudo, mixed order8/..), unipotent classes (order7 transvections etc.),
and larger noncyclic subgroups were not searched here. Order3/order6 infeasibility is solver-reported exact
status, not accompanied by an independently checked proof. R is unresolved. Timebox reached; no long solver
left running from this task.
