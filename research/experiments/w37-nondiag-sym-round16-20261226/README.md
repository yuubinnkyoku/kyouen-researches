# Round16 nondiagonal symplectic / PGSp orbit search (scratch)

Scratch-only, gitignored. **No tracked edits, no commits.** Reads tracked `wplane`, `symlib.py` and Y0 output read-only.

Question: does W(3,7) admit an invariant 2-cover under a non-diagonal element of Sp(4,7) or an outer element of PGSp(4,7)? Prime-order reduction leaves projective orders 5 and 7 (inner Sp) plus the two outer PGSp involution types; all are tested below. **No valid witness / no new orbit/profile found; all inner order-5/order-7 orbit models are CP-SAT INFEASIBLE and independently HiGHS INFEASIBLE.**

Files:
- `common.py`: F7 linear algebra, F7^4 companion/invariant-form conjugation into Sp(J)/GSp(J), robust projective order, orbit helpers. (Note: tracked `symlib.matrix_order_projectively` has an `nz[0]` bug for 0/1 matrices such as I+N; `common.order_projective` is used instead. Orbits use tracked `symlib.apply_matrix`/`orbit_partition`, sanity-checked on B_pseudo.)
- `construct_probe.py`, `classes_probe.json`: canonical inner projective-order-5 rep (companion of Phi_5 conjugated into Sp(J)); unipotent order-7 reps [2,1,1] transvection, [2,2] with symmetric B=I (det square) and B=diag(1,3) (det nonsquare), [4] regular (companion of (z-1)^4 conjugated into Sp(J)). Records matrices, orders, orbit partitions, fixed lines/points.
- `outer_involutions.py`, `outer_classify.py`, `outer_probe.json`, `outer_classification.json`: outer PGSp involution representatives: split `g0=diag(1,1,6,6)`, `M1=2*g0=diag(2,2,5,5)`, `M2=diag(2,5,5,2)` (explicit Sp conjugator h verified), nonsplit `M3=diag(A,A)`, `A=[[1,3],[3,6]]`, `A^2=3I`; scalar-multiple checks.
- `solve_all.py`, `cpsat_15s.json`, `cpsat_outer_20s.json`: full 400-point-equation orbit-union CP-SAT runs.
- `solve_reduced.py`, `cpsat_reduced_outer.json`: corrected one-equation-per-point-orbit reduced CP-SAT for outer involutions (evaluates load only at orbit representative; asserts each row sums to 8 incidence counts).
- `verify_highs.py`, `highs_classes.json`, `highs_outer.json`: independent SciPy/HiGHS MILP on the same orbit-union models plus fresh orbit/incidence recomputation.
- `sanity_baseline.py`, `sanity_baseline.json`: the same orbit model/solver recovers a valid B_pseudo-invariant 2-cover (Y0_type, overlapY0=23) on a feasible control.
- `sample_classes.py`, `random_products_5000.json`, `random_products_12000.json`: 17,000 random transvection products; tallies all detected projective order-5/7 elements by linear order, unipotent Jordan type and line-orbit profile.
- `analyze_models.py`: incidence-pattern statistics.
- `REPORT.md`: full findings.

Reproduce (from repo root):
```
python scratch/nondiag-sym-round16/construct_probe.py
python scratch/nondiag-sym-round16/outer_involutions.py
python scratch/nondiag-sym-round16/outer_classify.py
python scratch/nondiag-sym-round16/sanity_baseline.py
python scratch/nondiag-sym-round16/solve_all.py --time 15 --workers 8 --tag cpsat_15s
python scratch/nondiag-sym-round16/verify_highs.py --probe classes_probe.json --tag highs_classes --time 120
python scratch/nondiag-sym-round16/solve_reduced.py --probe outer_probe.json --time 150 --workers 8 --tag cpsat_reduced_outer
python scratch/nondiag-sym-round16/verify_highs.py --probe outer_probe.json --tag highs_outer --time 180
python scratch/nondiag-sym-round16/sample_classes.py --samples 5000 --min-len 2 --max-len 12 --seed 2026122601 --tag random_products_5000
python scratch/nondiag-sym-round16/sample_classes.py --samples 12000 --min-len 1 --max-len 8 --seed 2026122602 --tag random_products_12000
```
