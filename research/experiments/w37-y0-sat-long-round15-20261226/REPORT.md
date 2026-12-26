# REPORT — round15 fixed-Y0 disjoint 2-cover, long multi-solver/cube SAT attempt

**Verdict: UNKNOWN / bounded wall-clock timeout. No SAT model found, no UNSAT
certificate, no DRAT proof.** No solver or cube finished before the team
cutoff. This is **not** a negative proof. No witness file was produced.

## 1. Instance audit (`build_instance.py`, `build_audit.json`)

Tracked inputs only: `w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json`
(Y0, 100 lines) and tracked `wplane.py` (W(3,7)). Rebuilt in 1.19 s.

- 400 points, 400 isotropic lines; each point on 8 lines.
- Y0: 100 distinct lines; point loads `{2: 400}` (verified from geometry).
- 300 free lines: each point has 6 free lines; each free line on 8 points and
  in 8 planes `p^perp`; each plane has 8 lines, 2 Y0 + 6 free.
- Point rows: 400 of size 6. Plane rows: 400 of size 6, independently derived.
- Compact direct CNF: point-only 400×26 = **10,400 clauses**; point+plane
  800×26 = **20,800 clauses**; both exactly **300 variables**, no auxiliaries.
  Exact-2 of 6: 20 negative triples + 6 positive 5-clauses.
- Free-line point degrees all 8; plane degrees all 8. Instance is the exact
  residual problem "choose 100 free lines, every point on exactly 2", i.e.
  a 2-cover disjoint from Y0 / an m=4 cover containing Y0.
- Point-row pairwise overlap histogram: 71,400 disjoint pairs, 8,400 pairs
  sharing one free line. Plane-row ordered pairs: 142,800 disjoint, 16,800
  sharing one free line.

## 2. Installed PySAT solvers and calibration

PySAT 1.9.dev27. `SolverNames` includes: cadical103/153/195/300, glucose3/4/42,
gluecard3/4, maplechrono, maplecm, maplesat, mergesat3, minicard, minisat22,
minisatgh, minisatep, lingeling, kissat404, cryptosat, ergo. `cryptosat` raised
NoSuchSolverError; `lingeling` full solve exists but `conf_budget/solve_limited`
is NotImplemented (so 2000-conflict calibration errored, not a full-run error).
Kissat404 was not used (prior tracked note: segfault).

Calibration (`calibrate.py`, 2000-conflict budget; `calib/*.json`) for CaDiCaL
configs that honour `conf_budget`: compact CNFs are fast.

| config | variant | 2000-conflict solve wall | notes |
|---|---|---:|---|
| P01 cadical195 default | point+plane | 0.307 s | 20k budget full run: 20,001 conflicts, 1.16 s (~17k conflicts/s) |
| P04 cadical195 default | point-only | 0.246 s | |
| P02 cadical300 default | point+plane | 0.395 s | |
| P03 cadical300 default | point-only | 0.450 s | |
| P07 cadical195 seed+perm+phase | point+plane | 0.338 s | |
| P08 cadical153 default | point+plane | 0.437 s | not launched in actual run |
| P10 cadical195 all-false phases | point+plane | 0.544 s | not launched in actual run |
| P12 cadical300 seed+perm+phase | point+plane | 0.585 s | not launched in actual run |
| P17 cadical195 point-only seed | point-only | 0.280 s | not launched in actual run |
| P19 cadical195 permuted only | point+plane | 0.334 s | not launched in actual run |
| cube195_p0_* (all 15) | point+plane | 0.198–0.451 s | 2000–2004 conflicts each; all behave normally |

P20/P21 `with_proof=True` calibration returned result JSON with status
BUDGET_EXHAUSTED but process exit code 0xC0000409 on interpreter teardown after
limited solve; proof logging was not exercised to a SAT/UNSAT conclusion and
neither proof config was launched in the actual run. Glucose42/Glucose4/
MapleChrono/MergeSat3/MiniSat22/Lingeling ignore the PySAT conflict budget in
practice (calibration timed out), and an 8 s no-budget `probe_startup.py`
confirmed every planned non-CaDiCaL config starts and remains alive without
configuration errors.

## 3. Actual parallel run — timeline and statuses

- **Launch: 2026-12-26 18:57:23 JST**, 22 worker processes (PIDs recorded in
  `summary_r15.json` / `prekill_process_stats.json`).
- **Hard cutoff: 19:07:38 JST** (team lead force-stop; workers had run
  613.3–614.2 s wall). Launcher's own 1200 s deadline was not reached.
- All 22 launched jobs were still running at cutoff. **0 SAT, 0 UNSAT, 0
  completed models, 0 proofs.** All 22 recorded `TIMEOUT_HARDCUT` = **UNKNOWN**.
- 14 queued configurations (P08–P21) were `NOT_STARTED` because the 22-way cap
  was saturated for the entire run and no slot ever freed by a finished result.
- **All 15 cubes**: 15/15 `TIMEOUT_HARDCUT` (UNKNOWN). Cube partition is complete
  and disjoint (point 0, choose 2 of 6 free lines), but no cube result completed,
  so it gives no SAT and no exhaustive UNSAT conclusion.
- **7 full-instance portfolio jobs launched**: P01–P07, all UNKNOWN at cutoff.
- Logs `logs/*.out/.err` are all 0 bytes: PySAT only returns stats when solve
  finishes, so **live conflict counts are not available** for killed processes.
  CPU seconds and RSS below are `Get-Process` samples taken while stopping at
  cutoff; for P01–P07 and cubes p0_34/p0_35/p0_45 the final sample was lost
  during the concurrent root force-stop, so CPU/RSS are `null`. An earlier
  snapshot at 19:01:47 (~263 s into the run) had observed CPU seconds:
  P01 28.7, P02 70.0, P03 44.2, P04 38.9, P05 30.5, P06 43.9, P07 46.3,
  p0_34 57.7, p0_35 46.1, p0_45 68.4 — showing heavy CPU contention with other
  concurrent round15 agents (all our processes together used only ~26% of
  the 16-core capacity in that interval).

### Launched workers (all `TIMEOUT_HARDCUT`, UNKNOWN, wall ≈ 613–614 s)

| job | solver | variant | CPU s (sample) | RSS MB | outcome |
|---|---|---|---:|---:|---|
| cube195_p0_01 | cadical195 | point+plane | 136.41 | 41.6 | UNKNOWN |
| cube195_p0_02 | cadical195 | point+plane | 172.55 | 43.3 | UNKNOWN |
| cube195_p0_03 | cadical195 | point+plane | 228.17 | 44.9 | UNKNOWN |
| cube195_p0_04 | cadical195 | point+plane | 208.52 | 45.8 | UNKNOWN |
| cube195_p0_05 | cadical195 | point+plane | 182.05 | 43.6 | UNKNOWN |
| cube195_p0_12 | cadical195 | point+plane | 163.22 | 43.4 | UNKNOWN |
| cube195_p0_13 | cadical195 | point+plane | 161.09 | 43.4 | UNKNOWN |
| cube195_p0_14 | cadical195 | point+plane | 203.03 | 43.9 | UNKNOWN |
| cube195_p0_15 | cadical195 | point+plane | 187.16 | 43.0 | UNKNOWN |
| cube195_p0_23 | cadical195 | point+plane | 229.31 | 45.5 | UNKNOWN |
| cube195_p0_24 | cadical195 | point+plane | 170.36 | 39.6 | UNKNOWN |
| cube195_p0_25 | cadical195 | point+plane | 157.39 | 43.0 | UNKNOWN |
| cube195_p0_34 | cadical195 | point+plane | n/a | n/a | UNKNOWN |
| cube195_p0_35 | cadical195 | point+plane | n/a | n/a | UNKNOWN |
| cube195_p0_45 | cadical195 | point+plane | n/a | n/a | UNKNOWN |
| P01_cadical195_pp_default | cadical195 | point+plane | n/a (28.7 @263s) | n/a | UNKNOWN |
| P02_cadical300_pp_default | cadical300 | point+plane | n/a (70.0 @263s) | n/a | UNKNOWN |
| P03_cadical300_po_default | cadical300 | point-only | n/a (44.2 @263s) | n/a | UNKNOWN |
| P04_cadical195_po_default | cadical195 | point-only | n/a (38.9 @263s) | n/a | UNKNOWN |
| P05_glucose42_pp_rndseed17 | glucose42 | point+plane randomized | n/a (30.5 @263s) | n/a | UNKNOWN |
| P06_maplechrono_pp_rndperm | maplechrono | point+plane randomized | n/a (43.9 @263s) | n/a | UNKNOWN |
| P07_cadical195_pp_seed_permphase | cadical195 | point+plane seeded/permuted/phased | n/a (46.3 @263s) | n/a | UNKNOWN |

Notes: cube cubes encode pairs (0,1),(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),
(1,5),(2,3),(2,4),(2,5),(3,4),(3,5),(4,5) true among point0's six free lines
(cube IDs p0_ab; variable details in `configs.json`). P05 = Glucose4.2.1
`rnd-seed 17, rnd-freq 0.05, rnd-pol, rnd-init-act` + permuted/reordered CNF +
random phases p+=0.4. P06 MapleChrono + random perm/reorder/phases. P07
CaDiCaL195 seed1234567 phase0 + random perm/reorder/phases p+=0.35.

### Queued, never started (`NOT_STARTED`, no result)

P08 cadical153 pp default; P09 glucose4 pp permuted/phases; P10 cadical195 pp
all-false phases; P11 glucose42 po randomized; P12 cadical300 pp seeded/permuted;
P13 mergesat3 pp randomized; P14 lingeling pp randomized; P15 glucose4 po
randomized; P16 maplechrono po default; P17 cadical195 po seeded/permuted;
P18 minisat22 pp randomized; P19 cadical195 pp permutation-only; P20 cadical195
pp with proof logging; P21 cadical195 po proof reserve. Full parameters are in
`configs.json` / `summary_r15.json`.

## 4. What can and cannot be concluded

- **Can**: the exact residual CNF has 300 vars and 10,400 clauses (10400
  point-only; 20800 with implied plane rows); PySAT contains and starts all
  tested solvers; the 15-cube partition is a valid complete case split; on this
  shared host, ~10 min wall with 22 workers under contention produced only
  ~136–229 CPU-seconds per cube and no solver result.
- **Cannot**: no claim that a disjoint 2-cover exists (no model), no claim that
  it does not exist (no UNSAT proof), no claim any cube is UNSAT, no claim
  P08–P21 were tested — they were never launched. `TIMEOUT_HARDCUT` is
  UNKNOWN, not UNSAT. The previous root result (cadical195 point-only ~10 min
  no model) is likewise a timeout, not proof.
- Next useful step if continuing: relaunch with larger wall/less contention,
  prefer point+plane compact cubes, and enable proof logging only until an
  UNSAT conclusion is actually reached (then verify with drat-trim built from
  tracked `parabola-drat-trim-20261109/vendor/drat-trim.c`); use native
  conflict/progress reporting if per-timeout conflict counts are needed.
