# RUNS.md — every run, its exact command, its wall time and its node count

Machine: Windows 11, Git Bash, Python 3.12.13 (numpy 2.5.1, scipy 1.18.0), gcc 15.2.0
(`-O2 -march=native`), 16 logical cores.  Wall times are `clock()` (CPU) for the C engines
and wall time for the Python drivers.

Node counts are **branch nodes of the search tree**. A run is *complete* when the whole tree
for that (sub)problem was visited; `--first` runs and capped runs are not complete and are
marked so (the `complete` field of every JSON is trustworthy: it is false for `--first`
runs since the `search_fast.c` fix, and false when a node or time cap fired).

## 0. Geometry

| command | time | result |
|---|---|---|
| `python w37.py` | 1.4 s | q=3: 40/40/4/4, q=5: 156/156/6/6, q=7: 400/400/8/8, all pair checks |

## 1. Calibration (`bash run_calibration.sh`)

| command | nodes | wall | solutions | complete |
|---|---|---|---|---|
| `./search_fast data/w3_3.inc 0` | 1 | 0.00 s | 1 | yes |
| `./search_fast data/w3_3.inc 1` | 17 | 0.00 s | 0 | yes |
| `./search_fast data/w3_3.inc 2` | 805 | 0.00 s | 432 | yes |
| `./search_fast data/w3_3.inc 3` | 17 | 0.00 s | 0 | yes |
| `./search_fast data/w3_3.inc 4` | 2 | 0.00 s | 1 | yes |
| `./search data/w3_3.inc {0..4}` (reference engine) | 1,17,805,17,2 | 0.00 s | same | yes |
| `python pyref.py data/w3_3.inc 1` | 59 | 0.01 s | 0 | yes |
| `python pyref.py data/w3_3.inc 3` | 59 | 0.01 s | 0 | yes |
| `python pyref.py data/w3_3.inc 0` | 1 | 0.00 s | 1 | yes |
| `python pyref.py data/w3_3.inc 4` | 1 | 0.00 s | 1 | yes |
| `./search_fast data/w3_5.inc 0/1/5/6` | 1 / 517 / 517 / 2 | 0.01 s | 1 / 0 / 0 / 1 | yes |
| `./search_fast data/w3_5.inc 4 --first` | 1 830 | 0.02 s | ≥1 | no |
| `./search_fast data/w3_5.inc 2 --first` | 13 385 | 0.49 s | ≥1 | no |
| `./search_fast data/w3_5.inc 3 --first` | 8 055 | 0.34 s | ≥1 | no |
| `./search_fast data/w3_7.inc 0` | 1 | 0.00 s | 1 | yes |
| `./search_fast data/w3_7.inc 1` | 29 610 | 0.83 s | 0 | yes |
| `./search_fast data/w3_7.inc 7` | 29 610 | 0.86 s | 0 | yes |
| `./search_fast data/w3_7.inc 8` | 2 | 0.00 s | 1 | yes |
| `./search data/w3_7.inc 2 --first --time 1200` | 31 457 280 | 1207 s | 0 | no |
| `./search data/w3_7.inc 4 --first --time 1200` | 21 495 808 | 1217 s | 0 | no |

\* exact numbers in `logs/calib_summary.txt`.

## 2. Singer cycle (`python singer.py`, 0.5 s total)

Element of order 50, matrix `[[2,1,1,4],[6,5,2,1],[6,1,0,4],[6,1,2,6]]`, 16 orbits of 25 points.

| m | command | nodes | solutions | complete |
|---|---|---|---|---|
| 1 | `./orbsearch output/_singer_orbinc.txt 1 --list` | 10 | 0 | yes |
| 2 | `... 2 --list` | 144 | 4 | yes |
| 3 | `... 3 --list` | 141 | **0** | yes |
| 4 | `... 4 --list` | 347 | 6 | yes |
| 5 | `... 5 --list` | 141 | 0 | yes |
| 6 | `... 6 --list` | 153 | 4 | yes |
| 7 | `... 7 --list` | 10 | 0 | yes |

## 3. Invariance sweep

`python invariance.py --search --ms 1,2,3,4,5,6,7 --samples 4000 --types 45 --maxnodes 30000000`
— 45 distinct cyclic subgroups (one representative per orbit partition), 315 orbit searches,
total wall 264 s (data: `output/invariance.json`, appended per subgroup to
`output/invariance.jsonl`).
Most subgroups take 0.35–0.6 s for all seven m; the slow ones are K=58 (order 14: 82 s) and
K=100 (order 8: 174 s, capped for m=2..6).

## 4. Cost model (`python fan_sample.py ...`)

| command | sampled | censored | nodes/s/core | extrapolated total |
|---|---|---|---|---|
| `--n 24 --maxnodes 20000` | 24 | 24 | 137 k | ≥ 7.6e14 nodes |
| `--n 56 --maxnodes 50000` | 56 | 56 | 135 k | ≥ 1.9e15 |
| `--n 56 --maxnodes 200000` | 56 | 56 | 132 k | ≥ 7.6e15 |
| `--n 40 --maxnodes 1000000` | 40 | 40 | 160 k | ≥ 3.8e16 |

Each sample is one uniformly random fan (2 of 7 points on each of the 8 lines through P0=0),
then a complete DFS on the remaining 343 points, capped at the stated node budget.

## 5. Main attack (`bash run_portfolio.sh`, 7 400 CPU-seconds)

| phase | command | runs | work | wall (CPU) | result |
|---|---|---|---|---|---|
| DFS portfolio | `./search_fast data/w3_7.inc 3 --random $i --time 200 --max-nodes 2000000000` for i=1..16 | 16 | 39 059 456 nodes, 11.6 k nodes/s per run, deepest node 255/400 | 3 369 s | 0 solutions, 0 complete |
| LS portfolio | `./ls data/w3_7.inc 3 --seed $i --time 200 --moves 2000000` for i=1..16 | 16 | 494 399 248 moves | 3 200 s | 0 solutions, best cost 354, median 421 |

Numeric detail: `logs/port_1..16.json`, `logs/ls_1..16.json`, summarised in `results.json`
under `dfsm3_portfolio` / `lsm3_portfolio`.  (The `seed` printed inside the `search_fast` JSON
is the `--random` flag value, 1; the actual seed is the file number.  To reproduce a
local-search run exactly, re-run with `--seed` = the same integer, the RNG is deterministic.)

## 6. Verification

`python verify_all.py` re-checks every claimed object with `verify_solution.py`
(a separate process that rebuilds the lines from coordinates only). Result:
`output/verifications.json`, all objects pass.

## 7. Note on engine builds

`search_fast.c` was built three times; the only behavioural difference between the builds is
the `complete` flag for `--first` runs (an early version reported `complete: true` after
stopping at the first solution — fixed).  Node counts are identical across builds and match
`search.c` exactly on all calibration instances.  The fan ladder in §4 was produced with the
intermediate build (`search_fast2`, now deleted); the portfolios and the calibration in §1/§5
used the final `search_fast`.
