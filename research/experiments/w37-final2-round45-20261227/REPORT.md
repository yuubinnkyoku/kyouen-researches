# final2-round45 (task-215) — extended multi-seed CP-SAT portfolio on the last 2 excluded pair-subset orbits

Status: **16 jobs run; 0 FEASIBLE/OPTIMAL, 0 INFEASIBLE, 16 UNKNOWN; open excluded orbits after this run: idx3 and idx15 remain UNKNOWN (not closed).**

Scope: only NEW scratch directory `scratch/final2-round45/`; no commits, no tracked-file edits.

## Model and configuration
- Targets (tracked round44 `root_pair_orbits.tsv` / round42 pairline census): idx3 k=2, mask=5, pairs={0,2}, orbit size 12; idx15 k=3, mask=69, pairs={0,2,6}, orbit size 72. Both have known=0 and known-count=0 in the 37,296 known anchored-completion catalogue.
- Reconstructed the exact residual model from tracked `w37-c4-sat-enum-round40-20261227/cnf_meta.json`: 372 candidate-line Boolean vars, 400 point demand equalities (`dem` histogram {0:4, 1:24, 2:372}; D0 points have no candidate incidences), plus the 12 pair variables fixed to the orbit mask bits. This is the same model as tracked round42 `lib_residual.py`/`cpsat_probe.py`; smoke run matched expected CP-SAT behavior.
- Solver: OR-Tools CP-SAT 9.15.6755, Python 3.12.13, `num_search_workers=1`, `linearization_level=1`, `cp_model_presolve=True`, `symmetry_level=2`, varied `random_seed`, `max_time_in_seconds` per config. Single-worker CP-SAT is deterministic for fixed seed/config.
- Portfolio: 8 concurrent single-worker processes max, launched 10:51:21 JST; hard wall deadline 11:41:00 JST. Wave1 canonical seeds 6,7,8,9 on both idx (8 jobs, requested tlim 1700s). Wave2 canonical seeds 10,11,12,13 on both idx (8 jobs, launched 11:19:58 JST, eff_tlim 1256.3s clipped to deadline, completed ~11:40:54 JST). sym0/sym1 exploratory entries remained queued and were not reached within the timebox.
- Operational note: the first manager process crashed at ~11:08 on a transient Windows `PermissionError` replacing `manager_status.json` while it was being read; all 8 wave1 children stayed alive. `monitor45.py` attached to the running PIDs, collected wave1 results, and ran wave2. No job was lost or duplicated; final results are the 16 `runs/*/result.json` files. The validator had already been written/tested before any result was due.

## Results (all 16 completed jobs)

| idx | k | mask | pairs | orbit | seed | lin | presolve | sym | worker | tlim_eff (s) | status | dt (s) | branches | conflicts | tag |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---|
| 3 | 2 | 5 | 0,2 | 12 | 6 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.05 | 748,256 | 75,269 | `idx3_s6_w1_lin1_sym2` |
| 3 | 2 | 5 | 0,2 | 12 | 7 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.06 | 958,654 | 69,605 | `idx3_s7_w1_lin1_sym2` |
| 3 | 2 | 5 | 0,2 | 12 | 8 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.07 | 788,044 | 75,656 | `idx3_s8_w1_lin1_sym2` |
| 3 | 2 | 5 | 0,2 | 12 | 9 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.09 | 663,906 | 77,412 | `idx3_s9_w1_lin1_sym2` |
| 3 | 2 | 5 | 0,2 | 12 | 10 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.38 | 790,613 | 66,914 | `idx3_s10_w1_lin1_sym2` |
| 3 | 2 | 5 | 0,2 | 12 | 11 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.36 | 544,350 | 68,807 | `idx3_s11_w1_lin1_sym2` |
| 3 | 2 | 5 | 0,2 | 12 | 12 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.41 | 754,973 | 66,515 | `idx3_s12_w1_lin1_sym2` |
| 3 | 2 | 5 | 0,2 | 12 | 13 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.35 | 608,351 | 64,828 | `idx3_s13_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 6 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.10 | 966,679 | 77,809 | `idx15_s6_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 7 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.08 | 1,006,703 | 74,366 | `idx15_s7_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 8 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.08 | 951,865 | 76,826 | `idx15_s8_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 9 | 1 | 1 | 2 | 1 | 1700.0 | **UNKNOWN** | 1700.11 | 1,292,942 | 75,596 | `idx15_s9_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 10 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.37 | 694,837 | 65,569 | `idx15_s10_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 11 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.42 | 957,798 | 68,146 | `idx15_s11_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 12 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.39 | 929,081 | 70,098 | `idx15_s12_w1_lin1_sym2` |
| 15 | 3 | 69 | 0,2,6 | 72 | 13 | 1 | 1 | 2 | 1 | 1256.3 | **UNKNOWN** | 1256.42 | 776,948 | 67,469 | `idx15_s13_w1_lin1_sym2` |

### Per-orbit totals
- **idx3** (k=2, mask=5, pairs=0,2, orbit size 12): statuses {'UNKNOWN': 8}; seeds [6, 7, 8, 9, 10, 11, 12, 13]; dt [1256.3529634475708, 1700.086424589157] s; branches [544350, 958654]; conflicts [64828, 77412].
- **idx15** (k=3, mask=69, pairs=0,2,6, orbit size 72): statuses {'UNKNOWN': 8}; seeds [6, 7, 8, 9, 10, 11, 12, 13]; dt [1256.3709383010864, 1700.1096093654633] s; branches [694837, 1292942]; conflicts [65569, 77809].

## Closure / positive outcome
- FEASIBLE/OPTIMAL count: **0**. INFEASIBLE count: **0**. UNKNOWN count: **16**.
- **No new closure and no positive witness in this run.** Both idx3 and idx15 remain UNKNOWN after these additional seeds; CP-SAT UNKNOWN is a bounded negative only (not evidence of feasibility or infeasibility). The excluded-orbit count remains 102/104 CP-SAT-reported INFEASIBLE; a full 104/104 closure was NOT achieved here.
- Combined with tracked round44: idx3 now UNKNOWN for canonical seeds 2,3,4,5 (1100/1100/1100.2/1100s) + seeds 6,7,8,9 (1700s); idx15 UNKNOWN for seeds 2,3,4 (1100s), seed5 (1500s) + seeds 6,7,8,9 (1700s). No recorded INFEASIBLE or feasible witness for either target.

## Validation / classification readiness
- `validate_solution.py` reconstructs the full 100-line cover = 4 tracked anchor lines `[0,7,329,16]` + 96 selected candidate lines, checks 100 distinct lines, full 400-point loads exactly 2 (anchors included), checks residual loads equal tracked `dem`, recomputes the 12-bit pair pattern and compares with the orbit mask, and classifies the full 400-bit line mask exactly against the tracked 37,296-mask round41 known anchored-completion catalogue (`generated_raw_masks.tsv`).
- Validator was smoke-tested on synthetic Y0 (`mask=32` in the singleton orbit): verdict VALID_KNOWN, loads {2:400}, exact mask present in catalogue; pair-pattern comparison against tracked row counts agreed. Any FEASIBLE would have been validated automatically by monitor45 and surfaced immediately; none occurred, so no `validation.json` exists for a real candidate.

## Artifacts (all under `scratch/final2-round45/`)
- `run_cfg.py` worker; `manager45.py` initial 8-job launcher; `monitor45.py` attached/resilient manager; `attach.json` wave1 PID map; `queue.json` (38 entries, only first 16 reached).
- `runs/<tag>/run.log`, `runs/<tag>/result.json` for the 16 completed jobs; `manager.log` (wave1 launch/manager crash), `monitor.log` (wave1 finishes + wave2 launches/finishes), `monitor_status.json`.
- `summary.json`, `REPORT.md`, `validate_solution.py`, `summarize_round45.py`.
- Provenance SHA-256:
  - `run_cfg.py`: `1331844fe77e0120b4aa72bb7918107fa91bd89df3e72079398bb1420c562824`
  - `validate_solution.py`: `7cbf44e465f73e77d3fdc22c2d974d2eedec7f7925b2640da994a6ccebffdf7c`
  - `manager45.py`: `054fe0c373a8a10d644438d90c1a971a1b3882fea7d254957660c74966c82238`
  - `monitor45.py`: `0380708ad53de8d36032140714760361be7c945e74d693bf8c4c77c5f01cf965`
  - `summarize_round45.py`: `24295d0e7f62fa687012ac858942aa8e9a4353514050a04720e39e03b501e238`
  - `queue.json`: `eda0fb2d36970d0362cbb86efd88235855cfb829cbe8106bffb1db083eab3941`
  - `attach.json`: `945bdbe58c552ecb0d8907e2cee4843f7ae89fef084488fc78ff9689176f66dd`
  - input `research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json`: `3e2499aeac16202bb78860585f8efbe5c296378bba128b58349bf0bf6ce56d67`
  - input `research/experiments/w37-pair-hard-round44-20261227/root_pair_orbits.tsv`: `c2b4bf5e50aeb4824561b09256e0c0cc2848b80447a60a8035b600ffcd3ba486`
  - input `research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv`: `a684d41d64c320286308579b42e03ce063b513faf93bfcbdf488a89905742574`

Honest limits: this is a bounded multi-seed CP-SAT portfolio within ~50 min wall time, not a proof of feasibility or a refutation of the two orbit targets. Different seeds are deterministic single-worker runs; UNKNOWN results only record the search effort at the configured time limit. Only canonical lin1/presolve1/sym2 configs ran; sym0/sym1 variants were queued but not launched before the timebox expired.
