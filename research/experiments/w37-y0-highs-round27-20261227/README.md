# scratch/y0-highs-round27 — task-125 direct HiGHS MILP on the fixed-Y0 residual

Scratch-only deliverable (gitignored; well under 100 MB); **no tracked edits, no commits**. Full evidence: [REPORT.md](REPORT.md); machine-readable: `results_summary.json`; compact table: `table.md`; raw per-run records/logs: `runs/`, `logs/`.

## Result in brief

* **No E0 witness and no infeasibility proof. 12 bounded direct-HiGHS MILP runs (including 11 production runs; max 600s each) all ended scipy status=1 (time limit) with no feasible incumbent; fixed-Y0 residual remains open. Optional auxiliary elastic-slack run returned a positive-slack incumbent (fun=62.000000000000114), which is NOT an E0 witness.**
* Direct model: 300 binary `x_l` (free lines 0..299), 400 exact-2 coverage equalities `sum_{l thru p} x_l = 2`, sparse 400x300 CSC with 2400 nonzeros (6 per row, 8 per column), zero objective for primary feasibility; rank(A)=225 over reals, nullity 75. Implied cardinality sum x =100; no extra rows. Exact equivalence to a 100-line E0 residual 2-cover disjoint from Y0.
* **11 direct production runs** (plus 10 s smoke): zero objective (primary 600 s + seeds+heuristic/parallel variants), ones objective (every feasible integer point has fun=100), deterministic integer weights 1..100; all bounded, all ended SciPy status `1` = time limit with **no incumbent** (`x=None`, `fun=None`, `mip_node_count/mip_gap/mip_dual_bound=None` from SciPy), raw HiGHS final `Status: Time limit reached`, `Primal bound inf`, `Solution status -`. Raw logs show nodes explored, dual bounds (`0`/`100`/cut-improved 4229–4249 for weights1), presolve made no reductions, symmetry detection appeared in zero/ones logs and found 2 generators (weights1 logs show none). No run exhausted the tree. Timeout is NOT an infeasibility proof; residual remains open.
* Optional auxiliary elastic L1-slack variant (`elastic_milp.py`, different feasible set: slacks allowed) returned positive-objective near-solution incumbents; best scipy `fun=62`, which is NOT a 2-cover and NOT an E0 witness (validation valid_E0=false).
* LP relaxation: same A,b=2,0<=x<=1; mean x=1/3 (sum x=100 always), HiGHS returned fractional vertices with 222 fractional variables (c=zero: x_min 0, x_max1, 72 near0, 6 near1, objective0; c=ones objective100; weights1 LP optimum4083.364). Uniform 1/3 is feasible/optimal but not the unique LP solution.
* Solver: SciPy 1.18.0, NumPy 2.5.1, embedded **HiGHS 1.12.0 (githash 4f96ee8)**; API/version and SciPy wrapper `None`-fields-on-timeout caveat documented in REPORT §1. All direct runs single-core in practice (CPU/wall ~0.93 even with threads=4 parallel=true request); nominal sum of direct production limits 5400.0 s.

## Reproduce

```powershell
cd scratch/y0-highs-round27
python geom.py && python cover_milp.py --mode summary --out model_summary.json
python cover_milp.py --mode lp --objective zero --out lp_zero.json
python -u cover_milp.py --mode milp --objective zero --time 600 --mip-rel-gap 0 --disp --tag zero_600s --out runs/zero_600s.json *> logs/zero_600s.log
python validate_result.py runs --out validation_independent.json
python summarize.py && python make_report.py
```

Artifacts: `REPORT.md`, `README.md`, `results_summary.json`, `table.md`, `model_summary.json`, `lp_zero.json`, `lp_ones.json`, `lp_weights1.json`, `validation_independent.json`, `runs/*.json` (13 records: 1 smoke + 11 production direct + 1 elastic auxiliary), `logs/*.log`/`.err`, `logs/pids.txt`, scripts `geom.py`, `cover_milp.py`, `elastic_milp.py`, `validate_result.py`, `summarize.py`, `make_report.py`.
