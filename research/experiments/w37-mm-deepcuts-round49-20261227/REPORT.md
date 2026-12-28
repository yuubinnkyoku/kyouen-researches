# Round49 mm-deepcuts49: integrate r48deep6 refined cuts and long fixed-MM CP-SAT

Status: **INCOMPLETE / honest partial; 3 newly CP-SAT-INFEASIBLE fixed-MM cases in this round; 6 fixed-MM cases remain UNKNOWN; 0 FEASIBLE/OPTIMAL target model(s)**

All new files are under NEW scratch `scratch/mm-deepcuts-round49/` only (tiny, <1 MB). No commits, no tracked edits. Tracked inputs read only.

## 1. Integrated model (enh2 + r47new + r48deep6)

- `base_model.py`, `newcuts_model.py`, `refined_cuts.py`, `newcuts_validation.json`, `refined_cuts_validation.json` are verbatim scratch copies of tracked round48 sources (SHA256 equal; manifest in `summary.json`).
- `refined_model.py` builds on `newcuts_model.build` (enh2 + r47new) and adds the six r48deep6 equalities directly on the existing 372 booleans plus existing `E[pr]` auxiliaries (no new variables). Each cut uses the line sets recomputed by `refined_cuts.py` with all incidence-weight assertions executed at import; those recomputed sets equal the tracked `refined_cuts_validation.json` snapshot.
- Formula (A block): `4*E[pr] + 2*sum_{EoBact_pr} x + 2*sum_{SBhit_pr} x + 2*sum_{Z_pr} x = 40 + 2*|P cap (A\pr)|`; B block symmetric with `EoAact_pr`, `SAhit_pr`, `Z'_pr` and `40 + 2*|P cap (B\pr)|`. No new variables, natural domains unchanged; all six are exact sums of 24 demand-2 point equations.
- Integrated targets build to 618 constraints / 525 variables each (6 refined equalities on top of enh2+r47new), `ncut=6`.

## 2. Validation (actual integrated model)

- `verify_refined.py` / `verify_refined.out`: **OVERALL=PASS** in 72.8 s.
- **All 37296 tracked known census masks** checked vectorized: 96 selected, full 400-point loads ==2 including anchors, exact point equations, every enh2/r47new cut, and all 6 r48deep6 refined equalities. `identity_failures_total=0`, failures `{}`. Refined evaluations **223776 / 223776 zero failures**.
- Refined LHS range on census: 40..44, RHS `40+2|P cap others|` in {40,42,44}; summing the three A cuts gives `120+4kA`, three B cuts `120+4kB`, matching twice N1/N2 after owner terms (all checked zero failures).
- **5 known fixed full models** (all 372 booleans fixed): (0, 1) -> OPTIMAL (0.06s, 0 br/0 cf); (1, 2) -> OPTIMAL (0.01s, 0 br/0 cf); (0, 6) -> OPTIMAL (0.06s, 0 br/0 cf); (1, 2, 6) -> OPTIMAL (0.01s, 0 br/0 cf); (0, 1, 7, 8) -> OPTIMAL (0.02s, 0 br/0 cf).
- **Known-infeasible control P=[0,1,2,3,4]** (workers=2 seed=1): enh2 -> INFEASIBLE (0.275s, 588 br/0 cf); enh2+r47new -> INFEASIBLE (0.566s, 588 br/0 cf); enh2+r47new+r48deep6 -> INFEASIBLE (0.709s, 588 br/0 cf).
- **Previously closed fixed-MM controls remain INFEASIBLE** under enh2+r47new+r48deep6: idx3 MM0 -> INFEASIBLE (5.446s, 5427 br/153 cf); idx15 MM1 -> INFEASIBLE (6.079s, 6432 br/194 cf); idx3 MM18 -> INFEASIBLE (27.996s, 13196 br/747 cf).

## 3. Actual CP-SAT long runs

Portfolio: 9 previously UNKNOWN fixed-MM cases launched concurrently at 15:23:32 JST with single worker, seed1, tlim=1700 s, lin=1, presolve on, integrated model. `manager_refined.py` logs starts/dones/closures in `manager.log`, raw JSON in `results/`, per-run stdout in `logs/`, aggregate in `manager_summary.json`. UNKNOWN completions were retried with alternate seed2 while time remained before hard end 16:03:00 JST (tlim=600 s).

### 3a. Seed1 baselines (tlim 1700 s)

| case | P | tlim s | workers/seed | status | total dt s | solve wall s | branches | conflicts |
|---|---|---:|---|---|---:|---:|---:|---:|
| idx3 MM4 | [0, 2] | 1700 | 1/1 | **INFEASIBLE** | 1605.197 | 1605.1 | 1044050 | 49612 |
| idx3 MM6 | [0, 2] | 1700 | 1/1 | **UNKNOWN** | 1700.125 | 1700.0 | 713306 | 53611 |
| idx3 MM8 | [0, 2] | 1700 | 1/1 | **UNKNOWN** | 1700.156 | 1700.0 | 576006 | 56452 |
| idx3 MM10 | [0, 2] | 1700 | 1/1 | **UNKNOWN** | 1700.138 | 1700.0 | 528203 | 55985 |
| idx3 MM12 | [0, 2] | 1700 | 1/1 | **UNKNOWN** | 1700.136 | 1700.0 | 570838 | 54640 |
| idx3 MM14 | [0, 2] | 1700 | 1/1 | **UNKNOWN** | 1700.169 | 1700.0 | 748009 | 52098 |
| idx15 MM7 | [0, 2, 6] | 1700 | 1/1 | **UNKNOWN** | 1700.146 | 1700.0 | 900753 | 58758 |
| idx15 MM9 | [0, 2, 6] | 1700 | 1/1 | **INFEASIBLE** | 684.719 | 684.6 | 247251 | 25728 |
| idx15 MM13 | [0, 2, 6] | 1700 | 1/1 | **INFEASIBLE** | 1393.829 | 1393.7 | 782695 | 47954 |

### 3b. Alternate-seed / retry runs

| case | P | kind | seed | tlim s | status | total dt s | branches | conflicts | tag |
|---|---|---|---:|---:|---|---:|---:|---:|---|
| idx3 MM6 | [0, 2] | retry | 2 | 600 | **UNKNOWN** | 600.207 | 254244 | 22711 | r49_idx3_MM6_s2_retry_t600 |
| idx3 MM8 | [0, 2] | retry | 2 | 600 | **UNKNOWN** | 600.301 | 211371 | 22960 | r49_idx3_MM8_s2_retry_t600 |
| idx3 MM10 | [0, 2] | retry | 2 | 600 | **UNKNOWN** | 600.427 | 258988 | 20868 | r49_idx3_MM10_s2_retry_t600 |
| idx3 MM12 | [0, 2] | retry | 2 | 600 | **UNKNOWN** | 600.31 | 207123 | 22120 | r49_idx3_MM12_s2_retry_t600 |
| idx3 MM14 | [0, 2] | retry | 2 | 600 | **UNKNOWN** | 600.365 | 282581 | 23937 | r49_idx3_MM14_s2_retry_t600 |
| idx15 MM7 | [0, 2, 6] | retry | 2 | 600 | **UNKNOWN** | 600.492 | 239768 | 23882 | r49_idx15_MM7_s2_retry_t600 |

### 3c. Newly closed in round49 (CP-SAT INFEASIBLE under integrated model)

| case | run(s) giving INFEASIBLE | wall/dt s | branches | conflicts |
|---|---|---:|---:|---:|
| idx3 MM4 | r49_idx3_MM4_s1_base_t1700 | 1605.1 / 1605.197 | 1044050 | 49612 |
| idx15 MM9 | r49_idx15_MM9_s1_base_t1700 | 684.6 / 684.719 | 247251 | 25728 |
| idx15 MM13 | r49_idx15_MM13_s1_base_t1700 | 1393.7 / 1393.829 | 782695 | 47954 |

No FEASIBLE/OPTIMAL target model was found in any round49 run.

### 3e. Remaining UNKNOWN after round49

- idx3 MM6: r49_idx3_MM6_s1_base_t1700=UNKNOWN(1700.125s); r49_idx3_MM6_s2_retry_t600=UNKNOWN(600.207s)
- idx3 MM8: r49_idx3_MM8_s1_base_t1700=UNKNOWN(1700.156s); r49_idx3_MM8_s2_retry_t600=UNKNOWN(600.301s)
- idx3 MM10: r49_idx3_MM10_s1_base_t1700=UNKNOWN(1700.138s); r49_idx3_MM10_s2_retry_t600=UNKNOWN(600.427s)
- idx3 MM12: r49_idx3_MM12_s1_base_t1700=UNKNOWN(1700.136s); r49_idx3_MM12_s2_retry_t600=UNKNOWN(600.31s)
- idx3 MM14: r49_idx3_MM14_s1_base_t1700=UNKNOWN(1700.169s); r49_idx3_MM14_s2_retry_t600=UNKNOWN(600.365s)
- idx15 MM7: r49_idx15_MM7_s1_base_t1700=UNKNOWN(1700.146s); r49_idx15_MM7_s2_retry_t600=UNKNOWN(600.492s)

### 3f. Tally after round49 (conditional on model soundness)

| target | P | round47 INFEASIBLE | round49 newly INFEASIBLE | remaining UNKNOWN | total INFEASIBLE of parity-allowed MM |
|---|---|---|---|---|---|
| idx3 | [0, 2] | [0, 2, 16, 18, 20, 22] | [4] | [6, 8, 10, 12, 14] | 7/12 |
| idx15 | [0, 2, 6] | [1, 3, 5, 11, 15, 17, 19, 21] | [9, 13] | [7] | 10/11 |

Combined fixed-MM tally (14 closed before round49 + 3 newly closed this round): **17/23 CP-SAT-reported INFEASIBLE, 6/23 UNKNOWN, 0 FEASIBLE models**.

## 4. Files, evidence, limitations

- Scratch files: `base_model.py`, `newcuts_model.py`, `refined_cuts.py`, `refined_model.py`, `run_case.py`, `verify_refined.py`, `manager_refined.py`, `make_summary.py`, `newcuts_validation.json`, `refined_cuts_validation.json`, `verify_refined.out`, `verify_run.log`, `manager.log`, `manager_summary.json`, `results/*.json`, `logs/*.log`, `summary.json`, `REPORT.md`.
- Evidence is actual CP-SAT stdout reported by OR-Tools 9.15.6755 on the integrated model; raw per-run JSONs retain status/tlim/seed/workers/branches/conflicts/deterministic_time. `run_case.py` uses `solver.deterministic_time` (fixed round48 serialization bug). No run crashed or was excluded.
- INFEASIBLE here is CP-SAT-reported infeasibility of the fixed-P/fixed-MM model, not a DRAT/Lean certificate. UNKNOWN is only a bounded negative about these runs. No global UNSAT claim except as conditional statement above; no FEASIBLE model or outside witness was found.

Generated: 2026-12-28T16:02:51
