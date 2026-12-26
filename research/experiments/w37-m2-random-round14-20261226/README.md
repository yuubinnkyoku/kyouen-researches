# m2-random-round14 (task-60, scratch only)

Unseeded random-multistart tabu / simulated-annealing search for W(3,7)
line-side 2-covers. Every task starts from an independent uniformly random
100-line subset of the 400 isotropic lines (initial `P=Σ(load−2)²≈600`), with
no known cover or repair seed. New C walker `randwalk.c` (OpenMP) maintains
`P=2(I−400)` with exact incremental deltas and records every `E0` (`P=0`
everywhere valid 2-cover) reach.

**Result:** 192 tasks / 4 runs produced 160 raw E0 visit rows and **62 distinct
valid 2-covers**, all outside the literal `known1428 ∪ repaired186` lists,
profiles **H_A 44, H_B 8, Y0_type 10** (no new profile), overlap with Y0
15–37. All **62/62** hit `known1428` under a positive Sp-transvection walk
(max 358,081 steps of a 20M budget) and all 62 terminal masks are literally in
known1428. They are all existing pseudo-orbit members; no new/asymmetric/
Y0-disjoint cover was found. Tabu task-level E0 hit rate was 46/160 (28.75%);
SA short pilot 2/32 (6.25%).

See `REPORT.md` for methods, per-run hit rates/timings, evidence and limits;
`results_summary.json` is the machine-readable summary. No tracked file was
edited and no commit was made. All files here are new and scratch-contained.
