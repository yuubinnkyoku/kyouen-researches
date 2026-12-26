# scratch/other-sym2covers-round14 (task-65)

Gitignored scratch for round14 exploration of line-side 2-covers invariant under symplectic automorphisms
other than the fixed B_pseudo family. No commits/tracked edits. See `REPORT.md` for full evidence and limits.

Quick result: **no valid witness found**. R=diag(1,-1,1,-1) (projective order2, 232 line orbits = 64 fixed +
168 pairs) remains **UNKNOWN** under bounded CP-SAT feasibility (10/45/120 s, zero solutions); L1 defect
incumbent 62 (solver bound 0, open). All 8 nontrivial diagonal projective-order3/6 partitions are
CP-SAT-reported **INFEASIBLE** in <0.5 s. Rationale/SAT CNF stats and baseline checks are in `REPORT.md`.

Key artifacts:
- `symlib.py` — W(3,7) geometry/action/orbit CP-SAT library; `enum_diagonal.py`, `diagonal_partitions.json`
- `run_diagonal.py`, `diagonal_results.json` — per-partition feasibility + 10 s L1 defect runs
- `run_R.py`, `R_status.json`, `solve_R_sat.py`, `R_cnf_stats.json` — R diagnostics (SAT interrupted, no result)
- `reconstruct_known1428.py`, `known1428_masks.json`, `check_known_sym.py`, `pseudo_baseline.py` — baseline:
  1428 known covers all B_pseudo-invariant, zero invariant under any nontrivial diagonal projective element.

Reproduce in the repo root (read-only tracked inputs; all outputs stay in this scratch dir):
`python scratch/other-sym2covers-round14/enum_diagonal.py` then `run_diagonal.py`, etc.
