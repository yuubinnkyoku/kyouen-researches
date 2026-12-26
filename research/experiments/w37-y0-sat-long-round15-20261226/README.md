# scratch/y0-sat-long-round15 — fixed-Y0 disjoint 2-cover SAT attempt (round15)

Gitignored scratch only. **No tracked edits, no commits, no pushed files.**
Only this new directory is written; total size is far below 200 MB.

## Question and exact residual instance

Tracked `Y0` = 100 isotropic lines of `W(3,7)` from
`research/experiments/w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json`
(K2903 line-side 2-cover). Re-deriving W(3,7) from tracked
`research/experiments/w37-3ovoid-plane-20261205/wplane.py` reproduces:

- 400 points, 400 isotropic lines, 8 lines through each point;
- `Y0`: 100 distinct lines, every point on exactly 2 of them (loads `{2:400}`);
- 300 free lines; each point has exactly 6 free lines;
- each free line passes through 8 points and lies in 8 planes `p^perp`;
- each plane has 8 isotropic lines, 2 from `Y0` and 6 free.

Residual problem: choose `Z` of 100 free lines with every point on exactly 2
of them. Equivalently `Y0 ∪ Z` is a 200-line m=4 cover of W(3,7), i.e. a
line-side 2-cover disjoint from Y0. This is a direct SAT feasibility problem in
300 Boolean variables.

Encoding used here is pure CNF without auxiliary variables: for each 6-line row
exact-2 is encoded as all C(6,3)=20 negative triples (at most 2) plus 6 positive
5-clauses (at least 2), 26 clauses per row.

- **point-only** (`point_only`): 400 rows = **10,400 clauses** (round14 root
  instance).
- **point+plane** (`point_plane`): 400 point rows + 400 implied plane rows,
  800 rows = **20,800 clauses**. Any m-cover has exactly 4 selected lines in
  every plane `p^perp`; Y0 supplies 2 and the remaining 6 free lines in the
  plane must supply exactly 2. These rows are logically implied by the point
  rows; compact direct CNF keeps the same 300 variables with no auxiliaries.

`build_instance.py` writes `instance.json` and `build_audit.json` containing
these checks (plane rows independently audited: plane sizes 8, Y0 counts 2,
free counts 6, free-line plane degree 8).

## Scripts / reproduction

```powershell
python scratch/y0-sat-long-round15/build_instance.py   # audit + instance.json
python scratch/y0-sat-long-round15/make_configs.py     # configs.json (36 jobs)
python scratch/y0-sat-long-round15/run_portfolio.py --wall 1200 --max-parallel 22 --tag r15
```

Actually launched at 18:57:23 JST with `--wall 1200 --max-parallel 22`; the team
lead's hard cutoff was 19:07:38, so workers ran ~613–614 s wall and the
launcher was stopped before its own 1200 s deadline. See `REPORT.md`.

- `solve_one.py`: one PySAT job. Builds the chosen compact CNF, applies optional
  variable permutation, clause/literal shuffle, preferred phases, solver
  `configure` parameters, and optional cube units; runs `solve()`; validates
  any SAT model against original `instance.json` rows; writes
  `results/<id>.json` and (only on valid SAT) `witnesses/<id>.json`.
- `make_configs.py` / `configs.json`: 15 complete cubes at point 0 (each chooses
  one of the 15 pairs among its 6 free lines true, other four false; point+plane
  CaDiCaL195) followed by 21 diversified full-instance configurations P01–P21.
- `run_portfolio.py`: 22-way concurrent launcher with worker result polling and
  immediate SAT stop. Logs in `logs/<id>.out/.err` (all zero bytes here because
  no worker finished); launcher events were captured in the tool transcript.
- `calibrate.py`, `solve_one.py --budget`: 2000-conflict short calibrations in
  `calib/` (CaDiCaL only; Glucose/Maple/etc. do not honour PySAT conflict
  budgets in bounded time and were killed after 30 s in calibration, while a
  separate 8 s no-budget `probe_startup.py` confirmed they start and stay alive).
- `finalize_runs.py`: intended hard-cutoff collector. Under CPU contention its
  WMI sampling was slow; the lead force-stopped all workers at 19:07:38 (root
  message) and `summary_r15.json` was built from `configs.json`,
  `prekill_process_stats.json` and any existing result files. `results/`
  contains only the calibration leftover `calib_P01_b20000.json`; there are no
  actual-run SAT/UNSAT result files and no witness/proof files.
- `summary_r15.json` (= `summary_r15_hardcut.json`): complete per-job status,
  wall, available CPU/RSS and config metadata.

## Key files

`build_instance.py`, `build_audit.json`, `instance.json`,
`make_configs.py`, `configs.json`, `solve_one.py`, `run_portfolio.py`,
`calibrate.py`, `probe_startup.py`, `finalize_runs.py`,
`prekill_process_stats.json`, `summary_r15.json`, `summary_r15_hardcut.json`,
`REPORT.md`, `calib/`, `logs/`, `results/`.
