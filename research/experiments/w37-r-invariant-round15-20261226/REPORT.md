# Round15 dedicated R-invariant 2-cover solve — REPORT (task-67)

Scratch-only (`scratch/r-invariant-round15`, gitignored). **No commits, no tracked edits.**
Question: does W(3,7) have a 100-line line-side 2-cover (every point on exactly 2) invariant under the split involution **R = diag(1,-1,1,-1) = diag(1,6,1,6) mod 7**, outside the known `B_pseudo`-invariant 1428 family?

## Verdict

**No R-invariant 2-cover exists (solver-reported INFEASIBLE by two independent solvers on an exact, audited reduced model).** No valid witness was found; no new orbit/profile is claimed.

| solver | model | result | wall time | search evidence |
|---|---|---|---:|---|
| OR-Tools CP-SAT 9.15.6755, 16 workers, seed 20261226 | reduced 232 Bool / 208 linear eq + 3 WLOG fixed edges | **INFEASIBLE** | **122.59 s** (limit 600) | 7,467 conflicts, 1,979,060 branches, 6 shared-tree workers; `cpsat_reduced_sym.json` |
| SciPy 1.18 / HiGHS 1.12.0 MILP, 600 s limit | same reduced model, same 3 fixed edges | **Infeasible** (scipy status 2; HiGHS status 8) | **251.73 s** | complete B&B tree **100.00%**, 27,145 nodes, 1,144,784 LP iterations; `highs_reduced_sym.json` |
| OR-Tools CP-SAT, 12 workers, seed 20261227 | reduced model **without** manual fixed edges | see `cpsat_reduced_nosym.json` / below | | unbroken confirmation run |
| PySAT direct CNF (CaDiCaL195, Glucose42, Minisat22) | exactly-2-of-8 constraints, 13,312/13,315 clauses | no SAT answer obtained in shared budget | interrupted | direct CNF results below; proof-logging run `sat_proof_sym.*` |

The tracked round14 result had R at UNKNOWN after 10/45/120 s CP-SAT with 0 solutions and defect incumbent 62. The present result resolves R negatively at the orbit-model level. This is solver-reported infeasibility (CP-SAT has no DRAT export; HiGHS completed its B&B tree). It is not claimed as an independently proof-checked DRAT certificate unless the proof-producing CaDiCaL run completes.

## 1. Exact structural reduction (the main mathematical gain)

Tracked geometry facts re-derived and asserted in `prep_reduced.py` / `verify_reduction.py` (using tracked `symlib.py` read-only; W(3,7) has 400 points, 400 isotropic lines, each line has 8 points, each point on 8 lines):

- R is symplectic; projective/linear order 2. Point action: **16 fixed points** (8 in PG(E+) and 8 in PG(E-), E± the ±1 eigenspaces, each a hyperbolic plane over F7), **192 non-fixed point pairs**.
- Line action: **64 fixed lines + 168 size-2 orbits**. The fixed lines are exactly the spans of one fixed point from E+ and one from E-; they form **K_{8,8}** on the 16 fixed points (each fixed point on 8 fixed lines, every E+-E- pair joined by exactly one fixed line).
- Every line through a fixed point is fixed, so selected size-2 line orbits touch **no fixed points**. A non-fixed line contains 8 non-fixed points from 8 distinct R-pairs; its paired line contains the R-images, so each selected pair-orbit hits 8 non-fixed point-pairs, contributing load 1 to both points of each.
- Each fixed line contains 2 fixed points and 6 non-fixed points = **3 point-pairs**; every non-fixed point lies on a unique fixed line `span(p,Rp)`, hence lies on 7 non-fixed lines (=7 pair-orbits). Thus M (192 point-pairs × 168 pair-orbits) has row sums 7, column sums 8; B (192 × 64 fixed lines) has row sums 1, column sums 3; D (16 × 64) has row sums 8, column sums 2.

Let `y_l ∈ {0,1}` select fixed line l, `x_o ∈ {0,1}` select non-fixed line-pair orbit o. Load equations:

- At each fixed point v: `sum_{l ∋ v} y_l = 2` (pair-orbits do not pass through v). Hence the selected fixed lines form a **2-regular spanning subgraph (2-factor) of K_{8,8}**, so exactly **16 fixed lines** are selected (a union of even cycles covering all 16 vertices).
- Total lines: `16 + 2*|x| = 100` ⇒ **|x| = 42**.
- At each of the 192 non-fixed point pairs i: `(M x)_i + (B y)_i = 2`. Row i has **7 x-literals and exactly 1 y-literal**, so it is an **exactly-2-of-8** constraint. The 16 fixed-point equations are also exactly-2-of-8 over y.
- Summing the 16 fixed equations gives `sum y = 16`; summing the 192 non-fixed equations gives `8 sum x + 3 sum y = 384`, hence `sum x = 42` (both cardinalities are implied, not extra assumptions).

So R-invariant 2-cover feasibility is **exactly** the system: 232 Boolean orbit variables, 208 equations, every equation exactly 2 of its 8 variables. `verify_reduction.py` independently compares all 400 original point equations from tracked `orbit_point_loads` against the reduced rows: **400/400 matched**, all original coefficients are 0/1, total **208 exactly-2-of-8** equations (`verify_reduction.json`). This removes the duplicate point equations (p and Rp are identical) and exposes the 2-factor structure not visible to a generic 400-equation solver.

## 2. Sound symmetry breaking used in the two main proofs

R's centralizer in Sp(4,7) is `Sp(E+) × Sp(E-) ≅ SL(2,7) × SL(2,7)` (order 336²), acting projectively on the 16 fixed points as `PGL(2,7) × PGL(2,7)`, independently on the two 8-point sides of K_{8,8}. `PGL(2,7)` is sharply 3-transitive on 8 points (order 8·7·6=336). Any (x,y) solution is mapped to another by this centralizer. Normalize its 2-factor F:

1. Let u0 (side U) have its two F-neighbours mapped by the 2-transitive right action to the chosen v0,v1.
2. The second F-neighbour of v0 (besides u0) is mapped by the stabilizer of u0 in the left action (transitive on the other 7 points) to the chosen u1.

Thus WLOG F contains the three path edges `(u0,v0),(u0,v1),(u1,v0)`; with tracked fixed-line ordering these are y-indices **[0, 1, 8]** (`verify_reduction.json` records u0=0,v0=1,v1=9,u1=2). The normalization is consistent: a Hamiltonian 2-factor containing these edges is exhibited explicitly (16-edge cycle), so the symmetry-broken instance is non-vacuous and a solution of it would be a genuine R-invariant 2-cover by inverse centralizer transport. Both CP-SAT (sym) and HiGHS used exactly these three units.

## 3. Solver runs and artifacts

- **CP-SAT reduced, symmetry-broken**: `python scratch/r-invariant-round15/run_cpsat_reduced.py --time 600 --workers 16 --seed 20261226 --tag cpsat_reduced_sym` → `INFEASIBLE`, elapsed 122.592 s, wall 122.528 s, conflicts 7,467, branches 1,979,060 (`cpsat_reduced_sym.json`). Presolve reduced the model to 211 vars / 209 constraints before search.
- **HiGHS MILP**: `python scratch/r-invariant-round15/run_highs.py --time 600 --tag highs_reduced_sym` → scipy `status=2`, message `The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)`, elapsed 251.725 s, HiGHS timing 251.69 s, 27,145 nodes, tree explored 100.00%, 1,144,784 LP iterations (`highs_reduced_sym.json`). No incumbent was ever found. The 600 s limit was not reached.
- **Unbroken CP-SAT confirmation run**: `python scratch/r-invariant-round15/run_cpsat_reduced.py --time 600 --workers 12 --seed 20261227 --no-break --tag cpsat_reduced_nosym` → **UNKNOWN (timeout) at 600.97 s, 0 conflicts reported / 1,880 branches** (`cpsat_reduced_nosym.json`). It did **not** independently re-prove infeasibility; without the three sound WLOG units the search did not close in 600 s under shared CPU load. Thus reliance on the symmetry-breaking soundness proof above is explicit and necessary for the negative conclusion.
- **Direct SAT CNF** (`sat_direct.py`): each exactly-2-of-8 equation encoded without auxiliaries as 56 ternary at-most-2 clauses + 8 seven-literal at-least-2 clauses (64 clauses/equation; total 13,312; +3 unit clauses with symmetry break → 13,315). CaDiCaL195, Glucose42, Minisat22 were run concurrently on the symmetry-broken/unbroken CNFs; none returned SAT/UNSAT before being interrupted to free CPU for the confirmation/proof runs, so **no SAT conclusion is claimed from them**. A proof-logging CaDiCaL195 run (`sat_proof.py`, `with_proof=True`, 900 s limit) was launched for an independently checkable DRUP proof, but under heavy concurrent CPU load it had not reached UNSAT and was stopped during wrap-up; **no proof was produced**. Also note: an early draft of `sat_direct.py` accidentally used pairwise at-most-2 clauses (which encode at-most-1) and returned a spurious 0.02 s UNSAT; this was caught immediately, corrected to triple clauses (56 per equation), and all invalid result JSONs were deleted. No SAT result is claimed.
- **Necessary 2-factor-only modular constraints** (`analyze_linear.py`, `y_only.py`): M has rank 96 over GF(2) (left-null dim 96) and rank 114 over GF(p) for p=3,5,7,11,13 (left-null dim 78). For any w in the left nullspace of M, `(w^T B)y = 2 sum(w) mod p` is necessary. Solving only the 64-variable y 2-factor problem with all unique mod-2 and mod-3 conditions gave a feasible y at 0.11 s (`y_only_p23.json`), so the infeasibility is not a simple mod-2/mod-3 parity obstruction of the fixed-line part; integrality/coupling with x is essential. `analyze_linear.py` completed modular ranks; its final SymPy rational-nullspace stage was stopped as unnecessary (no rational rank is claimed).

## 4. What this means / limits

- R is now **negative at the orbit-model level** (two independent solver statuses). Since tracked round14 already reported order-3/order-6 diagonal projective classes INFEASIBLE and the identity is trivial, **all nontrivial diagonal classes of Sp(4,7) are now negative** (solver-reported; none with a DRAT proof here). The known `B_pseudo`-invariant 1428 family and H_A/H_B/Y0_type profiles are untouched; R-invariance lies outside them.
- No valid R-invariant cover/witness exists to profile; the earlier defect incumbent 62 was only a heuristic non-cover and is consistent with exact infeasibility.
- **Not covered here** (optional task part skipped because R absorbed the timebox and CPU was heavily shared with other round15 portfolios): non-diagonal semisimple conjugacy classes (irreducible characteristic polynomials, orders e.g. 8/10/12/16/48), unipotent/noncyclic subgroups. Those remain open; no claim is made about them.
- Cores were shared with other round15 jobs; both main solver runs still completed within their own 600 s limits. Artifacts total well under 150 MB; scratch only, nothing tracked modified.

## Reproduce

```
python scratch/r-invariant-round15/prep_reduced.py
python scratch/r-invariant-round15/verify_reduction.py
python scratch/r-invariant-round15/y_only.py --primes 2,3 --time 90 --workers 8 --tag y_only_p23
python scratch/r-invariant-round15/analyze_linear.py        # modular ranks (stop SymPy stage if unwanted)
python scratch/r-invariant-round15/run_cpsat_reduced.py --time 600 --workers 16 --seed 20261226 --tag cpsat_reduced_sym
python scratch/r-invariant-round15/run_cpsat_reduced.py --time 600 --workers 12 --seed 20261227 --no-break --tag cpsat_reduced_nosym
python scratch/r-invariant-round15/run_highs.py --time 600 --tag highs_reduced_sym
python scratch/r-invariant-round15/sat_proof.py --time 900 --tag sat_proof_sym
```
