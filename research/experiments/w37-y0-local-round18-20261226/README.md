# scratch/y0-new-round18 — Round18 task-84 (fixed-Y0 residual local search)

New, gitignored scratch only. No tracked files edited, no commits. Reporter:
teammate `y0-new18`; task-84. See `REPORT.md` for the full report and
`results_summary.json` for aggregates.

## Result in one line

Unseeded C/OpenMP tabu (400 tasks, 25.8M exact-delta swaps), SA pilot (64 tasks)
and 4096 greedy descents found **no E=0 residual cover** (no disjoint 2-cover
witness). Observed minimum energy E=16 in 6 tabu tasks; all E=16 best states
have defects exactly on tracked Y0 lines 103/117 (the overlap lines of the M2
near-cover seed). No HIT rows; no SAT run. Bounded heuristic, not UNSAT.

## Reproduce

```powershell
cd scratch/y0-new-round18
python prepare.py
gcc -O3 -march=native -funroll-loops -fopenmp -std=gnu11 -o ls.exe ls.c -lm
.\ls.exe selftest 8 0 2026122618 dir=.                 # SELFTEST_OK 400k moves
.\ls.exe tabu 32 3 180001 threads=16 tmin=8 tmax=12 dir=. > pilot_tabu.tsv 2> pilot_tabu.err
.\ls.exe tabu 128 8 190001 threads=16 tmin=8 tmax=12 stop_on_hit=1 dir=. > main_tabu_8_12.tsv 2> main_tabu_8_12.err
.\ls.exe tabu 128 8 190777 threads=16 tmin=10 tmax=14 stop_on_hit=1 dir=. > main_tabu_10_14.tsv 2> main_tabu_10_14.err
.\ls.exe sa   64 5 191001 threads=16 T0=12 T1=0.2 cycles=2 stop_on_hit=1 dir=. > sa_pilot_T12.tsv 2> sa_pilot_T12.err
.\ls.exe descent 4096 0 181001 threads=16 dir=. > pilot_descent.tsv 2> pilot_descent.err
python analyze.py *.tsv                              # independent mask validation
python near_basin.py                                 # Zfree / defect-support analysis
```

Tenure pilot files: `ls.exe tabu 16 4 182100+i*100 threads=16 tmin=a tmax=b dir=.`
for `(a,b)` in `(6,8),(8,12),(10,14),(12,18),(16,24),(24,32),(32,48)`.

## Inputs

Tracked read-only: `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`,
`research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`;
`near_basin.py` also imports tracked `research/experiments/w37-near-repair-overlap2-20261226/geom.py`
(read-only) for the M2 line permutation. All outputs in this directory.
