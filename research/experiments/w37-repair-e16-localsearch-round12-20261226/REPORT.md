# Round12 scratch: local-search repair of E=16 near-halves over all 400 lines (task-52)

**Bottom line.** Full-neighbourhood tabu search over all 400 isotropic lines repairs
the E=16 near-halves into valid 2-covers very readily: **186 distinct valid 2-covers**
(100 distinct lines, every one of 400 points at load exactly 2) were found from 328
short runs (≤25 s each, 16 threads). **None is new.** All 186 have one of the three
known skew-histogram profiles — **H_A 136, H_B 30, Y0_type 20** — and **every one is an
Sp-transport of the reconstructed known1428 pseudo-involution family**: 0/186 are
direct members, but random symplectic-transvection walks from **186/186** covers hit
the known1428 set within 2,000,000 steps (minimum 47, median 68,301, maximum 827,518).
Consequently every repaired cover is an existing-orbit cover (invariant under a
conjugate of the pseudo-involution, so its stabilizer is nontrivial; none is
asymmetric). No new profile, no new orbit, no Y0-disjoint cover, no overlap Y0 ≤ 3.
No tracked file was edited and no commit was made; all files are new in this scratch
directory.

## 1. Inputs verified

`export_data.py` builds `geom.txt` from tracked `wplane.build(7)["iso_lines"]`:
400 lines of size 8, each point on 8 lines, 11,200 intersecting line pairs, pairwise
intersection at most 1. From tracked round11 `gen2_quick_low.json` / `r9_quick_low.json`
it verified all E=16 records and wrote `candidates_E16.json` / `cands_E16.txt`:

| set | E=16 candidates | note |
|---|---:|---|
| r9 | 10 | |
| gen2 `NEW_ONLY_vs_known383_and_round9_76` | 77 | class60 50, class111 11, class116 10, class134 6 |
| gen2 `round9_profile_match` | 69 | class37 |
| **total** | **156** | |

For all 156, the stored `H` is 100 distinct lines, a subset of the stored 200-line
cover `C`, with loads `{1:16, 2:368, 3:16}`. With fixed |S|=100 the quadratic energy
`P = Σ_p (load_p−2)^2` and `D = Σ_p |load_p−2|` are both **32** (round11's
`E_pos = Σ max(load−2,0) = 16`; D=2E_pos). Each `C` was verified to have loads
`{4:400}` (valid m=4 cover).

## 2. Energy and landscape

`P = 0` iff every load is 2 (valid 2-cover). Since `Σ_p load_p = 800`, the
pair-intersection count is `I(S) = Σ_p C(load_p,2) = (Σ_{a∈S} deg_S(a))/2 = P/2 + 400`;
so `P=0 ⇔ I=400`. Move: swap selected line `a` for unselected line `b`; with
`deg_S[v]` = selected lines meeting `v`, `ΔI = −deg_S[a] + deg_S[b] − [a~b]`, O(1)
per move and O(1) per candidate via incremental `deg_S`.

`explore.py` found that **H0 is a strict single-swap local minimum for all 156
candidates**: the best of the 100×300 swaps has `ΔP = +8`, attained by 288 moves;
greedy steepest descent takes 0 steps and ends at P=32. Any repair must therefore
climb first; plain descent is useless from H0. This is the opposite of round10's
worse H0 (D=64), where descent lowered P to 48.

## 3. Search engine and runs

`repair_ls.c` (OpenMP, 16 threads) implements tabu search on `I` over arbitrary
100-line subsets of the 400 lines: each iteration evaluates all 100×300 swaps,
chooses the best non-tabu move (random tie-break), tabu tenure `ten + rand(ten+1)`
on the removed line and `ten/2` on the added line, aspiration if a move improves the
global best. `ΔP = 2ΔI`, and every run's final best set is re-evaluated from scratch
in C (drift check) and independently in Python (`validate_covers.py`). A simulated
annealing mode is also implemented but was not needed. `repair_ls.exe` was compiled
with `gcc -O3 -march=native -funroll-loops -fopenmp`.

Both runs start from H0: run 0 with no perturbation, run 1 after 8 random swaps.
Tenures cycle through {8,12,16,20}; stagnation limit 5,000,000 iterations (no
stagnation restart triggered in these short runs). A found run stops at its first
P=0 state.

| run | candidates × restarts | secs/task | seed | wall | tasks | tasks found | distinct valid 2-covers |
|---|---|---:|---:|---:|---:|---:|---:|
| pilot1 | 8 × 2 | 25 | 20261226 | 25.54 s (26.3 s incl. start) | 16 | 8 | 8 |
| mass1 | 156 × 2 | 20 | 2026122701 | 268.32 s | 312 | 178 | 178 |
| **total** | | | | | **328** | **186** | **186** |

Pilot and mass masks are completely disjoint (0 common masks). Mass1 alone is the
178-cover snapshot the root inspected: H_A 132, H_B 27, Y0_type 19; its 178/178
walk hits had max step 599,833. The final combined set is 186 covers (below).

Repair yield:
* 134 of 156 candidates produced at least one valid 2-cover: 131 of 156 in mass1
  alone, and the pilot run added 3 candidates that mass1 did not hit (7 of its 8
  pilot candidates hit).
* By group (same counts for mass1 and combined unless noted):
  * r9 (10 candidates): 8 with ≥1 hit; 12 distinct covers.
  * gen2 NEW_ONLY (77): **67 with ≥1 hit; 97 distinct valid 2-covers** (mass1 alone:
    64 candidates, 89 found tasks).
  * gen2 class37 (69): 59 with ≥1 hit; 77 distinct covers.
* 22 candidates had no hit in these short runs (`results_summary.json` lists them).
  For the 134 non-found mass1 tasks the best P reached was 14 (22 tasks), 24 (102),
  32 (10); these are heuristic upper bounds only.
* Found tasks: median 55,106 iterations (mass1; min 234, max 160,840), pilot median
  30,115 (min 337, max 91,219); elapsed ≤ 21.8 s. Yields were similar for unperturbed
  and 8-swap-perturbed starts (mass1: 95 vs 83 found tasks).

## 4. Independent validation and exact profiles

`validate_covers.py` re-verifies every found set against `geom.txt` (= wplane
geometry): 100 distinct lines, 100 distinct masks, all 400 point loads exactly 2.
The induced line-intersection graph on the 100 lines is 8-regular with 400 edges in
every case. The skew histogram is taken over all C(100,2)−400 = 4550 nonadjacent
pairs of their number of common neighbours in S. Known profiles:
H_A `{0:2356,1:1664,2:456,3:72,4:2}`, H_B `{0:2296,1:1744,2:476,3:32,4:2}`,
Y0_type `{0:2422,1:1592,2:416,3:104,4:16}`.

| profile | all 186 | pilot1 | mass1 only | overlap Y0 | overlap source C | added outside C | overlap H0 |
|---|---:|---:|---:|---|---|---|---|
| H_A | 136 | 4 | 132 | 13..40 | 31..64 | 36..69 | 12..39 |
| H_B | 30 | 3 | 27 | 14..38 | 34..63 | 37..66 | 14..39 |
| Y0_type | 20 | 1 | 19 | 16..40 | 41..75 | 25..59 | 16..41 |
| **new/other** | **0** | 0 | 0 | | | | |

Overall overlap_Y0 is 13..40 (no cover with overlap ≤3, none disjoint from Y0, none
equal to Y0). Every repaired cover changes 25..69 lines of its source cover C
(|H∩C| = 31..75) and keeps 12..41 of its H0 lines, i.e. these are genuine moves away
from the split inside C into the known 2-cover sea, not near-copies of a known cover.
`all_found.json` has every record with `H`; `validated_covers.json` adds profile,
overlaps and `mask_hex`.

## 5. Orbit classification: all existing

**Reconstruction.** `reconstruct_known1428.py` is a path-adapted scratch copy of
tracked `w37-anchored2-round9-20261226/pseudo1428.py`: it expands the 1428
`solution` bit strings of tracked
`w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log` using
tracked `quotient.model_for("B_pseudo", …, side="lines")`. Result
(`pseudo1428_masks.json`): model lines 400, variables 204, solutions 1428, unique
1428, all verified, quotient ordering identical to wplane ordering; profiles
H_A 586, H_B 428, Y0_type 414; overlap Y0 9..45. This matches round10's independent
reconstruction exactly.

**Direct membership.** 0 of the 186 masks occur literally in known1428
(`prep_membership.py`).

**Random Sp walk.** `build_transvections.py` materialises the 2400 transvection
permutations on the 400 lines via tracked `orbit_search.build_orbit_tools()`
(2,400×400 uint16; each a verified symplectic permutation; saved as
`transvections_2400x400.npy` and raw `transvections.bin`). `spwalk.c` starts at each
of the 186 covers, applies one uniformly random transvection per step, and tests
exact 400-line set membership against the 1428-mask hash table (7×uint64 bitset
compare). It stops at the first hit.

* **186/186 covers hit known1428 within 2,000,000 steps.**
* Hit step: min 47, p10 9,312, median 68,301.5, p90 236,426, **max 827,518**;
  118 hits at ≤100,000 steps, 2 at >500,000 (`spwalk_all.tsv`, `orbit_membership.json`).
* Every final mask printed at a hit was re-checked in Python: 186/186 are in
  known1428; the first 20 were also re-verified to be valid 2-covers.
* Negative controls: 12 random 100-line sets (not covers) walked for 2,000,000 steps
  each produced 0 hits (`spwalk_control.tsv`), as expected since transvections
  preserve the 2-cover property and the hash test is exact.

**Conclusion.** For every repaired cover H there is a symplectic product g and
K ∈ known1428 with g(H)=K. H is therefore a symplectic image of a known
B_pseudo-invariant cover: existing orbit family, not new. Moreover
`g⁻¹ B_pseudo g` is a nonidentity stabilizer element of H, so none of the 186 is
asymmetric. The known-profile verdict and the orbit verdict agree.

## 6. Honest limits

* All statements about hits are bounded heuristic results over the tested runs
  (328 short tabu tasks); no exhaustive claim over 2-covers or repairs.
* 22/156 E16 candidates yielded no P=0 in these runs; several stalled at best P=14
  or 24. They were not run longer (lead asked to stop new restarts). No
  infeasibility is implied.
* The walk result is positive orbit-membership evidence for all 186; no probabilistic
  no-hit inference was needed. Walks were run for 2M steps only because every cover
  already hit.
* No new-profile cover, no asymmetric cover, no Y0 overlap ≤3, no Y0-disjoint cover.
  The E16→2-cover repair basin appears to be entirely inside the known
  pseudo-involution Sp-orbit family.

## 7. Reproduce

```powershell
$d = 'scratch/repair-e16-localsearch-round12'
python "$d/export_data.py"                     # geom.txt, candidates_E16.json
python "$d/explore.py"                         # H0 local-minimum landscape
gcc -O3 -march=native -funroll-loops -fopenmp -o "$d/repair_ls.exe" "$d/repair_ls.c" -lm
python -c "..."                                 # writes cands_E16.txt (see export/README order)
& "$d/repair_ls.exe" tabu "$d/geom.txt" "$d/cands_E16.txt" 20 2 8,12,16,20 5000000 2026122701 0,8 16 > "$d/mass1.tsv" 2> "$d/mass1.err"
python "$d/validate_covers.py" pilot1_found.json mass1_found.json   # -> validated_covers.json
python "$d/reconstruct_known1428.py"           # pseudo1428_masks.json (1428)
python "$d/build_transvections.py"             # transvections_2400x400.npy (nb: run before raw conversion)
python -c "import numpy as np; np.load('$d/transvections_2400x400.npy').astype('<u2').tofile('$d/transvections.bin')"
gcc -O3 -march=native -funroll-loops -fopenmp -o "$d/spwalk.exe" "$d/spwalk.c"
python "$d/prep_membership.py"                 # known1428_hex.txt, covers_hex.txt, direct membership
& "$d/spwalk.exe" "$d/transvections.bin" "$d/known1428_hex.txt" "$d/covers_hex.txt" 2000000 20261227 16 > "$d/spwalk_all.tsv" 2> "$d/spwalk_all.err"
python "$d/summarize.py"                       # results_summary.json
```

`mass1_found.json` / `mass1_tasks.json` are parsed from `mass1.tsv`; `all_found.json`
combines the 8 pilot and 178 mass records. Scratch total is a few MB (well under
150 MB); only new files in this directory.
