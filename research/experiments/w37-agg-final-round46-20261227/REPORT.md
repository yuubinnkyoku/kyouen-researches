# Round46 aggregate/cut lane (task-223) — fixed-MM hierarchical case split

Status: **INCOMPLETE / honest partial. No global UNSAT closure and no model.**
New result: splitting the full exact residual model on the sound aggregate
integer `MM` (number of selected M×M neutral lines) proves **8 of the 23
exhaustive fixed-MM subcases INFEASIBLE** (idx3: MM=0,18,20,22; idx15:
MM=1,17,19,21). The other 15 subcases (idx3 even MM=2..16; idx15 odd
MM=3..15) returned UNKNOWN at 120 s single-worker each. The whole-instance
enhanced-cut runs on idx3/idx15 (900 s, 2 workers each) also returned UNKNOWN.
No FEASIBLE/OPTIMAL target model was found. Nothing was committed or tracked;
all new files are under `scratch/agg-final-round46/`.

## 1. Model and soundness checks

`aggcore.py` reconstructs the incidence/classification from tracked round40
`cnf_meta.json` and round42 `structure.json`: 372 residual candidates = 12
pair vars + 144 singleton + 216 neutral; 24 D1 + 372 D2 exact point equations.
`cuts_enh.py` keeps **all** exact point equations and fixed pair variables, and
adds only redundant consequences:
- per-q pair-line equations (1), global identities (2)-(4), colour equations;
- the round45 `E0=12`, `Z-MM=12+3k`, `Eo+2Z=72+4k` identities;
- round44 parity lifts (`EA,EB,Z` even; `MM≡k mod2`);
- `enh2` adds owner-target aggregates, themselves sums of D1 equations.

The `E0=12` proof (round45) is an incidence count: the 12 off-pair points of
least degree lie on six E-neutrals, one for each O6 O6 pair; each O6 E-neutral
covers exactly two of these points, and no other candidate does, so summing
their demand-2 equations gives `2E0=24`. The parity identities are inherited
from round44's F2 row-space rank-221 computation; they were not independently
re-certified here (`soundness.py` is a prepared certificate script, **not
executed** in the timebox). All cuts were accepted by actual known census
models and rejected the known-infeasible control:

| check | result |
|---|---|
| all 372 booleans fixed to known masks for P=(0,1),(1,2),(0,6),(1,2,6),(0,1,7,8), `enh2` model | OPTIMAL each, 0.01–0.03 s (`validate_fixed.out`) |
| known-infeasible control P=(0,1,2,3,4), 2 workers | **INFEASIBLE**, 0.59 s, 588 branches, 0 conflicts (`control_infeasible.out`) |
| aggregate relaxation with E0+parity, all five P targets | OPTIMAL (relaxation feasible) |

## 2. Why fixing MM is an exhaustive split

With `k=|P|`, the sound identities give:

| target | k | EA | EB | Z | Eo |
|---|---:|---|---|---|---|
| idx3 P=[0,2] | 2 | 24-MM | 32-MM | 18+MM | 44-2MM |
| idx15 P=[0,2,6] | 3 | 25-MM | 29-MM | 21+MM | 42-2MM |

`MM = sum of 36 binary M×M neutral vars`, `Eo≥0`, `MM≥0`, and parity
`MM≡k (mod2)`. Therefore idx3 permits exactly MM∈{0,2,...,22} (12 cases), idx15
exactly MM∈{1,3,...,21} (11 cases). `mm_scan_idx3.out` and
`mm_scan_idx15.out` confirm the aggregate relaxation is feasible at each of
these values and INFEASIBLE at the opposite-parity/out-of-range values.

## 3. Exact fixed-MM results (single worker, seed 1, 120 s limit; six boundary tests 40 s)

All 23 exhaustive cases were run. `INFEASIBLE` is a CP-SAT exact proof for that
fixed-MM subproblem (conditional only on the model soundness above).

| target | MM values INFEASIBLE (time) | MM values UNKNOWN at 120 s |
|---|---|---|
| idx3 | 0 (8.26 s), 18 (18.45 s), 20 (1.05 s), 22 (0.51 s) | 2,4,6,8,10,12,14,16 |
| idx15 | 1 (7.10 s), 17 (15.60 s), 19 (0.71 s), 21 (0.28 s) | 3,5,7,9,11,13,15 |

Per-case JSON is `result_case_idx*_MM*.json`, raw stdout `log_case_idx*_MM*.txt`;
manager logs `manager_idx3.log`, `manager_idx15.log`; consolidated
`summary.json`. No target run returned FEASIBLE/OPTIMAL.

## 4. Whole-instance enhanced-cut runs and other analytic negatives

- `python cuts_enh.py target --idx 3 --secs 900 --workers 2 --seed 21`
  (cuts enh2, E0): **UNKNOWN** 900.16 s, 334,453 branches, 34,224 conflicts.
- idx15, 2 workers, seed 22: **UNKNOWN** 900.24 s, 350,673 branches, 36,430 conflicts.
- Modular linear consistency (`modlinear.py/.out`): the exact 372-variable
  point-equation system with fixed P is SOLVABLE over F_p for every prime
  p∈{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97},
  rank 233/372 for both targets. No mod-p linear contradiction exists.
- Secondary aggregate ranges in the relaxation are broad (e.g. idx3 MM=8:
  e0A 0..12, MMXXA 1..7, MMXXB 2..6; `agg_scan_central.out`), so a further
  sound refinement would need additional case splits/run time; none was run
  beyond these scans.

## 5. Honest conclusion and files

Established: 8 fixed-MM subcases are solver-proven INFEASIBLE under the
validated redundant cuts; the split is exhaustive. **Not established:** global
UNSAT for idx3 or idx15 — 15 subcases remain UNKNOWN, so no closure can be
claimed. No witness or outside model was found.

Files: `aggcore.py`, `agg_explore.py`, `agg_scan2.py`, `cuts_enh.py`,
`case_manager.py`, `modlinear.py`, `soundness.py` (unexecuted),
`validate_fixed.out`, `control_infeasible.out`, `mm_scan_idx3.out`,
`mm_scan_idx15.out`, `agg_scan_central.out`, `modlinear.out`,
`result_*.json`, `log_case_*.txt`, `manager_idx*.log`, `status_idx*.json`,
`summary.json`. Scratch size small (<1 MB). Any remaining round46 python
process matching this scratch directory was stopped at wrap.
