# r-invariant-round15 — dedicated R=diag(1,-1,1,-1) invariant 2-cover solve

Scratch-only (gitignored, task-67). **No commits, no tracked edits.** Self-contained scripts reproducing all results; reads tracked round14 geometry read-only.

## Main result

**No R-invariant 2-cover exists** (solver-reported infeasible by two independent solvers on the exact reduced model):

- OR-Tools CP-SAT 9.15: INFEASIBLE at **122.59 s**, 7,467 conflicts, 1,979,060 branches, 16 workers (`cpsat_reduced_sym.json`).
- SciPy/HiGHS 1.12 MILP: Infeasible (status 2), complete B&B tree 100% (27,145 nodes), **251.73 s**, 600 s limit not reached (`highs_reduced_sym.json`).

Both used a verified exact reduction (232 orbit variables, 208 exactly-2-of-8 equations) and three provably WLOG fixed edges from the centralizer PGL2(7)xPGL2(7). See `REPORT.md` for derivation, symmetry-breaking soundness, audits and caveats. The unbroken (no manual fixed edges) CP-SAT confirmation run timed out UNKNOWN at 600.97 s, 0 conflicts / 1,880 branches (`cpsat_reduced_nosym.json`); the negative verdict explicitly relies on the written soundness proof for the three fixed edges plus the two solver reports.

## Files

| file | role |
|---|---|
| `prep_reduced.py` | builds `reduced_model.npz` + `structure.json` from tracked `symlib.py` |
| `verify_reduction.py` | audits reduced equations against full 232-orbit × 400-point incidence (`verify_reduction.json`); checks K8,8 + symmetry-break witness |
| `analyze_linear.py` | modular ranks / left-null constraints of M |
| `y_only.py` | necessary conditions on fixed 2-factor alone mod p (`y_only_p23.json`: SAT) |
| `run_cpsat_reduced.py` | CP-SAT reduced solver (`cpsat_reduced_sym.json`, `cpsat_reduced_nosym.json`) |
| `run_highs.py` | SciPy/HiGHS MILP (`highs_reduced_sym.json`) |
| `sat_direct.py` | direct 13k-clause CNF exactly-2-of-8 (triple at-most-2 + 7-literal at-least-2) |
| `sat_proof.py` | CaDiCaL proof-producing run (`sat_proof_sym.*` if UNSAT reached) |

## Commands

```
python scratch/r-invariant-round15/prep_reduced.py
python scratch/r-invariant-round15/verify_reduction.py
python scratch/r-invariant-round15/run_cpsat_reduced.py --time 600 --workers 16 --seed 20261226 --tag cpsat_reduced_sym
python scratch/r-invariant-round15/run_cpsat_reduced.py --time 600 --workers 12 --seed 20261227 --no-break --tag cpsat_reduced_nosym
python scratch/r-invariant-round15/run_highs.py --time 600 --tag highs_reduced_sym
python scratch/r-invariant-round15/sat_direct.py --solver cadical195 --time 540 --tag sat_cadical195_sym
```
