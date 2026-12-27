# a28-subtrade-round30 (task-144)

Exact test for nonempty proper subtrades inside the tracked a=28 non-partial
trade `research/experiments/w37-trades25-20261226/output/a28_trade.json`.
Read-only tracked inputs; all outputs are new files in this gitignored scratch
directory. No commits or tracked edits.

## Result

**No nonempty proper subtrade exists at any size.** The only subset pairs
\(A'\subseteq A,R'\subseteq R\) with equal 400-point incidence vectors are
\(k=0\) (empty) and \(k=28\) (the whole trade). In particular all requested
\(k=1,\ldots,14\) are impossible, as are \(k=15,\ldots,27\).

Three independent exact checks agree:

| backend | k=1..14 | controls k=0,k=28 | extension k=15..27 |
|---|---|---|---|
| OR-Tools CP-SAT 9.15 (56 BoolVars, 400 equality rows, explicit sum=k) | all INFEASIBLE, 0.0147 s total, 0 branches/0 conflicts | both OPTIMAL, verified | all INFEASIBLE |
| PySAT CaDiCaL 1.95 (direct CNF + totalizer cardinality) | all UNSAT, 0.0688 s total | both SAT, sizes 0/28 | all UNSAT |
| SciPy 1.18 / HiGHS MILP (56 binaries, 402 equality rows) | all INFEASIBLE, 0.1048 s total | both OPTIMAL, integral incidence verified | all INFEASIBLE |

There were no UNKNOWN/timeout/limit statuses.

### Elementary certificate (stronger than the solver checks)

The full trade has 192 points of incidence `(1,1)`. Each such point \(p\) lies
on a unique A-line \(a(p)\) and unique R-line \(r(p)\), so any subtrade
satisfies \(x_{a(p)}=y_{r(p)}\). The resulting bipartite equality graph on the
56 line variables has 192 edges, degree histogram `{6:8, 7:48}`, and is
connected: BFS from `A[0]` reaches 56/56 vertices with a 55-edge spanning
tree. Hence all 56 subset bits are equal, leaving only the empty and full
subsets. The complete spanning tree with a point witness for every edge is
in `results/connectivity_certificate.json` and `REPORT.md`.

This proves conformal indecomposability of this explicit a=28 trade. It does
not assert anything about other a=28 trades or a global minimum-trade bound,
and it does not conflict with the conditional capstone minimum 24 (no
\(k<24\) subtrade was found).

## Files

* `REPORT.md` — full evidence, statuses, timings, proof, scope.
* `explore.py`, `structure.json`, `results/verify_structure.log` — canonical
  `common.verify` reproduction and incidence structure.
* `geom30.py`, `common.py` — clean-room geometry and unchanged tracked
  verifier copy used read-only in this scratch location.
* `certify_connectivity.py`, `results/connectivity_certificate.json`,
  `results/connectivity.log` — elementary proof certificate.
* `solve_cpsat.py`, `results/cpsat_results.json`, `results/cpsat.log`.
* `solve_sat.py`, `results/sat_results.json`, `results/sat.log`.
* `solve_milp.py`, `results/milp_results.json`, `results/milp.log`.
* `summarize.py`, `results/summary.json`, `results/summarize.log` — asserts
  every status/control/certificate and writes the compact machine-readable
  verdict `NO_PROPER_SUBTRADE`.

## Reproduce

From the repository root:

```powershell
python scratch/a28-subtrade-round30/explore.py
python scratch/a28-subtrade-round30/certify_connectivity.py
python scratch/a28-subtrade-round30/solve_cpsat.py
python scratch/a28-subtrade-round30/solve_sat.py
python scratch/a28-subtrade-round30/solve_milp.py
python scratch/a28-subtrade-round30/summarize.py
```

The first `solve_cpsat.py` run exposed an OR-Tools statistics-API logging
bug (`num_integer_propagations` is a property, not a method). It was fixed;
the logged and JSON results are from the successful rerun after the fix.
