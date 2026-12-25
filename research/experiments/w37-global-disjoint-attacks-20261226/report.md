# Fixed-Y0 global attack: report (task-7)

**Outcome: NO CANDIDATE FOUND.** No 100-line 2-cover disjoint from Y0 was found by any method below.
All checks were recomputed from `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`
by `geom.py` (`check_cover` verifies 100 distinct indices, all loads 2, disjointness from Y0, and Y0 loads 2).
Exploration writes were confined to scratch; this directory is the curated tracked copy. No existing tracked file was modified during exploration.
Persistent artifacts total <100 KB; no large temporary files were produced.

## Setup reproduced
- Y0: 100 lines, point loads all 2; rank of 400x400 point-line incidence A over Q is 225.
- Free ground set = 300 lines not in Y0; each point has exactly 6 free lines; rank A_free = 225.
- Overlap-2 seed Zfree = M2(Y0)\Y0: 98 lines, loads {1:16, 2:384}; D = union of skew lines {103,117}.

## Methods, status, real metrics

### 1. LP probes on the binary-free exact-2 polytope P={x in [0,1]^300: A_free x=2} (`lp_probe.py`)
- P is feasible and far from integral: random objectives give vertices with 225 fractional variables
  (5-12 at 1, rest 0; max min(x,1-x) ~0.4996), objective sum x = 100.
- **Min-edit LP** w.r.t. Zfree: optimum = 30.000 edits fractionally (98 - 68), vertices have 154 fractional
  variables, 146 at 0, no integral (0/1) variable. This is a strict lower bound only for the LP relaxation;
  the certified integral bound is >=42 edits (K3292) and >=46 from unverified K44 SAT.
- The min-edit LP optimum is the same vertex for every objective with negative weight on Zfree and positive
  on U (robust face): x* = (6/7) Zfree + (2/7) B, where
  * A = Zfree: 98 lines at 6/7, loads {1:16,2:384};
  * B: 56 lines from U at 2/7, loads {1:384,4:16} (covers each off-D point once and each D point 4 times);
  * 3*load_A(p) + load_B(p) = 7 for every point p; x* has all 400 loads exactly 2, sum x = 100,
    support size 154, edit cost 14+16 = 30.
  B is listed in `lns_restricted_results.json` / `restricted_ZfreeB.json` derivable from `lp_minedit.json`.
- This LP vertex is NOT integral and says nothing positive about existence; it is a fractional 7-denominator
  construction (see honest limits).

### 2. LNS: exact SAT on ground-set neighborhoods around the LP support (and support-only) (`restricted_sat.py`, `lns_restricted.py`)
- Support-only allowed set Zfree union B (154 lines): SAT **UNSAT in 0.015 s** (1776 clauses, cadical195).
  Hence no 2-cover is supported inside this LP vertex support (no simple-cover resolution of 6Zfree+2B).
- Ground-set expansion: allowed = Zfree union B union T, T random subset of U\B (pool size 146,
  RNG seed 20261226), bounded SAT (cadical195 in child process, hard 1.0 s per instance, 1.0 s includes
  build+solve; timeout terminated). 64 instances in 55.1 s total: **0 SAT**, 55 UNSAT, 9 timeouts:
  * k=2: 12 trials 9 UNSAT/3 timeout; k=4: 11/1; k=8: 10/2; k=12: 10/2; k=16: 11/1; k=20: 4/0.
  * k=24,32,40 not run (wall cap).
- Interpretation: only random ground-set extensions up to k=20 were probed, each capped at 1 s; no witness
  and no non-existence claim beyond the individual UNSAT instances. The support-only UNSAT is exact for
  that 154-line allowed set.

### 3. Trade enumeration (kernel vectors d=+A-R, disjoint A,R, |A|=|R|=a, A d=0) (`trades_min.py`)
- Exact SAT encoding: disjointness, exactly-a of each side (totalizer), per-point exact unary sequential
  counters for count_R(p)=count_A(p) (validated: a=3 model after fix is UNSAT; earlier counter version was
  rejected because it admitted invalid models). cadical195, 43,552 vars, 442,356 clauses (~1.1-1.8 s build).
- Result: **a=3 UNSAT (39.5 s), a=4 UNSAT (57.9 s), a=5 UNSAT (68.6 s), a=6 UNSAT (74.8 s),
  a=7 UNSAT (233.1 s)**. Therefore every nonzero integer kernel trade has support at least 8+8 lines
  (a>=8); a=8 was not tested (timebox). Raw `trades_min_results.json`.
- No with-Y0 / repair-specific trade enumeration was completed in time.

### 4. OR-Tools CP-SAT direct feasibility, hint=Zfree (`run_cpsat.py`)
- 300 BoolVars (free lines), 400 constraints sum_{6 lines at p} x = 2, hint Zfree (1 on 98 lines, 0 on 202),
  8 workers, random_seed 1, max_time_in_seconds=180, objective none.
- **UNKNOWN after 180.13 s** (not SAT, not UNSAT): conflicts 2369, branches 3,581,554, propagations
  4.63M. No feasible cover found. Log `cpsat_hint_default.log`, JSON `cpsat_hint_default.json`.

### 5. CP-SAT global optimization of L1 residual F(x)=sum_p |load_p(x)-2|, hint=Zfree (`run_cpsat_obj.py`)
- Same vars, load/deviation integer variables, minimize sum dev, 6 workers, seed 1, 180 s.
- **FEASIBLE (not proven optimal) after 180.08 s: best F=16, best objective bound 0.0; only one solution
  found at 1.20 s, which is the hint Zfree itself** (98 lines, loads {1:16,2:384}, edits_from_Zfree=0).
  No improvement over the global near-solution record; no F=0 witness. Conflicts/branches reported 0 by
  CP-SAT (LNS/subsolvers solved it); log lines show search continued to wall clock. JSON `cpsat_l1_hint.json`.
- Note: the failure to improve F=16 in this run is a 180 s heuristic observation, NOT a proof that 16 is
  optimal or that no disjoint cover exists.

### 6. Random 2-cover sampling feasibility probe (`sample_covers.py`, `sample_mp.py`)
- Unconstrained full 400-line instance (each point exactly 2 of 8 lines, 25,600 clauses): 10 independent
  cadical195 runs with random phases and a hard 2 s per-sample timeout (multiprocessing terminate; pysat
  in-process timer interrupt did not return for cadical195, so child-process timeouts were used):
  **0 SAT, 10 timeouts (2.0 s each)**. No random covers obtained, so no overlap-distribution estimate.
  This is inconclusive about sampling hardness (only 2 s/sample tried).

## What is NOT claimed / honest limits
- No evidence of non-existence of a disjoint 2-cover; CP-SAT UNKNOWN, L1 bound 0, random sampling
  inconclusive. Positive existence would require an explicit 100-line witness, which was not found.
- LP fractional optimum is not a lower bound on integral edit distance beyond the LP relaxation; K3292's
  DRAT-certified lower bound remains >=42 edits from Zfree, and K3290 rules out projective images.
- LNS tested only 64 random ground-set extensions of the specific LP vertex support, with 1 s caps;
  it is not an exhaustive neighborhood search and does not cover other LP vertices or other seeds.
- Trade result a>=8 is exact (for a=3..7) under the stated encoding; large trades (a>=8) may exist and
  were not used for MCMC/annealing.
- Direct full SAT on the 300-var exact-2 CNF was being run by other teammates; this task did not duplicate
  long direct SAT runs. This workstream made no commits/pushes; curated artifacts are here.

## Artifacts in this directory
- `geom.py`: loader/verifier, Zfree seed, incidence, check_cover.
- `lp_probe.py`, `lp_probe_results.json`, `lp_minedit.json`, `lp_random1.json`.
- `restricted_sat.py`, `restricted_ZfreeB.json`.
- `lns_restricted.py`, `output/lns_restricted.log`, `lns_restricted_results.json`.
- `trades_min.py`, `trades_min_results.json`.
- `run_cpsat.py`, `output/cpsat_hint_default.log`, `cpsat_hint_default.json`.
- `run_cpsat_obj.py`, `output/cpsat_l1_hint.log`, `cpsat_l1_hint.json`.
- `sample_covers.py`, `sample_mp.py`, `sample_mp_test.json`, `test_timer.py`, `test_timer.log`.
- `CANDIDATE.json`: absent (no valid candidate found).
