# Round 19 balanced-slice report (task-88)

Scratch only: `scratch/balanced-sat-round19/` (gitignored). No commits, no tracked edits.

## Summary

- Constructed an explicit `t in Sp(4,7)` of projective order **8** acting point-semiregularly:
  points have cycle type `8^50`, lines have cycle type `1^2 2^3 8^49` (49 long size-8 orbits + 5 short orbits: 3 of size 2, 2 fixed).
- Calibration on all **10,080** covers in the tracked normalizer-closure orbit: **0** covers are balanced (all 49 long-orbit weights equal to 2). Every known cover has 23–47 of the 49 long orbits with weight != 2.
- C8 repaired balanced slice: for every one of the `C(8,2)=28` short-line choices, solved the 392-variable residual system with OR-Tools CP-SAT.
  **All 28/28 choices INFEASIBLE for each of 5 sampled order-8 elements = 140/140 cases INFEASIBLE**, zero timeouts/UNKNOWN, zero feasible solutions.
- Independent cross-check of element 0 with SciPy `milp`/HiGHS: **28/28 INFEASIBLE** in 7.48 s.
- C4 variant: **not run to completion**. Eight point-semiregular order-4 elements were found and saved; all had line type `2^4 4^98`. The single C4 pilot invocation was interrupted by the local job runner (exit code 3221225786) before writing any result file, so no C4 claim is made.

## Explicit element

Matrix (entries mod 7; rows act on column vectors):

```
t = [[4,5,0,3],
     [5,6,6,3],
     [5,6,0,1],
     [3,1,1,4]]
```

- Source: `output/element_and_calibration.json`; also `output/t_matrix.npy`.
- Random construction: seed 1, product of 15 random symplectic transvections over F7.
- Checks: `t^T J t = J (mod 7)` true; projective order 8, with `t^8 = 6 I (mod 7)` (scalar 6).
- Point orbits: 50 orbits, each of size 8.
- Line orbits: 49 of size 8, 3 of size 2, 2 of size 1:
  short orbits `[65,287], [73,317], [118,188], [143], [196]`;
  short line pool `[65,73,118,143,188,196,287,317]`.
- Four further sampled elements (seeds 2–5, transvection walks of lengths 7,22,10,13) all had projective order 8, point type `8^50`, and line type `1^2 2^3 8^49`; matrices are stored under `elements_found` in `output/element_and_calibration.json`.

## Known-orbit calibration

Source: tracked `research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json` (`mask_hex`: 10080 distinct 100-line masks; `new_mask_hex`: 8652 beyond the old 1428; old 1428 = 10080 minus those 8652, reconstructed in `output/known1428_masks.txt`).

For element 0, for each of the 10080 masks we counted the selected lines in each of the 49 size-8 line orbits:

- Covers with all 49 weights equal to 2: **0** (hence no known cover lies in the C8 balanced slice; the old 1428 subset also has none).
- Distribution of the number of long orbits whose weight is not 2:
  `23:8, 25:36, 26:72, 27:112, 28:136, 29:280, 30:544, 31:656, 32:916, 33:800, 34:1128, 35:1168, 36:1036, 37:1052, 38:692, 39:580, 40:360, 41:256, 42:136, 43:40, 44:24, 45:12, 46:24, 47:12`.
  Minimum deviant orbits = 23, maximum = 47; 1151 distinct weight-multiset patterns occur.
- Raw masks were also saved as `output/known_orbit_masks.txt.gz` for reproducibility.

## C8 repaired balanced slice

Definition: choose exactly 2 lines from each of the 49 size-8 line orbits (98 lines), plus exactly 2 lines from the 8-line short pool; total 100. This is a balanced slice of the full 2-cover problem, **not** an H-invariant ansatz.

For each fixed short choice `{a,b}`:

- 392 Boolean variables `x_l`, one for every line in the 49 long orbits.
- 49 cardinality equations `sum_{l in O} x_l = 2` for each long orbit `O`.
- 400 point equations `sum_{l in O_long, p in l} x_l = 2 - s_p`, where `s_p` is the number of chosen short lines through point `p`.
- Short choices are all 28 pairs from the 8-line short pool.

Solver: OR-Tools CP-SAT 9.15.6755, `max_time_in_seconds=10`, 2 workers per case, 8 concurrent processes, random seed `1 + 17*choice_index`, first solution only.

| element | tag | statuses (28 choices) | feasible | elapsed |
|---|---|---|---|---|
| 0 | pilot10 | INFEASIBLE: 28 | 0 | 46.04 s |
| 1 | e1 | INFEASIBLE: 28 | 0 | 55.61 s |
| 2 | e2 | INFEASIBLE: 28 | 0 | 109.75 s |
| 3 | e3 | INFEASIBLE: 28 | 0 | 83.83 s |
| 4 | e4 | INFEASIBLE: 28 | 0 | 68.56 s |

Total: **140/140 INFEASIBLE**, zero UNKNOWN/timeout, zero solutions; therefore no candidate 100-line cover, no profile/Aut analysis, and no new/asymmetric 2-cover arose from these slices. (Elapsed times include machine contention from other workers.)

Result files: `output/c8_pilot10_results.json` (element 0), `output/c8_e1_results.json` … `output/c8_e4_results.json`. No `output/c8_solutions.jsonl` was created.

### Independent cross-check

`crosscheck_milp.py 0 15` re-encoded the element-0 model as a binary MILP using SciPy `scipy.optimize.milp` (HiGHS), with 392 binaries, 49 equality rows over orbits and 400 point equality rows; objective zero, integrality on all variables, time limit 15 s per short choice. All **28/28** returned `INFEASIBLE` (`HiGHS Status 8: model_status is Infeasible`), total elapsed 7.48 s. Saved in `output/crosscheck_milp_e0.json`.

An earlier PySAT/CNF cross-check attempt (`crosscheck_pysat.py`) was stopped while running slowly; it produced no saved result and is not used as evidence.

## C4 variant (not completed)

`find_order4.py` found 8 elements of projective order 4 acting on points as 100 cycles of length 4. All 8 sampled had line cycle type `2^4 4^98` (4 short size-2 orbits = 8 short lines, 98 long size-4 orbits). They are saved in `output/order4_elements.json` (seeds 5017, 5065, 5086, 5094, 5120, 5142, 5192, 5228). No order-4 element with line type `1^8 4^98` was sampled.

`solve_c4.py` implements the analogous C4 slice (choose exactly 1 line from each of the 98 size-4 orbits + exactly 2 short lines). Its pilot invocation was aborted by the local job runner (exit code 3221225786) before any result file was produced. **No C4 feasibility or infeasibility claim is made; C4 remains unrun.**

## Limits / honest scope

- The C8 negative is exact for the five explicit elements tested and all 28 short choices each. It is not a statement over all point-semiregular order-8 elements in Sp(4,7) (we did not prove conjugacy of the sampled elements), nor over C4/C16 or other slices.
- CP-SAT `INFEASIBLE` statuses were all proven by the solver, none were timeouts. Element 0 was reproduced by a different solver stack (HiGHS). Elements 1–4 were solved only by CP-SAT within this run; no PySAT/HiGHS cross-check file exists for them.
- No new 2-cover, no asymmetric candidate, and no change to the fixed-Y0 problem was found.
- Scratch directory total size ≈ 0.77 MB, well under 150 MB. No tracked files were modified and no commits were made.
