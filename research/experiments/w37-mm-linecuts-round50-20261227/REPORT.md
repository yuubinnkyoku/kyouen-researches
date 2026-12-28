# Round50 mm-linecuts50 (task-241): integrate 36 line-level equalities + long fixed-MM CP-SAT

Status: **PRIMARY OBJECTIVE ACHIEVED — idx15 MM7 CLOSED (two independent CP-SAT INFEASIBLE runs under the integrated model); idx15 is now 11/11 parity-allowed MM CP-SAT-INFEASIBLE (conditional on model soundness).** The 36 line-level equalities are integrated on top of the round49 actual CP-SAT model and validated with zero failures. Remaining idx3 cases MM6,8,10,12,14 are still UNKNOWN (5/12 parity-allowed idx3 MM values open). No FEASIBLE/OPTIMAL target model was found in any round50 run.

All new files are under NEW gitignored `scratch/mm-linecuts-round50/` (290 KB total). No commits, no tracked edits. Tracked round49 inputs read-only, copied verbatim into scratch.

## 1. Integrated model: enh2 + r47new + r48deep6 + linecuts36

- Verbatim scratch copies (SHA256 equal to tracked sources): `base_model.py` <- tracked `w37-mm-cases-round47-20261227/model.py` (E65C09AF2A03…); `newcuts_model.py` (345D1F177E45…), `refined_cuts.py` (FA833B7D41DB…), `refined_model.py` (DBB3BA0413D6…) <- tracked `w37-mm-deepcuts-round49-20261227`; `linecuts.py`/`linecuts.txt` <- tracked `w37-idx3-math-round49-20261227`; geometry snapshots `newcuts_validation.json`, `refined_cuts_validation.json`; 36-cut snapshot `linecuts_validation_snapshot.json` SHA256 F14CBDA626F3… equal to tracked `w37-idx3-math-round49-20261227/linecuts_validation.json`.
- `linecuts_model.py` builds `refined_model.build(P, fix_mm=mm, cuts='enh2+r47new+r48deep6')` and adds 36 equalities directly on the existing 372 booleans (no new variables; 525 vars total). Each cut is
  `sum_{l=0..371} w_l x_l = 8`, with 29 nonzero weights: own E[pr] line weight 4, 28 other lines weight 1, `w_l = |h2[l] ∩ pts|`, `|pts|=4`.
- Soundness re-derived at import from the model's own geometry, not trusted from prose: for every cut the recomputed weight vector equals the tracked snapshot; all 4 `pts` are demand-2 points; none lies on a fixed anchor line (anchor point set = 4 demand-0 + 24 demand-1 points); each point lies on exactly 8 candidate variable lines. Hence each cut is literally the sum of the 4 exact residual demand-2 point equations at its `pts`: sum of LHS = 4×2 = 8. No P/MM/completion/census assumption.
- Integrated model size: **654 constraints / 525 variables** (was 618/525 for enh2+r47new+r48deep6; 600/525 for enh2; 617/525 for refined); `ncut=6`, `ncut_line=36`. Verified for all six remaining targets plus controls.
- Files: `linecuts_model.py`, `run_case.py`, `verify_linecuts.py`, `manager_linecuts.py`, `summarize_round50.py`, `verify_linecuts.out`/`verify_console.log`, `manager.log`, `manager_summary.json`, `results/*.json`, `logs/*.log`, `summary.json`.

## 2. Validation: OVERALL=PASS (verify_linecuts.py, exit 0, 89.8 s incl. all checks)

Full evidence in `verify_linecuts.out`.

### 2a. Census vectorized check (`check_identities`)
- **All 37,296 tracked known census masks** checked with the same weights added to CP-SAT: 96 selected each; full 400-point loads ==2 including the 4 anchor lines; every exact point equation and all prior enh2/r47new/r48deep6 cuts hold; `id_failures_total=0`.
- **New linecuts: 37,296 masks × 36 cuts = 1,342,656 evaluations, 0 failures**; LHS distribution `{8: 37296}` for every cut. Independently, the sum of the four residual point equations at each cut's `pts` equals 8 on all masks (second 1,342,656 checks, 0 failures).
- Existing six r48deep6 refined cuts remain 223,776 / 223,776 zero failures.

### 2b. Proto audit (`check_proto`)
For each of the six remaining targets idx3 MM6,8,10,12,14 and idx15 MM7: built model has 654 constraints/525 vars; exactly **36/36** line equalities found in `model.Proto()` as linear equalities with RHS domain [8,8], the intended 29 variable indices and coefficients, each unique; `ncut=6`, `ncut_line=36`.

### 2c. Known fixed full models (`check_fixed_and_control`)
All 372 booleans fixed to a known census mask for each of five P tuples; integrated +linecuts36 model returned **OPTIMAL with 0 branches/0 conflicts**:
- P=(0,1): 0.03 s; P=(1,2): 0.02 s; P=(0,6): 0.01 s; P=(1,2,6): 0.09 s; P=(0,1,7,8): 0.01 s. (enh2 baselines likewise OPTIMAL.)

### 2d. Controls
- Known-infeasible control P=[0,1,2,3,4], workers=2 seed=1: enh2 INFEASIBLE 0.453 s/588 branches; enh2+r47new INFEASIBLE 0.440 s/588; enh2+r47new+r48deep6 INFEASIBLE 0.333 s/588; **integrated +linecuts36 INFEASIBLE 0.503 s/588 branches**.
- Prior closed fixed-MM cases under integrated model, workers=1 seed=1: idx3 MM0 **INFEASIBLE** 4.104 s, 4,517 branches/145 conflicts; idx15 MM1 **INFEASIBLE** 6.967 s, 7,460/174; idx3 MM18 **INFEASIBLE** 50.474 s, 17,664/928. All remain closed.

## 3. Actual CP-SAT runs (OR-Tools 9.15.6755, actual integrated model, single worker)

Portfolio launched 17:11:39–17:11:41 JST by `manager_linecuts.py`: five idx3 remaining cases seed1 base tlim=2200 s; idx15 MM7 seeds1,2,3 base tlim=2200 s; ninth slot immediately started short-seed idx15 MM7 retry seed4 tlim=650 s. As each idx15 short retry returned UNKNOWN the next seed launched; after base slots freed at ~17:49 the spare slots ran idx15 MM7 seeds7–24 (tlim=650 capped by hard end 18:14:00). Manager ended 18:14:18 with results=32, active_left=0, closed=[(15,7)]. No crash, no excluded run; all raw JSON retained. After idx15 MM7 closed, free slots were redirected to short seed2 retries of unresolved idx3 cases (tlim capped to remaining time: MM6 356 s, MM8 302 s, MM10 250 s; no time remained to launch MM12/MM14 retries above MIN_RETRY).

Aggregate: **32 runs = 30 UNKNOWN + 2 INFEASIBLE + 0 FEASIBLE/OPTIMAL**.

### 3a. Seed1 base runs (tlim 2200 s, kind=base, single worker)

| case | P | tag | status | total dt s | solve dt s | branches | conflicts | deterministic_time |
|---|---|---|---:|---:|---:|---:|---:|---:|
| idx3 MM6 | [0,2] | r50_idx3_MM6_s1_base_t2200 | UNKNOWN | 2200.497 | 2200.12 | 716558 | 50893 | 535.334 |
| idx3 MM8 | [0,2] | r50_idx3_MM8_s1_base_t2200 | UNKNOWN | 2200.849 | 2200.04 | 570235 | 54018 | 533.655 |
| idx3 MM10 | [0,2] | r50_idx3_MM10_s1_base_t2200 | UNKNOWN | 2201.029 | 2199.84 | 524926 | 51385 | 557.681 |
| idx3 MM12 | [0,2] | r50_idx3_MM12_s1_base_t2200 | UNKNOWN | 2201.673 | 2200.03 | 559052 | 49652 | 519.235 |
| idx3 MM14 | [0,2] | r50_idx3_MM14_s1_base_t2200 | UNKNOWN | 2200.871 | 2200.23 | 764402 | 50208 | 536.318 |
| idx15 MM7 | [0,2,6] | r50_idx15_MM7_s1_base_t2200 | UNKNOWN | 2200.967 | 2200.02 | 845542 | 50291 | 517.067 |
| idx15 MM7 | [0,2,6] | r50_idx15_MM7_s2_base_t2200 | UNKNOWN | 2201.238 | 2200.04 | 637360 | 56426 | 535.537 |
| idx15 MM7 | [0,2,6] | r50_idx15_MM7_s3_base_t2200 | UNKNOWN | 2200.568 | 2199.88 | 765964 | 50833 | 490.409 |

### 3b. idx15 MM7 short retries (tlim 650 s, kind=retry, single worker) — closures highlighted

| seed | tag | status | total dt s | solve dt s | branches | conflicts | deterministic_time |
|---:|---|---|---:|---:|---:|---:|---:|
| 4 | r50_idx15_MM7_s4_retry_t650 | UNKNOWN | 650.909 | 650.02 | 104364 | 11213 | 97.617 |
| 5 | r50_idx15_MM7_s5_retry_t650 | UNKNOWN | 649.960 | 649.67 | 184360 | 21525 | 197.805 |
| 6 | r50_idx15_MM7_s6_retry_t650 | UNKNOWN | 650.293 | 649.99 | 211936 | 20526 | 186.851 |
| 7 | r50_idx15_MM7_s7_retry_t650 | UNKNOWN | 650.313 | 650.00 | 177930 | 22120 | 205.220 |
| 8 | r50_idx15_MM7_s8_retry_t650 | UNKNOWN | 650.186 | 650.04 | 269848 | 18828 | 182.398 |
| 9 | r50_idx15_MM7_s9_retry_t650 | UNKNOWN | 650.330 | 650.11 | 219018 | 20646 | 197.306 |
| 10 | r50_idx15_MM7_s10_retry_t650 | UNKNOWN | 650.160 | 650.03 | 223806 | 18692 | 183.244 |
| 11 | r50_idx15_MM7_s11_retry_t650 | UNKNOWN | 650.219 | 650.07 | 180356 | 20318 | 189.274 |
| 12 | r50_idx15_MM7_s12_retry_t650 | UNKNOWN | 650.780 | 650.23 | 196849 | 21099 | 199.400 |
| 13 | r50_idx15_MM7_s13_retry_t650 | UNKNOWN | 650.338 | 650.02 | 230409 | 19689 | 189.329 |
| 14 | r50_idx15_MM7_s14_retry_t650 | UNKNOWN | 650.612 | 650.02 | 183110 | 19811 | 188.487 |
| 15 | r50_idx15_MM7_s15_retry_t650 | UNKNOWN | 650.829 | 650.02 | 184857 | 21303 | 177.963 |
| 16 | r50_idx15_MM7_s16_retry_t650 | UNKNOWN | 650.183 | 649.79 | 211439 | 18431 | 171.296 |
| 17 | r50_idx15_MM7_s17_retry_t650 | UNKNOWN | 650.141 | 650.02 | 224263 | 17587 | 172.103 |
| **18** | **r50_idx15_MM7_s18_retry_t650** | **INFEASIBLE** | **437.756** | **437.613** | **170169** | **14469** | **135.236** |
| **19** | **r50_idx15_MM7_s19_retry_t650** | **INFEASIBLE** | **485.906** | **485.687** | **156312** | **15938** | **155.338** |
| 20 | r50_idx15_MM7_s20_retry_t650 | UNKNOWN | 650.218 | 650.10 | 210860 | 19021 | 183.766 |
| 21 | r50_idx15_MM7_s21_retry_t650 | UNKNOWN | 650.259 | 650.13 | 240690 | 17980 | 173.791 |
| 22 | r50_idx15_MM7_s22_retry_t650 | UNKNOWN | 650.159 | 650.02 | 184227 | 22420 | 190.741 |
| 23 | r50_idx15_MM7_s23_retry_t650 | UNKNOWN | 650.127 | 650.02 | 254196 | 21004 | 188.183 |
| 24 | r50_idx15_MM7_s24_retry_t650 | UNKNOWN | 650.360 | 650.02 | 228181 | 22408 | 202.914 |

Closure details (raw JSON `results/r50_idx15_MM7_s18_retry_t650.json`, `...s19...`; stdout logs `logs/r50_idx15_MM7_s18_retry_t650.log`, `...s19...`):
- **seed18**: CP-SAT **INFEASIBLE** under enh2+r47new+r48deep6+linecuts36 (P=[0,2,6], fix_mm=7, single worker, tlim650). dt=437.756 s total, solve_dt=437.613 s, solver wall_time=437.609 s (manager wall 461.2 s incl. launch/build), branches=170,169, conflicts=14,469, deterministic_time=135.235900262202. Finished 18:07:49 JST. Manager log: `*** CLOSED_INFEASIBLE r50_idx15_MM7_s18_retry_t650`.
- **seed19**: same integrated model/params, CP-SAT **INFEASIBLE**. dt=485.906 s total, solve_dt=485.687 s, solver wall_time=485.674 s (manager wall 510.9 s), branches=156,312, conflicts=15,938, deterministic_time=155.3382847554537. Finished 18:08:43 JST. Manager log: `*** CLOSED_INFEASIBLE r50_idx15_MM7_s19_retry_t650`.
- These are two independent seeds/processes both reporting INFEASIBLE; no FEASIBLE model was ever returned.

### 3c. idx3 short seed2 retries after idx15 closure (remaining-time caps)

| case | tag | status | tlim s | total dt s | branches | conflicts | deterministic_time |
|---|---|---|---:|---:|---:|---:|---:|
| idx3 MM6 | r50_idx3_MM6_s2_retry_t356 | UNKNOWN | 356 | 356.50 | 102119 | 12172 | 121.484 |
| idx3 MM8 | r50_idx3_MM8_s2_retry_t302 | UNKNOWN | 302 | 302.41 | 101481 | 11296 | 107.935 |
| idx3 MM10 | r50_idx3_MM10_s2_retry_t250 | UNKNOWN | 250 | 250.31 | 87624 | 9151 | 81.790 |

Finished 18:14:12–18:14:18 JST. No retries for idx3 MM12/MM14 (time cap below MIN_RETRY).

## 4. Tally after round50 (conditional on model soundness)

| target | P | parity-allowed MM | closed before r50 | newly closed r50 | all closed | remaining UNKNOWN |
|---|---|---|---|---|---|---|
| idx3 | [0,2] | 12 evens 0..22 | 0,2,4,16,18,20,22 (7) | none | 0,2,4,16,18,20,22 | **6,8,10,12,14 (5)** |
| idx15 | [0,2,6] | 11 odds 1..21 | 1,3,5,9,11,13,15,17,19,21 (10) | **7** | **1,3,5,7,9,11,13,15,17,19,21 (11/11)** | **none** |

Combined fixed-MM tally: **18/23 CP-SAT-reported INFEASIBLE (17 before + idx15 MM7), 5/23 UNKNOWN (all idx3), 0 FEASIBLE models.** With idx15 MM7 closed, **idx15 is complete: all 11 parity-allowed fixed-MM values are CP-SAT-INFEASIBLE under the integrated model** (conditional on soundness of enh2/r47new/r48deep6/linecuts36 and the prior parity reduction). The remaining open fixed-MM cases are exactly idx3 MM6,8,10,12,14.

## 5. Honest limits / notes

- INFEASIBLE is actual CP-SAT-reported infeasibility on the fixed-P/fixed-MM model with the integrated constraints, not a DRAT/Lean/external certificate. It is conditional evidence for idx15 global status; no unconditional UNSAT claim beyond the model mapping.
- UNKNOWN is only a bounded negative for these runs (idx3 seed1 tlim2200 + short seed2 250–356 s); it is not evidence of feasibility and not a proof of anything. No FEASIBLE/OPTIMAL target was found.
- Linecuts are exact redundant consequences of the residual point equations (validated 1,342,656/1,342,656 plus proto audit); they are not new assumptions. 2,200 s runs were under single worker seed1, lin=1, presolve on; short retries 650 s single worker seeds4–24 for idx15 MM7.
- No tracked files were modified or committed; existing unrelated dirty n11 files in working tree pre-existed this task. Scratch total 89 files / 302,718 bytes (including results/logs/REPORT); well below 1 GB.
- Handoff note (not used here): teammate idx15-mm7-math50 reported additional 1,140 line-local identities incl. 36 MM_MMp_4 equalities in `scratch/idx15-mm7-math-round50/`; those were not validated/integrated by this task. They are a possible follow-up for remaining idx3 MM6,8,10,12,14.

Generated: 2026-12-28T18:17 JST.
