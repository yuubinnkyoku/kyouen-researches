# Round18 / task-84 report — unseeded C/OpenMP local search on the fixed-Y0 residual

**Bottom line: NO WITNESS FOUND (bounded heuristic, not a negative proof).**
Across 400 independent unseeded tabu tasks (16 threads, ~190 s total wall,
25,847,104 accepted swaps evaluated with exact incremental energy), 64 SA tasks
and 4096 steepest-descent restarts, the residual energy never reached 0:
minimum `E=16` (6 tabu tasks), zero `E=0` states, zero valid residual covers.
The E=16 states are highly structured: every one has residual loads 1 on the
8 points of Y0 line **103** and 3 on the 8 points of Y0 line **117** (3 tasks)
or the reverse orientation (3 tasks). Lines 103 and 117 are exactly the two
overlap lines of the tracked symplectic image `M2(Y0)` whose free part `Zfree`
is the best known near-cover (K3290/K3292). Two E=24 states even contain all
98 lines of `Zfree` plus 2 free lines. This identifies the local-search
attractor but does not prove that no disjoint 2-cover exists.

No tracked file was edited, no commit was made, nothing outside
`scratch/y0-new-round18/` was written. No SAT/CP-SAT was run (per lead cutoff).

## 1. Instance audit (`prepare.py`)

Read-only tracked inputs: `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`
and `research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`.

* 400 points / 400 isotropic lines of W(3,7), each line 8 points, each point on
  8 lines; any two distinct lines meet in at most one point; Y0 list in
  `frame_data.txt` equals `dual_q7_m2.json`; Y0 = 100 distinct lines with loads
  `{2:400}` (`AUDIT OK`).
* Free ground set = 300 lines outside Y0; each point lies on exactly 6 free
  lines; induced free-line intersection graph is 40-regular with 6000 edges.
* Residual target: choose **100 of the 300 free lines** with residual load
  exactly 2 at every point. This is exactly a 2-cover disjoint from Y0, i.e. an
  m=4 cover containing Y0. Outputs are disjoint from Y0 by construction.
* `problem.txt` stores the 300x8 free lines and 400x6 point incidences;
  `free_to_orig.json` maps local free ids to tracked line ids.

## 2. Engine (`ls.c`, gcc 15.2 `-O3 -march=native -funroll-loops -fopenmp`)

State = 300-bit `sel`, always exactly 100 selected free lines. Energy
`E = sum_p (load_p-2)^2`. With `I=sum_p C(load_p,2)` and `sum_p load_p=800`,
`E = 2*I - 800`; E is even and `E=0` iff every load is 2.

* Exact O(1) move delta from `deg[x]=sum_{p in x} load_p`:
  `dE = 2*(8 - deg[a] + deg[b] - adj(a,b))` for swapping selected `a` for
  unselected `b`. On acceptance only the affected points and the 6 free lines
  through each are updated incrementally (~96 integer ops).
* Full-neighbourhood scan `100 x 200 = 20,000` candidates per step; steepest
  non-tabu move with aspiration (`E+dE < bestE`); random reservoir tie-break;
  tabu tenure `U[tmin,tmax]` placed on both moved lines (expiry `step+1+ten`);
  every `E=0` state is rechecked by full recomputation before printing `HIT`.
* **Selftest** (`ls.exe selftest 8 0 2026122618`): 400,000 random swaps, after
  **every** move full recompute of loads, `deg`, energy, `E=2I-800` and mask:
  `SELFTEST_OK`.
* Unseeded starts: every task does its own partial Fisher-Yates shuffle of
  `0..299`, takes the first 100; xorshift64* seeded from `seed0` and task index.
  No known cover, Y0 partial structure or warm start is used.
* Modes: `tabu` (primary), `sa` (Metropolis random-swap SA, geometric
  `T0->T1` cooling, fresh random state each cycle), `descent` (steepest
  single-swap descent from a random start to a local minimum).

## 3. Results

All `TASK` best masks were independently re-parsed in Python from the tracked
geometry (`analyze.py`): every one is 100 distinct free lines, no Y0 bit, and
its recomputed `E` equals the reported `bestE`. Total 464 tabu/SA best states
plus 4096 descent minima validated; all task rows are in `results_all.json`.

| run | mode / config | tasks | per-task budget | wall s | E0/HIT | min E |
|---|---|---:|---:|---:|---:|---:|
| `pilot_tabu.tsv` | tabu tenure 8-12 | 32 | 3 s | 6.06 | 0 | 24 |
| `pilot_ten_*.tsv` | tabu, 7 tenures 6-8..32-48 | 7x16=112 | 4 s | ~28 | 0 | 16 |
| `main_tabu_8_12.tsv` | tabu tenure 8-12 | 128 | 8 s | 65.37 | 0 | 16 |
| `main_tabu_10_14.tsv` | tabu tenure 10-14 | 128 | 8 s | 66.21 | 0 | 16 |
| `sa_pilot_T12.tsv` | SA T0=12 T1=0.2 cycles=2 | 64 | 5 s | 21.90 | 0 | 32 |
| `pilot_descent.tsv` | steepest descent to local min | 4096 restarts | - | 1.67 | 0 | 64 |

**Tabu totals: 400 tasks, 0 HITs, min E=16, 25,847,104 accepted steps,
2599.2 task-CPU-s, 16 threads; best-state histogram:**

| E | 16 | 24 | 26 | 32 | 34 | 36 | 38 | 40 | 42 | 44 | 46 | 48 | 50 | 52 | 54 | 56 | 58 | 60 | 62 | 64 | 66 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tasks | 6 | 27 | 3 | 18 | 4 | 8 | 3 | 53 | 22 | 38 | 50 | 69 | 34 | 29 | 10 | 5 | 7 | 5 | 5 | 3 | 1 |

399 of the 400 tabu tasks ended with distinct best masks; only one mask was
reached as best by two tasks (the E=16 profiles repeat, masks differ).

Tenure pilot (16 tasks x 4 s each, min E / mean best E):
6-8: 32/41.0; 8-12: 16/41.4; 10-14: 16/41.6; 12-18: 24/48.5;
16-24: 40/51.2; 24-32: 24/52.4; 32-48: 56/61.0. Short tenures 8-14 are best;
high tenures are clearly worse. Two longer 8 s sweeps reproduced the same
minimum 16 and almost identical distributions.

**SA pilot:** 64 tasks, 0 hits, min E=32, best-E histogram
`{32:3,42:3,44:3,46:2,48:12,50:14,52:10,54:10,56:4,58:3}`; 343,147,805
accepted swaps. Under this single short schedule SA was weaker than tabu.

**Greedy descent local-minima histogram:** random starts have mean E=523.91
(range 414-636; hypergeometric variance of each point load matches 6 draws
from 100-of-300, mean total 400*1.311=524.4). Single-swap steepest descent
gets stuck at local minima E=64..134, mean **98.75**, min 64 (4096 restarts,
177,154 steps; full histogram in `results_summary.json`). Tabu escapes these
high minima and reaches E~16-50, but never E=0.

## 4. Profile of the low-energy states and link to the overlap-2 seed

`inspect_low.py`, `near_basin.py` (read-only use of tracked
`w37-near-repair-overlap2-20261226/geom.py` only to apply `M_O2`; Zfree was
re-verified here as 98 free lines with loads 1 on 16 points D and 2 elsewhere).

* **All six E=16 best states** have load histogram `{1:8, 2:384, 3:8}`.
  In every case the 8 load-1 points are exactly the points of tracked Y0 line
  `103` and the 8 load-3 points are exactly the points of tracked Y0 line
  `117`, or vice versa:
  `L103 = [14,85,140,188,236,284,332,380]`,
  `H117 = [16,86,143,200,208,265,322,372]`; `L103 union H117 = D`, the
  deficit support of the tracked overlap-2 free seed `Zfree` (M2(Y0)\Y0).
  Orientation counts: low=L103/high=H117 in 4 tasks (pilot tenure8-12 task0,
  main8_12 tasks107/121, main10_14 task76); reverse in2 tasks
  (pilot10-14 task9, main10_14 task23). Best single-swap delta from these
  states is +10, so they are strict single-swap local minima.
  Their overlaps with Zfree are 16,16,16,22,22,50 (mean23.7), so they are
  *not* Hamming-near supersets of Zfree; they share its defect support.
* **All 27 E=24 best states** have `{1:12, 2:376, 3:12}`; support sets are
  not lines in general. Overlap with Zfree ranges 2..98 (mean32.4; random
  expectation 100*98/300~32.7). Two of them (`main_tabu_8_12` task53 and
  `main_tabu_10_14` task38) have overlap **98**: they are literal supersets
  `Zfree + 2 free lines` (E=24). This matches the tracked exhaustive result
  that the best 100-line superset of Zfree has L1=24.
* Higher-energy best states have overlap with Zfree clustered around 31-33
  (random-like), min2 max98 overall; no state has E=0.

Interpretation (hypothesis, not proof): unseeded tabu on the residual falls
into a structured low-energy basin whose floor is E=16 with defects aligned to
the two skew Y0 lines 103/117 of the M2 near-cover; the two literal Zfree
supersets at E=24 show the overlap-2 near-cover basin is also reachable. Both
are consistent with the tracked certified lower bound that no cover exists
within <=40 edits of the Zfree seed (K3292). A disjoint cover, if it exists,
was not reached by any of these trajectories.

## 5. Honest limits

* This is bounded stochastic local search, not an exhaustive census and not an
  UNSAT proof. Zero hits does not prove that no 2-cover disjoint from Y0
  exists; it only says none was found in ~190 s wall / 16 threads (~2600 CPU-s
  tabu plus SA) under these schedules and restarts. A rare solution basin could
  be missed.
* Only short-tenure tabu (best 6-14), one SA schedule (T0=12,T1=0.2,2 cycles)
  and greedy descent were run. No parallel tempering, large-neighbourhood
  exact repair, 2-swap/k-opt, or SAT/CP-SAT was run in this round (lead cutoff;
  explicitly no SAT).
* E=16/E=24 defect-support findings are observations on the observed best
  masks; no claim is made that no other low-energy family exists.
* The task asked to report min energies, minima histograms and restarts if no
  E0; done. No E0 line list/hex certificate exists to deliver.

## 6. Files (all new, under `scratch/y0-new-round18/`, ~1.3 MB)

* `prepare.py`, `problem.txt`, `free_to_orig.txt`, `free_to_orig.json` — audited residual build.
* `ls.c`, `ls.exe` — local-search engine (`selftest`, `tabu`, `sa`, `descent`).
* `analyze.py`, `analyze_all.log`, `results_all.json` — independent mask validation / per-run stats.
* `inspect_low.py`, `geom_probe.py`, `near_basin.py`, `near_basin.json` — low-energy defect and Zfree analysis.
* Raw TSV outputs: `pilot_tabu.tsv`, `pilot_ten_{6_8,8_12,10_14,12_18,16_24,24_32,32_48}.tsv`,
  `main_tabu_8_12.tsv`, `main_tabu_10_14.tsv`, `sa_pilot_T12.tsv`, `pilot_descent.tsv` (+ `.err`).
* `results_summary.json` — machine-readable aggregate.
