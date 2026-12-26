# Round 21 balanced C4 slice report (task-93)

Scratch only: `scratch/balanced-c4-round21/` (gitignored). No commits, no tracked edits.
All results below are finite exact statements about the eight explicit matrices in the tracked artifact `research/experiments/w37-balanced-c8-round19-20261226/output/order4_elements.json`.

## Summary

- **Actual cycle types (independently recomputed from each matrix):** all **8/8** elements act on the 400 points as `4^100` and on the 400 lines as `2^4 4^98` (98 size-4 line orbits = 392 long lines; 4 size-2 orbits = 8 short lines). The `order4_elements.json` stored orbits match recomputation exactly. No element of line type `1^8 4^98` occurs in the artifact.
- **Important count correction:** because the short pool has **8** lines, the balanced slice has only `C(8,2) = 28` short choices per element, **not** 16 lines / `C(16,2)=120` choices. The model still has 392 long Boolean variables, 98 orbit equations, and 400 point equations per choice.
- **Known-orbit calibration:** among all **10,080** tracked covers, **0** are balanced for every one of the eight elements (`0/10080` for each; also `0/1428` on the old-1428 subset). The minimum number of deviant long orbits ranges from **29 to 38** depending on the element, the maximum from **76 to 98**.
- **OR-Tools CP-SAT result:** **224/224 cases INFEASIBLE** (8 elements x 28 short choices), **0 FEASIBLE, 0 UNKNOWN/timeouts, 0 solutions**. Per-case wall time was 0.149–2.511 s; no case reached the 15 s limit. The main run used no symmetry breaking.
- **Independent SciPy/HiGHS MILP cross-check:** **224/224 cases INFEASIBLE** (SciPy status 2; HiGHS model status infeasible), 0 feasible, 0 timeouts.
- **Consequence:** there is no balanced-slice 2-cover for any of the eight explicit elements, hence no 100-line load-2 candidate from these slices, no new or trivial-stabilizer 2-cover, and no profile/Aut/known-orbit membership question arises for a candidate (none exists). The fixed-Y0 problem is unchanged.

## 1. Explicit elements and cycle types

Source: `research/experiments/w37-balanced-c8-round19-20261226/output/order4_elements.json` (read-only). `verify_elements_and_calibrate.py` recomputes each projective point map and induced line permutation from the stored matrix `M` using `symlib.apply_matrix` (geometry `wplane.build(7)`), then checks:

- `M^T J M = J (mod 7)` (symplectic);
- exact projective order 4, with `M^4 = 6 I (mod 7)` (scalar 6);
- point cycle type `4^100`;
- line cycle type `2^4 4^98`;
- recomputed line orbit partition equals the stored `line_orbits` partition.

Element 0 (seed 5017) has
`M = [[3,2,4,6],[1,6,3,5],[5,5,1,3],[5,4,5,4]] mod 7`. All eight matrices are recorded in `output/elements_verified.json` and `output/results_summary.json`.

| element | seed | point type | line type | 8 short lines (four size-2 orbits) |
|---|---|---|---|---|
| 0 | 5017 | `4^100` | `2^4 4^98` | `[21,47,230,245,257,329,356,390]`; orbits `[21,390],[47,230],[245,329],[257,356]` |
| 1 | 5065 | `4^100` | `2^4 4^98` | `[81,96,154,182,201,319,338,366]`; orbits `[81,319],[96,154],[182,366],[201,338]` |
| 2 | 5086 | `4^100` | `2^4 4^98` | `[108,124,202,207,215,269,314,347]`; orbits `[108,124],[202,269],[207,347],[215,314]` |
| 3 | 5094 | `4^100` | `2^4 4^98` | `[41,53,188,190,249,281,340,349]`; orbits `[41,53],[188,340],[190,349],[249,281]` |
| 4 | 5120 | `4^100` | `2^4 4^98` | `[89,98,145,217,237,302,356,358]`; orbits `[89,302],[98,358],[145,356],[217,237]` |
| 5 | 5142 | `4^100` | `2^4 4^98` | `[63,81,136,148,283,295,308,326]`; orbits `[63,326],[81,295],[136,148],[283,308]` |
| 6 | 5192 | `4^100` | `2^4 4^98` | `[75,83,121,153,191,199,290,327]`; orbits `[75,327],[83,121],[153,290],[191,199]` |
| 7 | 5228 | `4^100` | `2^4 4^98` | `[121,139,174,238,240,255,308,339]`; orbits `[121,255],[139,238],[174,240],[308,339]` |

### Short-line geometry and `t`-action (all eight elements identical)

- Every pair among the eight short lines is skew: all `28` pairwise intersections have size 0. No two distinct short lines share a point.
- Point short-degrees: 336 points lie on no short line, 64 points lie on exactly one short line. The 64 short points form **16 full point orbits** of size 4 (no partial point orbits).
- On the 8 short lines, `t` acts as four transpositions (the four size-2 orbits). On the 28 short choices, `t` has **4 fixed choices** (both lines from the same size-2 orbit) and **12 orbits of size 2** (cross-pair choices), i.e. 16 choice orbits.
- On the 392 long lines, `t` has 98 cycles of size 4. For element 0 the first long variable orbit is `[0, 207, 144, 384]` (the sequence `l0, t l0, t^2 l0, t^3 l0`).

For a fixed short choice `{a,b}`: the two short lines are disjoint, so the short load is 1 on 16 points and 0 on 384 points. The residual vector `2 - short_load` is therefore 1 on 16 points and 2 on 384 points. It is never negative and never exceeds the number of incident long lines; no `PRUNED_NEG_RESIDUAL` or `PRUNED_INSUFFICIENT` case occurs. All 28 choices enter the solver.

## 2. Calibration of known 10080 covers

Source of masks: `research/experiments/w37-balanced-c8-round19-20261226/output/known_orbit_masks.txt.gz` (10,080 distinct 100-line masks; old-1428 subset from `known1428_masks.txt`). For each element, each known mask was intersected with the bit mask of each of the 98 size-4 line orbits, giving 98 weights `w_i in {0,...,4}`. The balanced condition is:

- all 98 weights equal 1, and
- exactly 2 short lines selected (total 100). Since the long weights sum to `98` iff each is 1 and the mask has 100 lines, the short count is then automatically 2; both were checked explicitly.

| element | balanced among 10080 | balanced among old 1428 | deviant long orbits min..max (10080) | deviant min..max (old 1428) | distinct weight-multiset patterns |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 38..85 | 39..77 | 1043 |
| 1 | 0 | 0 | 34..79 | 36..79 | 1781 |
| 2 | 0 | 0 | 31..79 | 36..74 | 1816 |
| 3 | 0 | 0 | 33..76 | 37..75 | 1806 |
| 4 | 0 | 0 | 34..76 | 36..74 | 1669 |
| 5 | 0 | 0 | 29..79 | 29..74 | 1780 |
| 6 | 0 | 0 | 36..98 | 36..98 | 783 |
| 7 | 0 | 0 | 32..78 | 32..76 | 960 |

A "deviant" long orbit is one whose weight differs from 1. The full per-element histogram of deviant-orbit counts, the weight-value histograms, the short-selected-count histograms, and the most common weight-multiset patterns are in `output/calibration.json`. Per-cover audit rows (mask hex, number of short lines selected, number of deviant long orbits, the 98 weights in stored orbit order) are in `output/calibration_e0.tsv.gz` ... `output/calibration_e7.tsv.gz`.

For orientation, element 0's histogram of deviant-orbit counts is
`38:4, 39:12, 40:8, 41:12, 42:32, 43:48, 44:52, 45:60, 46:104, 47:160, 48:192, 49:168, 50:296, 51:360, 52:368, 53:468, 54:564, 55:552, 56:558, 57:724, 58:658, 59:682, 60:604, 61:632, 62:596, 63:412, 64:408, 65:404, 66:252, 67:168, 68:138, 69:98, 70:96, 71:70, 72:28, 73:40, 74:24, 75:10, 76:4, 77:4, 78:6, 80:2, 85:2` (counts sum to 10080). Its overall weight values across 987,840 long-orbit entries are `0:322450, 1:404758, 2:203534, 3:51130, 4:5968`, far from the all-ones balanced pattern. No known cover lies in any of the eight balanced slices.

## 3. C4 balanced-slice model

For each element `t` and each short choice `c = {a,b}` (index `ci` in 0..27, lexicographic pairs of the sorted 8-line pool):

- 392 Boolean variables `x_l`, one for every line `l` in the 98 size-4 orbits.
- 98 exact-one constraints `sum_{l in O} x_l = 1` for each size-4 line orbit `O` (choose one line per orbit = 98 lines).
- 400 point equations `sum_{l in L_p} x_l = 2 - short_load_p`, where `L_p` is the set of long-orbit lines through point `p` and `short_load_p` is the number of the two chosen short lines through `p`.
- Total selected lines if feasible: 98 long + 2 short = 100.

This is a balanced slice of the full 2-cover problem, not an `H`-invariant ansatz. The model was implemented in `src/solve_c4.py` and solved with OR-Tools CP-SAT 9.15.6755.

Settings of the reported main run: `max_time_in_seconds=15`, `num_search_workers=2` per process, `procs=8`, `max_solutions=1`, `random_seed = 1 + 17*ci`, `symbreak=none` (no symmetry-breaking constraints), presolve default. Each `INFEASIBLE` is the solver's own complete infeasibility status, not a timeout. Per-case elapsed time is the solver call wall time in the worker; conflict/branch statistics were not captured by the wrapper (`model_stats` is empty) and are not used as evidence.

## 4. CP-SAT results

| element | tag | result file | choices | statuses | feasible | UNKNOWN/timeout | solutions | per-case wall min / max (s) | process wall (s) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | e0_direct | `output/c4_e0_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.149 / 1.021 | 21.60 |
| 1 | e1_direct | `output/c4_e1_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.535 / 1.176 | 66.19 |
| 2 | e2_direct | `output/c4_e2_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.402 / 0.869 | 45.78 |
| 3 | e3_direct | `output/c4_e3_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.212 / 1.102 | 37.47 |
| 4 | e4_direct | `output/c4_e4_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.739 / 1.850 | 95.66 |
| 5 | e5_direct | `output/c4_e5_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.279 / 2.511 | 99.01 |
| 6 | e6_direct | `output/c4_e6_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.325 / 1.089 | 85.98 |
| 7 | e7_direct | `output/c4_e7_direct_results.json` | 28 | INFEASIBLE: 28 | 0 | 0 | 0 | 0.240 / 0.757 | 31.90 |

**Total: 224/224 INFEASIBLE; 0 feasible; 0 UNKNOWN/timeouts; 0 solutions.** Process wall times include worker start-up and machine contention from other concurrent jobs; the per-case solver walls are all below 2.6 s. Element 0 was run first with all 28 choices; because every case was fast, all seven remaining elements were also run through all 28 choices. A four-choice pilot (`output/c4_pilot4_e0.json`, choices 0..3) preceded the full element-0 run and agreed (4/4 INFEASIBLE).

## 5. Independent HiGHS MILP cross-check

`src/crosscheck_milp.py` re-encodes exactly the same residual system for every element and every short choice as a binary MILP solved by SciPy 1.18.0 `milp` (HiGHS), a different solver stack: 392 binary variables with bounds `[0,1]`, 98 orbit equality rows plus 400 point equality rows, zero objective, `time_limit=15 s`, `presolve=True`. SciPy status `2` corresponds to HiGHS `model_status is Infeasible`.

| element | result file | choices | statuses | SciPy status 2 | per-case wall min / max (s) | total (s) |
|---|---|---|---|---|---|---|
| 0 | `output/crosscheck_milp_e0.json` | 28 | INFEASIBLE: 28 | 28 | 0.128 / 0.481 | 11.30 |
| 1 | `output/crosscheck_milp_e1.json` | 28 | INFEASIBLE: 28 | 28 | 0.124 / 0.641 | 16.63 |
| 2 | `output/crosscheck_milp_e2.json` | 28 | INFEASIBLE: 28 | 28 | 0.205 / 0.642 | 15.45 |
| 3 | `output/crosscheck_milp_e3.json` | 28 | INFEASIBLE: 28 | 28 | 0.471 / 1.553 | 43.78 |
| 4 | `output/crosscheck_milp_e4.json` | 28 | INFEASIBLE: 28 | 28 | 0.302 / 1.515 | 26.94 |
| 5 | `output/crosscheck_milp_e5.json` | 28 | INFEASIBLE: 28 | 28 | 0.431 / 1.091 | 26.47 |
| 6 | `output/crosscheck_milp_e6.json` | 28 | INFEASIBLE: 28 | 28 | 0.128 / 0.295 | 9.57 |
| 7 | `output/crosscheck_milp_e7.json` | 28 | INFEASIBLE: 28 | 28 | 0.106 / 0.906 | 10.99 |

**Total: 224/224 INFEASIBLE; 0 feasible; 0 timeouts; 0 MILP solutions.** Both independent solvers agree on every one of the 224 cases.

## 6. Candidate validation

There were zero feasible CP-SAT or MILP solutions, so no candidate 2-cover, no profile computation on a candidate, no exact graph/geometric Aut computation on a candidate, and no known-orbit membership test beyond calibration arose. No `c4_solutions_e*.jsonl` file was created. The validation code in `solve_c4.py` (loads `{2:400}`, 100 distinct lines, balance, `geo.profile`, known `H_A`/`H_B`/`Y0_type` profile labels, membership in the 10,080-mask and old-1428 sets) would have run on every returned solution; its solution list is empty. **No new 2-cover, no trivial-stabilizer/asymmetric witness, and no Y0-disjoint or Y0-extending cover was found.**

## 7. Scope and honest limits

- Exact finite negative for the **eight explicit** point-semiregular projective-order-4 symplectic elements in the round-19 artifact and **all 28 actual short choices** of each (224 residual systems), with two independent solvers.
- All eight sampled elements have line type `2^4 4^98`. No element of line type `1^8 4^98` exists in the artifact, so none was tested. No claim is made over all `Sp(4,7)` order-4 elements or over conjugacy classes not represented; the eight were random transvection-word samples from round 19 and their conjugacy was not determined here. An order-4 element of a different line cycle type, if one exists, would require a separate run with its own short pool.
- No non-balanced selection (e.g. orbit weights other than all ones) and no invariant ansatz was tested. The negative does not say all order-4-related or all asymmetric 2-covers are absent; it says no 2-cover lies in these repaired balanced slices with two short lines.
- Calibration is only for the tracked known 10,080-mask normalizer-closure orbit (and its old-1428 subset); other catalogues were irrelevant here because no feasible candidate arose.
- No tracked files were edited and no commits were made. Everything lives under new `scratch/balanced-c4-round21/` (~6.5 MB including logs and per-cover calibration files; limit 150 MB).

## 8. Files, checksums, reproduction

```
scratch/balanced-c4-round21/
  README.md, REPORT.md
  src/common_c4.py                      shared verification/model/calibration code
  src/verify_elements_and_calibrate.py   recomputes cycle types and calibrates 10080 masks
  src/solve_c4.py                        CP-SAT residual solver and independent validation
  src/crosscheck_milp.py                 SciPy/HiGHS independent re-encoding
  src/build_summary.py                   strict aggregation + sha256 manifest
  output/elements_verified.json          matrices, cycle types, orbits, t-action
  output/calibration.json                full calibration histograms/patterns
  output/calibration_e{0..7}.tsv.gz      per-cover weight audit rows
  output/c4_pilot4_e0.json               4-choice pilot
  output/c4_e{0..7}_direct_results.json  all 224 CP-SAT case records
  output/crosscheck_milp_e{0..7}.json    all 224 HiGHS case records
  output/results_summary.json            machine-readable summary and totals
  output/sha256_manifest.txt             sha256 of output artifacts
  logs/*.log                             raw solver stdout
```

From the repository root (PowerShell):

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

`build_summary.py` re-reads every result file and asserts: 28 distinct choices per element, all CP-SAT statuses `INFEASIBLE`, all SciPy statuses 2, zero solutions, zero balanced known covers, so `results_summary.json` is cross-checked rather than hand-entered.
