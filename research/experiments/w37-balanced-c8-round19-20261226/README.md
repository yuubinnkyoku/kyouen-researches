# scratch/balanced-sat-round19

Round 19 task-88: semiregular-balanced SAT slices with short orbits included for W(3,7) line-side 2-covers. Scratch only (gitignored); no commits or tracked edits.

## Result in one line

For five explicit point-semiregular projective-order-8 elements `t in Sp(4,7)` (line type `1^2 2^3 8^49`), all `28` short-line choices of the C8 balanced slice are exactly **INFEASIBLE** under CP-SAT (140/140 cases); element 0 is independently confirmed by HiGHS MILP. Zero known covers among the 10,080-cover orbit are balanced. C4 variant not run to completion.

## Files

- `element_and_calibration.py` — finds explicit order-8 elements by random transvection products, saves `t`/orbits, and calibrates the tracked 10,080 known covers against the 49 long orbits. Output: `output/element_and_calibration.json`, `output/t_matrix.npy`, `output/known_orbit_masks.txt.gz`, `output/known1428_masks.txt`.
- `solve_c8.py` — CP-SAT for the 28 short choices (`--element-index 0..4`); outputs `output/c8_*_results.json`.
- `crosscheck_milp.py` — independent SciPy/HiGHS MILP cross-check (`python crosscheck_milp.py 0 15`); output `output/crosscheck_milp_e0.json`.
- `crosscheck_pysat.py` — attempted alternate CNF encoding; it was slow and stopped, no saved result, not evidence.
- `find_order4.py` — sampled eight point-semiregular order-4 elements (all line type `2^4 4^98`); output `output/order4_elements.json`.
- `solve_c4.py` — C4 balanced-slice CP-SAT script prepared but not run to completion (job runner interrupted the pilot; no result file).
- `REPORT.md` — full findings, tables, calibration distribution, limitations.
- `results_summary.json` — machine-readable summary.

All outputs under `output/`; expected files are listed in `REPORT.md`.

## Reproduce (from repo root, PowerShell)

```powershell
python scratch/balanced-sat-round19/element_and_calibration.py
python scratch/balanced-sat-round19/solve_c8.py --time-limit 10 --workers 2 --procs 8 --seed 1 --max-solutions 1 --tag pilot10 --element-index 0
python scratch/balanced-sat-round19/solve_c8.py --time-limit 10 --workers 2 --procs 8 --seed 1 --max-solutions 1 --tag e1 --element-index 1
python scratch/balanced-sat-round19/crosscheck_milp.py 0 15
```

`element_and_calibration.py` is deterministic (fixed seed 20261226); it reproduces the same `t`, orbits and calibration. `solve_c8.py` uses OR-Tools 9.15.6755 from the Python environment.

## Explicit element

`t = [[4,5,0,3],[5,6,6,3],[5,6,0,1],[3,1,1,4]]` mod 7; `t^T J t = J`; projective order 8 (`t^8 = 6 I`); points `8^50`; lines `8^49 2^3 1^2`. Short line pool `[65,73,118,143,188,196,287,317]`.

## Scope and cleanliness

No tracked files touched, no commits, scratch only. Directory size <1 MB (limit 150 MB). No new or asymmetric 2-cover was produced; C4 is open.
