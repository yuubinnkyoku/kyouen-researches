# Round52 — full1140 integrated model validation and 68-run negative CP-SAT campaign on idx3 remaining fixed-MM cases

## Bottom line

- **Full1140 model built and validated**: enh2 + r47new + r48deep6 + all 1140 line-local
  identities (including the 36 new MM-coupled `MM_MMp_4` equalities).
  `verify_full1140.py` finished `OVERALL=PASS` in 59.2 s:
  - all **37,296** known census masks × 1,140 identities = **42,517,440 evaluations, 0 failures**
    (and independent point-load sums also 42,517,440 / 0 failures);
  - proto audit: all 1,140 identities literally present, 948/948 distinct keys,
    36/36 MM-direct and 36/36 tracked linecuts; **1,758 constraints / 525 variables** per
    fixed-MM target;
  - 5 known fixed models OPTIMAL (0 branches/conflicts); known-infeasible control
    INFEASIBLE; previously closed fixed-MM controls still INFEASIBLE.
- **68 actual CP-SAT runs on the remaining idx3 cases MM∈{6,8,10,12,14}: 68 UNKNOWN,
  0 INFEASIBLE, 0 FEASIBLE/OPTIMAL.** Seeds covered per case: MM6 1–11,20,30;
  MM8 1–11,21,25,31,35; MM10 1–11,22,26,32,36; MM12 1–10,23,33; MM14 1–11,24,34.
  Total branches 29,352,133; conflicts 2,564,514. No model file was produced.
- **Direct alternate SAT and CaDiCaL on idx3** (the only remaining excluded orbit):
  4 alternate solvers (Glucose42, MapleCM, MapleSAT, MergeSat3) + 3 CaDiCaL195 proof
  seeds 5,6,7 all **TIMEOUT_SOLVE at tlim 3,100 s** (wall 3102.05–3102.34 s), no
  proof/result/SAT model. Details in sibling experiment
  `w37-idx3-alt-cdcl-round52-20261227`.
- **Overall totals unchanged**: CP-SAT-reported excluded **103/104** orbits,
  weight **3,936/3,948 = 99.696 %**; fixed-MM **18/23 INFEASIBLE, 5/23 UNKNOWN**
  (all remaining are idx3 MM6,8,10,12,14); external DRAT **84/104**, weight
  **3,302/3,948 = 83.637 %**; idx57 fixed-P exact8 remains the sole machine-certified
  total (K3606). T ≥ 37,296; exact total/open and outside witness still none.

## Provenance / Round51 interruption

- The full1140 model and validation script were built in the Round51 attempt
  (18:33–18:36 JST). All four technical subagents and the AI scout returned
  platform **QUOTA** failures/interruptions at ~18:35–18:36; the nine CP-SAT workers
  launched at 18:34:22 died before producing any result. That launch is recorded as
  **interrupted (not a timeout, not UNKNOWN)** in `round51_interrupted_manager.log`
  and is excluded from all counts.
- At 20:33:38 JST Round52 restarted root-direct on the same validated model.
  Manager (`manager_r52.py`) ran 9 concurrent single-worker CP-SAT jobs:
  5 base runs at tlim 1050 s plus 4 extra seed-2 base runs, then retries at tlim 700 s
  until the 21:52 hard end. Root also ran 14 extra direct seed jobs (7 at tlim 600 s,
  seeds 20–26; 7 at tlim 250 s, seeds 30–36) on spare cores.
- Round51's first 18 completed manager results were written by
  `run_case_full.py` before it was patched to include a `status` field. All 18 have
  `solve_dt == tlim` and **no** `FEASIBLE_OR_OPTIMAL_*` file, so they are UNKNOWN;
  `summary_normalized.json` records them as `UNKNOWN_INFERRED` and marks
  `status_was_missing=true`. Later 50 results record `status: "UNKNOWN"` directly.
  The manager's raw `manager_summary.json` shows 54 manager results / closed=[].
- No result was INFEASIBLE; there was no model/witness; no run crashed (manager log
  has no ERROR/exception). `logs/` contains the 82 stdout logs (including extra jobs);
  `results/` contains all 68 JSONs.

## Per-MM coverage on the full1140 model

| idx3 MM | runs | seeds | branches min–max | conflicts min–max | solve dt range |
|---:|---:|---|---:|---:|---:|
| 6 | 13 | 1–11,20,30 | 143,715–726,461 | 15,843–55,172 | 250.0–1050.0 s |
| 8 | 15 | 1–11,21,25,31,35 | 141,049–644,014 | 14,645–54,220 | 250.1–1050.0 s |
| 10 | 15 | 1–11,22,26,32,36 | 131,119–691,490 | 14,777–55,283 | 250.0–1050.0 s |
| 12 | 12 | 1–10,23,33 | 138,236–772,617 | 14,265–56,094 | 250.0–1050.0 s |
| 14 | 13 | 1–11,24,34 | 142,843–710,684 | 15,092–52,691 | 250.0–1050.0 s |
| **total** | **68** | | | | tlim 1050 (9), 700 (45), 600 (7), 250 (7) |

All statuses UNKNOWN; 0 INFEASIBLE, 0 FEASIBLE/OPTIMAL, 0 excluded runs.

## Soundness validation detail (verify_full1140.json)

- Geometry re-derived all 1,140 identities from `base_model` incidence and matched
  `line_local_identities.json` (SHA256 F93A10D5…4C60B) field-by-field: 1,140 identities,
  948 distinct (w,rhs), 16 families, 36 MM-direct.
- Families: E0_D6p_2 36, E0_OTp_4 36 (tracked linecuts), E0_pair_2 36, Eo_MMp_4 72,
  Eo_OTp_2 72, Eo_pair_2 72, MM_MMp_4 36, MM_pair_4 36, PAIR_D1_2 12,
  PAIR_pair_6 12, S_D1_1 144, S_MMp_2 144, S_OTp_4 144, S_pair_1 144, Z_MMp_4 72,
  Z_OTp_4 72.
- Every census mask: 96 selected, full 400-point loads (incl. anchors) == 2,
  residual point equations exact; identity failures 0; independent point-load sum
  failures 0; tracked linecuts36 direct eval 1,342,656 / 0; MM_MMp_4 direct eval
  1,342,656 / 0.
- Fixed known full models under all1140 (no fixed MM): constraints 2129, OPTIMAL
  in 0.022–0.037 s, 0 branches/conflicts.
- Known-infeasible control P=[0,1,2,3,4]: constraints 1757, INFEASIBLE 0.470 s.
- Prior closed fixed-MM cases under all1140 (1758 constraints): idx3 MM0 INFEASIBLE
  3.29 s / 5,472 branches / 119 conflicts; idx15 MM1 INFEASIBLE 5.63 s / 8,515 / 203;
  idx3 MM18 INFEASIBLE 15.06 s / 16,359 / 753.
- Harness fixes made during validation (not model changes): assertion accepts base
  constraint count 617 when `fix_mm is None` (618 when fixed), and
  `solver.deterministic_time` is a float property in OR-Tools 9.15.6755 (not callable).
- Scope: this validates soundness of redundant consequences on the known census and
  controls; the resulting model statuses are CP-SAT-reported, conditional solver status,
  not a DRAT/Lean proof of idx3/idx15 exclusion.

## Files

`full1140_model.py`, `verify_full1140.py/.out/.json`, `run_case_full.py`,
`manager_r52.py`, `manager.log`, `manager_summary.json`, `summary_normalized.json`,
`results/` (68 JSON), `logs/` (82 stdout logs), `line_local_identities.json`,
`mm_linecut_identities.json`, `base_model.py`, `newcuts_model.py`, `refined_model.py`,
`refined_cuts.py`, `linecuts_model.py`, validation snapshots,
`round51_interrupted_manager.log`, `round51_control_idx3_MM0.json`.
