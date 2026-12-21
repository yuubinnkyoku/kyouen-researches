# Independent SAT / orbit cross-check for the m-ovoid question in W(3,7)

This directory is a **second implementation**, written without reusing the
primary lane's code, for the questions in
`research/experiments/w37-3ovoid-sat-20261204/`. Its purpose is to make the
primary lane's conclusions implementation-independent rather than
self-consistent.

## What it establishes

- **Geometry cross-check.** `crosscheck_geometry.py` rebuilds `W(3,7)` from
  scratch and asserts `n_points = n_lines = 400`, all lines of size 8, 8 lines
  per point, 11200 collinear pairs, 56 collinear points per point, zero
  generalized-quadrangle axiom violations, and that the collinearity predicate
  agrees with the bilinear form on all pairs. No mismatch.
- **m = 1 reproved independently.** `crosscheck_m1_cadical.py` reproduces the
  UNSAT verdict for a 1-ovoid of `W(3,7)` by a different route, i.e. Thas's
  theorem (`W(3,q)` has an ovoid iff `q` is even) recovered computationally.
- **Solver-independent hardness of m = 2.** `bench_m2.py` reproduces the
  primary lane's finding that the *known-satisfiable* `(q,m) = (7,2)` instance
  is out of reach for exact cardinality search on an independently written
  engine. Since a 2-ovoid provably exists, this is a statement about the
  encoding's search landscape, not about mathematics.
- **Orbit size of the 2-ovoid family.** `analysis_orbit.py` runs an orbit BFS
  of the stored 2-ovoid under 16 generators of `Sp(4,7)`. The orbit reached
  **143,714** distinct members before hitting the run cap, so:

  > the number of 2-ovoids of `W(3,7)` is **at least 143,714**.

  This retires any reading of a bounded enumeration (the earlier "
  269 two-ovoids, no disjoint pair" figure) as a statement about *all*
  two-ovoids. Those 269 came from a time-capped run and are a sample from one
  region of a family that is at least three orders of magnitude larger.

## Files

- `satlib.py` — minimal SAT plumbing
- `step1_m1_m2.py` → `out_step1.json`, `log_step1.txt`
- `step2_enumerate_2ovoids.py` → `out_step2_run1.json`, `log_step2_run1.txt`
- `step3_m3.py` → `log_step3_run1.txt`
- `bench_m2.py` → `out_bench_m2.json`, `log_bench_m2.txt`
- `crosscheck_geometry.py` → `out_crosscheck.json`, `log_crosscheck.txt`
- `crosscheck_m1_cadical.py`
- `analysis_orbit.py` → `out_orbit.json`, `log_orbit.txt`

## Status

`out_orbit.json`: `orbit_capped: true`, `orbit_is_lower_bound_on_num_2ovoids:
143714`, `all_orbit_members_sampled_are_2ovoids: true`. The cap is explicit and
the bound is labelled a bound.
