# scratch/balanced-c4-round21

Round 21 task-93: balanced C4 slices for W(3,7) line-side 2-covers, continuation of the tracked round-19 semiregular-balanced experiment. Scratch only (gitignored); no commits or tracked edits.

## Result in one line

For all **eight** explicit point-semiregular projective-order-4 elements `t in Sp(4,7)` (each line cycle type `2^4 4^98`), **all 224 cases** (8 elements x 28 actual short choices) of the C4 balanced residual system are exactly **INFEASIBLE** under OR-Tools CP-SAT, independently confirmed 224/224 by SciPy/HiGHS MILP. Zero feasible solutions, zero timeouts/UNKNOWN, zero new or asymmetric 2-covers. No known cover among the 10,080-mask orbit is balanced for any of the eight elements.

## Data correction: 28 choices, not 120

The actual `order4_elements.json` contains, for every one of its eight entries, 100 point orbits of size 4 and line orbits `2^4 4^98`: 4 size-2 orbits = **8 short lines**, 98 size-4 orbits = 392 long lines. Therefore the short pool is 8 lines and there are only `C(8,2)=28` short choices per element, not 16 lines / `C(16,2)=120`. No `1^8 4^98` element is present in the artifact. The slice is still: choose exactly 1 line from each of the 98 size-4 orbits (98 lines) plus exactly 2 short lines (total 100); the residual has 392 Boolean variables, 98 exact-one orbit equations and 400 point equations.

## Key findings

- Cycle types recomputed independently from each explicit matrix: 8/8 have point type `4^100`, line type `2^4 4^98`; stored line orbits match exactly.
- In every element the 8 short lines are pairwise skew and cover 64 points (16 full point orbits). Any two short lines therefore leave residual 1 on 16 points and residual 2 on 384 points; all 28 choices enter the solver with no bound pruning.
- Calibration on the 10,080 tracked known covers: 0 balanced covers per element (also 0 among old 1428); minimum number of long orbits with weight != 1 ranges 29..38, maximum 76..98; 783..1816 distinct weight-multiset patterns per element.
- CP-SAT main run (no symmetry breaking): INFEASIBLE on 28/28 choices for every element, per-case wall 0.149–2.511 s, time limit 15 s never reached.
- HiGHS MILP cross-check: INFEASIBLE (SciPy status 2) on 28/28 choices for every element, 224/224 total.
- No candidate exists, so no profile/exact-Aut/known-catalogue membership result for a feasible cover: no new 2-cover, no asymmetric/trivial-stabilizer witness, no change to fixed-Y0.

## Files

- `src/common_c4.py` — shared loading/verification of the eight explicit matrices, C4 slice model data, `t`-action on short choices, known-10080 calibration.
- `src/verify_elements_and_calibrate.py` — recomputes cycle types and calibrates all known masks; outputs `output/elements_verified.json`, `output/calibration.json`, `output/calibration_e{0..7}.tsv.gz`.
- `src/solve_c4.py` — CP-SAT residual solver for all short choices, independent validation of returned solutions; outputs `output/c4_e{0..7}_direct_results.json` (and pilot `output/c4_pilot4_e0.json`).
- `src/crosscheck_milp.py` — independent SciPy/HiGHS binary MILP re-encoding; outputs `output/crosscheck_milp_e{0..7}.json`.
- `src/build_summary.py` — strict cross-file aggregation and checksum manifest; outputs `output/results_summary.json`, `output/sha256_manifest.txt`.
- `REPORT.md` — full tables, calibration distribution, model, limits, reproduction.
- `logs/` — raw solver stdout.

Total scratch size ~6.5 MB (limit 150 MB). Only new files under `scratch/balanced-c4-round21/`; nothing tracked was modified and no commits were made.

## Reproduce (from repo root, PowerShell)

```powershell
python scratch/balanced-c4-round21/src/verify_elements_and_calibrate.py
foreach ($i in 0..7) {
  python scratch/balanced-c4-round21/src/solve_c4.py --element-index $i --choices all `
    --time-limit 15 --workers 2 --procs 8 --seed 1 --max-solutions 1 `
    --tag "e${i}_direct" --output "output/c4_e${i}_direct_results.json"
  python scratch/balanced-c4-round21/src/crosscheck_milp.py --element-index $i --time-limit 15 --tag "e$i"
}
python scratch/balanced-c4-round21/src/build_summary.py
```

`solve_c4.py` uses OR-Tools 9.15.6755 from the Python environment; `crosscheck_milp.py` uses SciPy 1.18.0 / HiGHS. Multi-worker CP-SAT wall times vary with machine load; statuses are the evidence. Environment: Python 3.12.13, numpy 2.5.1, scipy 1.18.0, networkx 3.7.

## Explicit element 0

Seed 5017, `M = [[3,2,4,6],[1,6,3,5],[5,5,1,3],[5,4,5,4]] mod 7`; symplectic, projective order 4 with `M^4 = 6 I`; point type `4^100`; line type `2^4 4^98`; short lines `[21,47,230,245,257,329,356,390]` with size-2 orbits `[21,390],[47,230],[245,329],[257,356]`. All eight matrices are in `output/elements_verified.json`.

## Scope

Exact negative for the eight explicit elements x all 28 actual short choices each. Not a statement over unsampled order-4 elements, other line cycle types (none `1^8 4^98` was present), or non-balanced orbit-weight selections. Calibration covers the tracked 10,080 normalizer-closure orbit and its old-1428 subset.
