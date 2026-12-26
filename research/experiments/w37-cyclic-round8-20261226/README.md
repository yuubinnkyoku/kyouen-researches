# cyclic-round8 (task-33)

Cyclic-subgroup (`H=<g>`) orbit seeds in `Sp(4,7)` acting on the 400 lines of
`W(3,7)`, then exact bounded repair of the best near-cover. Scratch only; no
tracked edits/commits. **No valid (loads all 2) cover was found, hence no new
profile, no asymmetric witness, and no Y0-disjoint cover.**

## Files

* `common.py` - geometry + 2400 tracked transvection permutations (cache),
  random product `g`, cycle/orbit decomposition, point-contribution matrix,
  subset-sum-100 precheck, profile classification against H_A/H_B/Y0type.
* `stage1_scan.py` - HiGHS/scipy `milp` over orbit binaries `x_o in {0,1}`:
  total size 100, `d_p >= load_p-2`, `d_p >= 2-load_p`, minimize `sum d_p`.
* `supplement_excess.py` - replay hard pilot cases with tighter excess form
  `E=sum max(0,load-2)`, defect `=2E` (exact because total load is 800).
* `repair.py` - CP-SAT exact bounded repair: `r_l` removals in seed,
  `a_l` additions outside seed, point equations `load0 - sum r + sum a = 2`,
  `sum r = sum a = t`; minimize `t` with `t <= tmax`. Infeasible means no valid
  2-cover at Hamming distance `<= 2*tmax` from this seed.
* `output/pilot_raw.jsonl`, `output/pilot_summary.json` - all 28 pilot records,
  full g maps (int16 base64) and orbit-union witnesses.
* `output/pilot_repair_idx11_*`, `output/pilot_repair20_idx11_*` - repair logs.
* `output/supplement_excess_resolves.json` - re-solve metrics.

## Pilot scan (seed 20261226)

28 generators: 6 single transvections, 10 products of two random
transvections, 12 random products of 3..20 transvections. Mixing walk; this is
a small stochastic sample, not a conjugacy-class census. Every g was checked
for a subset of line-orbit sizes summing to 100 before invoking the MILP.
Original MILP time limit 3 s/sample (installation overhead excluded).

Aggregate: 6 generators had no orbit-size subset summing to 100 (orders 7,24,28,56);
22 were solved. 11 finished optimal, 11 hit the 3 s limit. Optimal L1 defects:
`{14: 1, 52: 1, 100: 1, 140: 8}`. The supplement re-solve (3 s each, same
stored g) additionally proved four order-21 cases optimal at defect 126 and
re-confirmed defect 100 for the order-25 case; no re-solve reached defect <= 16
except reproducing the one defect-14 seed.

| idx | kind / steps | order | orbit sizes (count) | MILP status | defect | result |
|---:|---|---:|---|---|---:|---|
| 0..5 | single transvection | 7 | 7:56, 1:8 | optimal (6/6) | 140 | near, loads 0:28,1:14,2:344,7:14 |
| 6,15 | pair of transvections | 14 | 14:24, 7:8, 1:8 | optimal | 140 | near |
| 7 | pair | 3 | 3:128, 1:16 | TL 3 s | 202 obs | not repaired |
| 8 | pair | 8 | 8:42, 4:16 | optimal | 52 | near |
| 9,14,23 | pair / random 12 | 6 | 6:56, 3:16, 1:16 | TL 3 s | 106 / 148 / 138 obs | not repaired |
| 10,13 | pair | 7 | 7:57, 1:1 | skipped | - | no subset sums to 100 |
| **11** | **pair** | **7** | **7:55, 1:15** | **optimal** | **14** | **best; attempted repair** |
| 12 | pair | 4 | 4:84, 2:32 | TL 3 s | 88 obs | not repaired |
| 16 | random 7 | 21 | 21:18, 7:1, 3:4, 1:3 | TL 3 s | 168 obs (re-solve opt 126) | not repaired |
| 17 | random 8 | 8 | 8:42, 4:16 | TL 3 s | 128 obs | not repaired |
| 18 | random 9 | 21 | 21:18, 7:1, 3:4, 1:3 | TL 3 s | 264 obs (re-solve opt 126) | not repaired |
| 19 | random 20 | 4 | 4:98, 2:4 | TL 3 s | 200 obs | not repaired |
| 20 | random 10 | 25 | 25:16 | optimal | 100 | near, loads 1:50,2:300,3:50 |
| 21 | random 3 | 56 | 56:6, 28:2, 4:2 | skipped | - | no subset sums to 100 |
| 22 | random 6 | 21 | 21:18, 7:1, 3:4, 1:3 | TL 3 s | 180 obs (re-solve opt 126) | not repaired |
| 24 | random 12 | 24 | 24:16, 8:1, 6:1, 1:2 | skipped | - | no subset sums to 100 |
| 25 | random 8 | 7 | 7:57, 1:1 | skipped | - | no subset sums to 100 |
| 26 | random 12 | 21 | 21:18, 7:1, 3:4, 1:3 | TL 3 s | 206 obs (re-solve opt 126) | not repaired |
| 27 | random 6 | 28 | 28:14, 7:1, 1:1 | skipped | - | no subset sums to 100 |

"obs" = best incumbent from a time-limited run; rounded witness not certified
minimal (HiGHS `d_p` variables can have slack at timeout; the independent
load-defect is at most the reported objective). 3 s wall time per MILP excludes
Python/model-building overhead.

### Defect 0 / profile audit

* Defect-0 H-invariant orbit unions: **none** (0 among all optimal runs; no
  time-limited run ever had a valid incumbent).
* Valid 2-covers (100 distinct lines, every point load 2): **0**.
* Therefore profile labels, new-profile flags, asymmetric witnesses and
  Y0-disjoint flags are all **0**. No histogram outside H_A/H_B/Y0type was
  observed simply because no valid cover was produced.
* The closest seed still has 7 points at load 1 and 7 at load 3, not a cover.

## Best seed and exact bounded repair (idx 11)

Order-7 pair of transvections, orbit-size histogram `{1:15, 7:55}`, 70 orbits.
Unique optimum defect 14 (`sum d=14`, dual bound 14): load histogram
`{1:7, 2:386, 3:7}`, total size 100, H-invariant. Overlap with Y0 = 26.
`sha256_sorted_csv=96c7844890b5ac104c6cb0324666eddfb16f30d8bdb7f6fea8c8eaf9b557d22c`.

Let `S0` be this seed. Overloaded points `O={32,119,185,209,275,348,365}` and
underloaded `U={30,117,188,210,274,345,367}`. Manual t=1 analysis: the unique
isotropic line containing `O` is line 230 and it lies in `S0`; the unique line
containing `U` is line 216 and it also lies in `S0` (the two lines meet at
point 95). A t=1 repair would need to remove line 230 and add a line outside
`S0`, but the only candidate is already present, so t=1 is impossible.

CP-SAT (`repair.py`, 8 workers, seed 1, optimize t=sum removals):
* `tmax=8` (Hamming <= 16): **INFEASIBLE**, 0.169 s.
* `tmax=20` (Hamming <= 40): **INFEASIBLE**, 8.438 s.

Both are exact INFEASIBLE statuses, so this best cyclic seed has **no valid
2-cover within 40 line toggles** (no repair with <= 20 removals and <= 20
additions). This is a bounded negative only, not a global nonexistence result.

## Limits / honest assessment

* Timeboxed pilot: only 28 generators, 3 s MILP limits; no claim about all
  cyclic subgroups or their conjugacy classes. Orders seen include
  3,4,6,7,8,14,21,24,25,28,56; many random products collapsed onto few
  orbit-size signatures (order21/25), so effective diversity is small.
* No valid cover, no asymmetric candidate, no new profile, no disjoint pair.
* The only small-defect optimum (14) is far from repairable within 40 toggles
  by exact CP-SAT; larger-defect incumbents were not sent to repair because
  they are far above the small-defect threshold. The excess re-solve gives
  additional lower bounds but is still time-limited on 6 cases.
* `cache/tools.npz` and `__pycache__` are cleaned; rerunning rebuilds the
  2400-permutation cache in ~25 s from tracked `orbit_search.py`.
