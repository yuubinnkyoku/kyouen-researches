# Round44 external DRAT certification of 10 additional excluded k5 pair orbits (task-211)

Status: **10 newly excluded k5 pair-orbit representatives have fresh external
`drat-trim` UNSAT certificates (`exit 0`, `s VERIFIED`), covering 360 orbit-weighted
excluded subsets.** All ten are in the CP-SAT-only set `[11,24,28,37,44,45,49,53,58,61]`.
No SAT/outside witness occurred. All files are new under gitignored
`scratch/pair-proof-round44/` (303.2 MB final, under the 1 GB cap); no tracked edits and no commits.

## 1. Verified result

Round43 had externally DRAT-certified 67 excluded orbits (all k>=6, 2,510 weighted subsets).
This round adds **10 k=5 orbits**:

| idx | pairs | orbit size | solve s | conflicts | raw DRAT bytes | xz bytes | drat-trim s | proof lines add/total |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 11 | 0,1,2,3,4 | 12 | 592.352 | 956,880 | 128,495,175 | 33,095,764 | 93.62 | 964,230 / 1,933,530 |
| 24 | 0,1,2,4,6 | 36 | 568.298 | 998,242 | 135,102,364 | 34,382,660 | 169.08 | 1,007,720 / 1,989,408 |
| 28 | 0,1,3,5,6 | 36 | 528.446 | 914,771 | 119,287,039 | 30,489,348 | 237.52 | 923,022 / 1,842,323 |
| 37 | 1,2,4,6,7 | 24 | 606.740 | 1,003,430 | 132,029,729 | 33,854,960 | 242.93 | 1,011,103 / 2,014,137 |
| 44 | 0,1,2,6,8 | 72 | 375.062 | 726,717 | 91,564,392 | 23,655,524 | 174.43 | 734,626 / 1,470,404 |
| 45 | 0,1,3,6,8 | 72 | 395.850 | 699,302 | 86,268,695 | 22,224,396 | 58.28 | 707,134 / 1,414,840 |
| 49 | 1,2,4,6,8 | 12 | 396.113 | 674,359 | 81,253,663 | 20,920,704 | 124.07 | 685,190 / 1,372,646 |
| 53 | 0,3,5,6,8 | 12 | 322.041 | 648,924 | 77,807,608 | 19,968,172 | 148.16 | 647,638 / 1,276,356 |
| 58 | 0,1,2,7,8 | 72 | 389.751 | 689,529 | 90,786,558 | 23,671,336 | 167.05 | 708,172 / 1,415,679 |
| 61 | 1,2,4,7,8 | 12 | 455.145 | 904,823 | 114,196,838 | 29,354,644 | 80.68 | 911,748 / 1,817,733 |

Aggregate over these 10 (from `summary.json`):
- raw proof bytes **1,056,792,061** (deleted after xz; none exceeded the 260 MB per-proof cap);
- stored xz proof bytes **271,617,508** (~259.0 MiB); all 10 stored xz files present;
- CaDiCaL conflicts **8,216,977**; summed solve time **4,629.798 s**; summed drat-trim time **1,495.81 s**;
- proof lines total **16,547,056** = 8,300,583 addition lines + 8,246,473 `d ` deletion lines.
  Thus these are full raw DRAT proofs with deletions, not additions-only traces.
- solve time range 322.041 s (idx53) to 606.740 s (idx37); conflicts range 648,924 (idx53)
  to 1,003,430 (idx37); drat-trim time range 58.28 s (idx45) to 242.93 s (idx37).
- Every `result.json` has `status=UNSAT_VERIFIED`, `drat_exit=0`,
  `drat_status_line="s VERIFIED"`, raw/xz/cnf SHA-256 hashes, and a `drat_tail` ending in `s VERIFIED`.

Cumulative excluded-orbit certification (round43 + round44):

| k | excluded orbits | DRAT-verified orbits | verified weighted subsets |
|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 |
| 3 | 5 | 0 | 0 |
| 4 | 14 | 0 | 0 |
| 5 | 17 | **10** (new: 11,24,28,37,44,45,49,53,58,61) | **360** |
| 6 | 22 | 22 | 924 |
| 7 | 17 | 17 | 792 |
| 8 | 15 | 15 | 495 |
| 9 | 7 | 7 | 220 |
| 10 | 4 | 4 | 66 |
| 11 | 1 | 1 | 12 |
| 12 | 1 | 1 | 1 |
| **total** | **104** | **77** | **2,870 / 3,948** |

Remaining unverified excluded orbits (27 orbits, 1,438 weighted subsets):
`[3,5,6,7,8,9,10,14,15,17,19,20,21,22,23,25,27,31,32,33,34,35,42,43,46,47,59]`
(by k: k2=12, k3=148, k4=486, k5=432 weighted; remaining k5 orbits are 22,25,34,35,46,47,59).

## 2. Pipeline (different engine from CP-SAT; fresh checker)

Inputs read read-only (hashes in `SHA256SUMS_tools_inputs.txt`):
tracked round40 `residual.cnf` (SHA-256 `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`,
381,906 B) and `cnf_meta.json`; tracked round41 `pairline_orbit_census_round42.tsv`.
For offset 111:
1. `worker.py` rebuilds the fixed CNF exactly as round43: `p cnf 372 20724`, the 12 tracked pair
   variables `(0-based) 3,7,19,22,34,40,48,110,171,233,247,364` fixed by unit clauses per
   `rep_mask12`, followed by the tracked residual clauses. Each orbit's `fixed.cnf` and
   `cnf_sha256` are stored beside its proof.
2. Solver is PySAT `cadical195` with `with_proof=True`, default CaDiCaL options, single search per
   orbit (not CP-SAT). The full raw DRAT trace returned by `get_proof()` is written to `raw.drat`.
3. Every raw proof is immediately checked by the freshly compiled local `drat-trim.exe`
   (`exit 0` + exact final status line `s VERIFIED` required for counting). The checker binary
   SHA-256 is `964967a7b45b557dee5d0f41bc02148b15388a2b43d08af5a882ed30d8b59920`
   (184,530 B), compiled with `gcc -O2 -Dgetc_unlocked=getc` from tracked
   `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`
   (SHA-256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, matching round43).
4. After verification the raw proof is xz-compressed (`preset=3`) to `proof.drat.xz`; raw files
   >2 MB are deleted (all ten raw files were 74-135 MB, so all deleted; no raw proof remains).
   `raw_proof_sha256` and `raw_proof_bytes` are recorded in `result.json`.
5. Post-hoc integrity check `reverify_stored.py` (no second drat run): all 10 stored
   `proof.drat.xz` files decompressed again, their xz SHA-256 matched `xz_sha256`, and the
   decompressed bytes matched both `raw_proof_sha256` and `raw_proof_bytes` (10/10 true; see
   `reverify_hash_only.json`). Combined with step 3, each stored xz is byte-for-byte the raw
   proof that drat-trim freshly reported VERIFIED.

Checker sanity control: rebuilt tracked round43 idx110 `fixed.cnf` matched its recorded
`cnf_sha256`; decompressed tracked idx110 `proof.drat.xz` matched its recorded `raw_proof_sha256`;
fresh local `drat-trim.exe` returned exit 0 / `s VERIFIED` (0.229 s) on that proof
(`checker_sanity/drat.out`). An additional smoke test on idx111 also returned `UNSAT_VERIFIED`
(not counted as new).

## 3. Runs, timeouts, and stopped jobs (bounded negatives, not proofs)

- No-proof scout benchmark first: 32 target orbits x 3 solvers (`cadical195`, `cadical300`,
  `glucose42`) with 20 s solve budget = 96 jobs, parallel 13; **all 96 timed out** at ~22.1 s
  wall with no result (`bench/run1/pool_bench1*.log`). No short solve under any of the three
  engines; these are uncertified bounded negatives only.
- Main proof pool: 16 Cadical195 proof jobs launched 2026-12-28 10:15:42 JST, `tlim=660 s`
  solve wall per job, parallel 16 on a machine with 8 physical/16 logical cores shared with
  other concurrent research tasks (wall times include heavy CPU contention; e.g. idx11 solved
  in 592 s under contention vs 123.6 s no-proof in round43).
  Launched wave1 orbits: `[11,49,53,61,37,58,59,25,44,28,46,47,24,45,7,10]`.
  - **10 solved UNSAT and are verified above**: `[11,24,28,37,44,45,49,53,58,61]`.
    All reached `solved.stage.json` within the 660 s solve limit (max solve 606.740 s).
  - **6 timed out at 662 s wall with no result**: idx `59,25,46,47,7,10`
    (`idx7,10` are k=4; `59,25,46,47` k=5). Timeouts are NOT UNSAT proofs.
- While those ten proofs were in their post-solve pipeline (get_proof / raw write / drat-trim /
  xz), the pool parent launched 10 second-tier jobs from ~10:26:35-10:30:30 JST: Cadical300
  proof retries on k5 `[11,49,53,61,37,58,59,25]` and Cadical195 on `[9(k4),23(k4)]`.
  **None of these 10 had solved or produced any result by 10:32:40 JST.** To free CPU so the
  already-solved wave1 proofs could finish drat-trim/xz before the 10:42 deadline, I stopped the
  run_pool parent (pid 19264) and those 10 unsolved workers at ~10:32:40 JST. They are recorded
  as `STOPPED_BY_OPERATOR_NO_RESULT` in `summary.json`; their directories contain only setup
  files, no proof, and are not counted. Six further queued wave2 jobs `[27,22,34,35,6,8]` were
  never launched.
- After freeing CPU, the remaining proofs were verified/compressed one by one; the last
  (idx61) wrote its result at 10:37:08 JST. No excluded orbit returned SAT and no known-feasible
  orbit was submitted to this proof pool.

## 4. Honest limits

- Certificates establish UNSAT only for the fixed-P residual CNF built from tracked round40
  `residual.cnf` + the 12 pair units. Equivalence of that residual model to the original
  geometric outside-cover problem is inherited from prior tracked rounds and not reproved here.
- Trust assumptions: tracked inputs, PySAT 1.9.dev27 / bundled CaDiCaL 1.95 proof production,
  local drat-trim checker, xz and SHA-256/OS. The original drat-trim run on raw proof was fresh
  per orbit; stored xz files were hash-matched back to those raws post-hoc, not each re-run
  through drat-trim a second time.
- This is sampling/portfolio bounded by wall deadlines, not exhaustive search: 27 excluded
  orbits remain without DRAT certificates here; 6 wave1 attempts timed out and 16 wave2 jobs
  were stopped/never launched. No conclusion is drawn for the remaining orbits.

## 5. Files and reproduction

All under `scratch/pair-proof-round44/`:
- `REPORT.md`, `summary.json`, `verified_orbits.csv` (10 verified rows with hashes/times),
  `SHA256SUMS.txt` (xz proofs, results, scripts, summary, report),
  `SHA256SUMS_tools_inputs.txt` (checker source/binary + tracked inputs + scripts),
  `reverify_hash_only.json`.
- `proofs/pool_proof44.log` (raw pool log: launch/timeout/result lines; parent was stopped
  manually so it wrote no final pool summary), `proofs/jobs_w1w2.json` (32-job plan).
- `proofs/idxNNN_cad195_w1/`: `fixed.cnf`, `result.json`, `proof.drat.xz` for the 10 verified
  orbits (raw proof deleted only after successful xz hash recording).
- `proofs/idxNNN_*_w2/`: stopped second-tier setup directories only (no results/proofs).
- Scripts: `common.py`, `certify_child.py`, `certify_pool.py` (read-only copies of tracked
  round43 scripts; `ROOT=HERE/../..` resolves correctly from this scratch directory they were
  written for), new `worker.py` (one proof job + lock-limited raw/verification stage),
  `run_pool.py` (parallel wall-timeout pool), `summarize_results.py`, `reverify_stored.py`.
- `bench/`: no-proof probe job lists and logs/results (all TIMEOUT_SOLVE; no certificate).
- `checker_sanity/`: rebuilt-tracked-proof drat-trim sanity output; `solver_probe/`: tiny
  proof-format probes across PySAT solvers (only Cadical195 was used for counted runs).
