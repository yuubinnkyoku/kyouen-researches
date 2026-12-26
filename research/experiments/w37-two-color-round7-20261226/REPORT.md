# Round 7 / task-24: direct coupled CP-SAT and two-colour local search for disjoint 2-cover pairs

**Outcome: NO CANDIDATE FOUND.** No disjoint pair X,Y of 100-line 2-covers of W(3,7)
was found. No local-search state reached E=0 and the CP-SAT run ended `UNKNOWN`.
This is a bounded negative search record, **not** a non-existence proof.
Work was confined to new scratch `scratch/two-color-round7/` (~2.4 MB); no tracked
file was edited, no commit/push was made.

## 1. Geometry and known-cover catalogue

* `geom.py` loads the tracked frame line system
  `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`
  (400 points, 400 isotropic lines of 8 points, each point on 8 lines, pairwise
  line intersections at most one point). `export_seeds.py` verified that the frame
  `lines` list is exactly `wplane.build(7)['iso_lines']` in the same order, so line
  indices are directly comparable with round-6 certificates and with `wplane`.
* Catalogue used for overlay seeds: 65 records of
  `w37-new2covers-round6-20261226/summary.json`, the round-5 candidates and tracked
  Y0, deduplicated by sorted line set and re-verified here (100 distinct lines,
  all 400 point loads = 2, profile recomputed). Result: **75 unique known covers**
  (`H_A` 49, `H_B` 15, `Y0_type` 11; Y0 included).
* Pairwise overlap over all C(75,2)=2775 pairs: minimum **2**, and exactly six pairs
  have overlap <=3, all involving Y0:
  * overlap 2: Y0 vs `lam5_r1_ten12_bestJ` (H_B), Y0 vs `lam5_r7_ten12_bestJ` (Y0_type);
  * overlap 3: four pairs Y0 vs `lam2_r4_ten12_bestJ`, `lam2_r8_ten16_bestJ`,
    `lam4_r4_ten12_bestJ` (H_A) and `y0_lam2_r3_bestJ` (Y0_type).
  No pair in this catalogue is disjoint (full histogram in `output/catalog_analysis.txt`).
  This is a statement about the 75 recorded covers only, not about all 2-covers.

## 2. Direct coupled CP-SAT (`cpsat_direct.py`)

Model (OR-Tools CP-SAT 9.15.6755): 800 BoolVars `x_l,y_l`, l=0..399.
For each point p: `sum_{l ni p} x_l == 2`, `sum_{l ni p} y_l == 2` (each 8 terms).
For each line l: `x_l + y_l <= 1` (disjointness). Redundant cardinalities
`sum_l x_l == 100`, `sum_l y_l == 100` (implied since each line has 8 points).
Symmetry break `x_0 == 1`.

Why `x_0 == 1` is existence-preserving: colour swap alone does **not** put an
unselected line 0 into X. However any disjoint pair selects some line l; the
symplectic group acts transitively on the 400 isotropic lines, so an automorphism
maps l to line 0 and preserves being a disjoint pair; swapping colours if needed
then gives line 0 in X. Transitivity was checked computationally in
`check_transitive.py`: BFS orbit of line 0 under the 400 transvections
`tau_v(x)=x+<x,v>v` (all 400 projective v, each a verified bijection on lines)
has size **400** (`output/transitivity.json`). Thus the restricted model is
satisfiable iff an arbitrary disjoint pair exists (it does not count orbits; it is
not used to restrict any candidate).

Run (`--tag direct_x0 --time 300 --workers 12 --seed 1`):

| quantity | value |
|---|---:|
| status | **UNKNOWN** |
| wall time | 300.239 s (limit 300 s) |
| workers / seed | 12 / 1 |
| conflicts | 921,543 |
| branches | 3,407,351 |
| propagations | 103,727,820 |
| restarts | 3,055 |
| deterministic time | 779.553 |
| best solution / bound | none / NA |

No FEASIBLE, no OPTIMAL, no INFEASIBLE. Hence this run says nothing about
existence or non-existence. Full solver console log: `output/cpsat_direct_x0_console.log`;
machine-readable summary reconstructed from it: `output/cpsat_direct_x0.json`.
(The fixed script no longer calls the nonexistent `NumPropagations` attribute; the
JSON record was parsed from the solver log after the run.)

## 3. Coupled two-colour local search (`twocolor.c`, `batch_local.py`, `plan_runs.py`)

State: each line has colour 0 (unselected), 1 (X), or 2 (Y); disjointness is
enforced by construction. Loads `LX(p), LY(p)` and
`E = sum_p [(LX(p)-2)^2 + (LY(p)-2)^2]`. E>=0 and **E=0 iff X,Y are disjoint
2-covers**; then sizes 100/100 follow automatically from 8-point lines.
Moves:
* `bal` mode, size-preserving: same-colour swap (a in C -> 0, b in 0 -> C), and
  cross-colour swap (a in X, b in Y -> exchange colours);
* `gen` mode additionally: add single unselected line to X or Y, remove a line,
  recolour a line between X and Y (these change the two sizes).
Delta tables (`rm`, `ad`) are rebuilt each iteration O(400*8); move deltas are O(1).
Tabu keys are (line,colour)-membership toggles, tenure random in `[tenure,2*tenure]`;
aspiration allows a tabu move below global best. Optional iterated perturbation
(kick) exists but was only used in the planned extra configs that did not launch.

Correctness checks (all in this scratch dir):
* `--verify-every` periodically rebuilds loads and E from the colour array and
  compares with the incrementally tracked E. No mismatch was logged in any run.
* Saved best states were independently recomputed by `geom.energy`:
  12/12 balanced-pilot best files matched their `bestE`; 3/3 smoke-test best files
  matched E=16. Every candidate, had one existed, would additionally be verified by
  `geom.check_state` (sizes 100, distinct indices, disjointness, point loads all 2).

Seeds and energies (`export_seeds.py`, `seeds_meta.json`, `pad_meta.json`):
* Overlay of two known covers with overlap k: for each shared line choose owner X
  or Y; the other colour loses that line. For the two overlap-2 pairs, eight
  variants have **E=16** (sizes 100/98, 99/99 or 98/100): e.g. X=Y0 valid and
  Y=`lam5_r1` minus its two shared lines (only 16 deficit incidences of unit cost).
* Exact neighbourhood at overlay E=16: for seed
  `ov_k02_Y0_frame__lam5_r1_ten12_bestJ__o00` (sizes 100/100/98) all 49,796 balanced
  moves have delta distribution {10:96, 12:1384, 14:9672, 16:27304, 18:1736,
  26:200, 28:1152, 30:1312, 32:5828, 34:1112}: no improving/zero balanced move.
  The 99/99 variants have one delta-0 balanced move and all others >=12. General
  single moves have delta 0 only for recolours moving the missing shared line into
  the deficient colour, giving a small zero-cost plateau between (100,98),(99,99),(98,100).
  Thus E=16 is a strict local minimum in `bal` mode or a zero-cost plateau; it is
  not a valid pair and cannot reach E=0 under size-preserving moves from sizes !=100/100.
* Balanced greedy completions to exactly 100/100 (adding only unselected lines to
  the deficient colours, random among near-minimal deltas): 744 padded seeds from
  overlays with E<=36, energies {24:1, 26:3, 28:15, 30:35, 32:42, 38:9, 40:8, 42:52,
  44:131, 46:117, 48:61, 50:9, 52:10, 54:25, 56:28, 58:58, 60:60, 62:50, 64:25, 66:5}.
  The E=24 seed is `pad_ov_k02_Y0_frame__lam5_r1_ten12_bestJ__o03_t02` (100/100).

Runs (all logs under `output/smoke/` and `output/pad_bal_pilot/logs/`):

| experiment | seeds / mode | budget | runs | best E | final E | result |
|---|---|---|---:|---:|---:|---|
| smoke `test_bal` | overlay E=16 (100/98), `bal`, ten20, seed7 | 8 s | 1 | 16 | 94 (46,336 iters) | no E0 |
| smoke `test_o01_bal` | overlay E=16 (99/99), `bal`, ten20, seed11 | 12 s | 1 | 16 | 88 (12,160 iters) | no E0 |
| smoke `test_o00_gen` | overlay E=16 (100/98), `gen`, ten20, seed11 | 12 s | 1 | 16 | 78 (10,368 iters) | no E0 |
| padded balanced pilot | 12 top E=24..28 seeds (100/100), `bal`, ten20, var8, seeds101..112 | 25 s each, concurrency12 | **12 completed** (24 planned) | **24** (10 runs; 2 ended at28) | 74..102 | no E0; best state recomputed E=24 |

Pilot detail (`output/pad_bal_pilot/results_parsed.json`, `pilot_parsed.json`):
9 of 12 runs improved the seed energy (from 26 or 28 down to 24); the seed already
at E=24 stayed at 24. Iterations 40,320..54,912; elapsed 25.02..25.43 s. All final
counts were 200/100/100. The runner crashed in `finalize` after the first completed
child due to a duplicate `label` keyword, so only the first 12 runs launched; the
runner bug was fixed in `batch_local.py`, but the remaining 12 extra-tenure/kick
configs were not rerun. The 12 completed logs were parsed into the JSON above.

**No run found E=0, no candidate file was produced, `CANDIDATES.jsonl` is absent.**
Lowest energies seen anywhere are the E=16 overlay *initial* states and the E=24
balanced state reached by tabu; neither is close to a verified pair (E=16 is a
near-overlay with missing incidences, E=24 is a padded balanced near-state).
Final E values 74..102 merely record tabu drift after leaving the low-energy seed
basin; they are not barriers or lower bounds.

## 4. Anchored single-colour tabu wave (`run_single.py`, `ls_single.c`)

As a complementary check, the tracked round-5 `ls.c` was copied read-only to
`ls_single.c` and compiled in this scratch dir. For each anchor R (a known 2-cover,
kept fixed as X) the program searches a 100-line set Y from the 300-line complement
of R using full-neighbourhood tabu with random restarts (3000 steps/round, tenure
from {8,12,16,20} by index, seeds 1000+37i). I(Y)=400 iff Y is a valid 2-cover
disjoint from R; for fixed valid X, total two-colour energy is E=2*(I(Y)-400).

One short wave was run: 10 catalogue records whose source was the round-5-only
set, 25 s each (one wave, concurrency13, wall 26.6 s; all 10 ran concurrently):

* `I(Y)` values: 414,416,417,419,420,420,424,424,425,427.
* Equivalent `E_total=2(I-400)`: 28,32,34,38,40,40,48,48,50,54.
* Best: anchor `general2_tabu_s3002_candidate` (H_A), tenure20, seed3479,
  I(Y)=414, E_total=28, 188,560 iterations in 25.01 s.
* **0 verified solutions**; every Y remained an invalid near-cover (I>400).
  This short wave did not reproduce the round-6 report's best I=407/E=14 obtained
  with different batches/budgets; only the values above are claimed here.

## 5. Honest limits

* No disjoint pair was found; no claim is made that none exists. CP-SAT status
  `UNKNOWN` supports neither side. The local searches are heuristic and bounded
  (8-25 s per run, 12 balanced runs + 3 smoke runs + 10 anchored runs); final
  energies are not lower bounds, and one E=24 local minimum says nothing global.
* The catalogue overlap minimum 2 concerns only the 75 recorded known covers.
* The E=16 overlay seeds are constructed near-covers, not search successes; the
  lowest energy actually *reached from a 100/100 balanced seed* was E=24.
* The CP-SAT symmetry break is valid for existence via verified Sp(4,7) line
  transitivity; only the restricted model with x_0=1 was run. UNKNOWN on it is
  not evidence about the unrestricted model.
* Fixed-Y0 disjoint search (imposing Y0 as X or forbidding it) was not rerun here;
  prior rounds' fixed-Y0 results are separate evidence and not claimed by this run.

## 6. Reproduction / files (relative to `scratch/two-color-round7/`)

```
python check_transitive.py
python export_seeds.py
python plan_runs.py pad_bal_pilot 25
python batch_local.py --manifest manifest_pad_bal_pilot.json --concurrency 12 --tag pad_bal_pilot
python run_single.py --seconds 25 --concurrency 13 --tag single_anchor_tabu --only round5 --tenure-list 8,12,16,20
python cpsat_direct.py --tag direct_x0 --time 300 --workers 12 --seed 1
python geom.py > output/catalog_analysis.txt
```

* `geom.py`, `export_seeds.py`, `check_transitive.py`: geometry/catalogue/seeds/transitivity.
* `twocolor.c`, `twocolor.exe`: coupled engine (`gcc -O3 -march=native -funroll-loops -o twocolor.exe twocolor.c -lm`).
* `batch_local.py`, `plan_runs.py`, `manifest_pad_bal_pilot.json`, `pad_meta.json`, `seeds_meta.json`: pilot.
* `ls_single.c`, `ls_single.exe`, `run_single.py`: anchored single-colour wave (copy of tracked `w37-local-2covers-round5-20261226/ls.c`; tracked file untouched).
* `cpsat_direct.py`, `output/cpsat_direct_x0_console.log`, `output/cpsat_direct_x0.json`: direct CP-SAT.
* `output/summary.json`: aggregated machine-readable statuses/counts/energies.
* `candidates/NONE.md`: explicit record that zero candidates were found; no `CANDIDATES.jsonl` exists.
* `output/smoke/`, `output/pad_bal_pilot/`, `output/single_anchor_tabu/`: logs and parsed results.
