# a23-trade-round24 — a=23 nonpartial compact pattern elimination (task-109, round24)

Scratch-only task. All new files are under `scratch/a23-trade-round24/`; **no commits, no tracked edits**
(unrelated tracked `n11` CSV modifications were already present and untouched; initial/final `git status`
snapshots have no differences). Core scripts (`common.py`, `structure.py`, `pattern_model.py`,
`run_compact_suite.py`, `audit_compact.py`, `regress_tracked.py`, `aggregate_results.py`, `run_pooled.py`)
are byte-identical copies of tracked `research/experiments/w37-a22-trade-round23-20261227`.
New helpers: `finalize_round24.py` (generic final aggregation/reporting with separate resolution tags) and
`independent_checks_round24.py` (independent raw/summary/audit/provenance checks; does not import
`finalize_round24.py` or `aggregate_results.py`).

## Bottom line

* **a=23 nonpartial compact CP-SAT: all 1650/1650 cases resolved INFEASIBLE.**
  * **Primary tag `c120_w1_p16`**: 330 Gamma-degree patterns × 5 H8-orbit R-pair reps = 1650 cases,
    16 persistent worker processes (multiprocessing spawn pool), OR-Tools imported once and W(3,7)
    geometry loaded once per worker, fresh `CpModel`/`ctx`/`CpSolver` per case; workers=1, internal
    limit 120 s, seed `2026122620`, n2 upper **26** (tracked round9 `pattern_bounds.json["23"].max_n2=26`;
    n2 in 1..26, not fixed).
    Full primary pass finished in **1569.31 s** (26.16 min): **1649 INFEASIBLE + 1 UNKNOWN**, no
    FOUND/FEASIBLE/OPTIMAL/WORKER_ERROR/anomaly/timebox.
  * **Sole UNKNOWN**: `D1111` rep (2,3), primary solve 120.018 s at the 120 s internal limit
    (build 1.609 s, wall 121.632 s, conflicts 1452, branches 13060).
  * **Resolution tag `c600_w4_p4`**: same encoding, seed `2026122620`, n2_upper=26, workers=4, internal
    limit 600 s, parallel pool 1 process, only case `D1111:2,3` → **INFEASIBLE**, solve **90.505 s**,
    build 1.366 s, wall 91.877 s, conflicts 1513, branches 21461 (pool wall 97.74 s).
  * **Combined**: 1649 primary c120 INFEASIBLE + 1 resolution c600_w4_p4 INFEASIBLE =
    **1650/1650 resolved INFEASIBLE, 0 unresolved**. This is **not** a single-pass 1650/1650 c120 result.
* **Fresh a=23 audit PASS**: brute tuple enumeration = **330 patterns**; S distribution
  `{4:1,5:4,6:10,7:20,8:35,9:56,10:84,11:120}` (prior a22 Sdist plus S=11:120); max entry 8, max pair
  sum 9; 120 zero-`none` boundary patterns at S=11 accepted for both sides; 3300 count checks;
  1650/1650 pattern×rep geometry/universe checks pass; wall 10.33 s (`output/a23/audit_compact.json`).
* **Tracked a18/a19 regression PASS**: 75/75 and 175/175 stats/patterns/counts/universes/geometry exact.
* **Serialization/pool encoding smoke PASS** (2 s timeout, excluded from official suite): main probe and
  pooled pilot probe on `D1111` rep (2,3) both returned UNKNOWN at 2 s with identical encoding fields and
  model sizes: a=23, n2_upper=26, fixed_n2=null, 974 variables, 14127 constraints, nP=nN=294, shared=196,
  OTHER=21, MAX_DEG=8, EDGE_SUM=9, MAX_S=11. Encoding fields match primary `D1111_23` and resolution raw.
* **Independent raw/summary/provenance/combined checks PASS** (`output/independent_checks.json`,
  `ok=true`, errors=[], warnings=[], wall 1.47 s): 1650 expected primary raw files, no invalid/extra/missing,
  statuses `{INFEASIBLE:1649, UNKNOWN:1}`, summary rows/raw cross-check, 16 distinct primary worker PIDs,
  resolution protocol checks, combined 1649+1=1650 INFEASIBLE, 0 found, 8/8 core scripts identical to
  tracked round23. `finalize_round24.py` independently agrees, `audit_pass=true`, `regression_ok=true`,
  `encoding_equal=true`, unresolved=[].
* **Conditional consequence**: **a=23 nonpartial (n2=1..26) excluded computationally**, conditional on the
  tracked H8 normalization certificate, tracked round9 `a≤23 ⇒ k_p≤2` and a23 `n2≤26` bounds, the derived
  Gamma-degree/class-count necessary-condition reduction, its independent audit PASS, OR-Tools CP-SAT
  exactness, primary summary/raw cross-check, and the w4/600 INFEASIBLE resolution of the single UNKNOWN.
  → **Conditional nonpartial lower bound a≥24** (all nonpartial sizes below 24 are conditionally excluded
  across tracked rounds21–23 and this round24; tracked a=24 trade examples exist, not re-verified here).
  **General all-trades lower bound is NOT raised to a≥24 by this suite**: partial-spread a=21, a=22 and
  a=23 remain OPEN (tracked round9 `partial_a21`/`partialL_a21`, `partial_a22`/`partialL_a22`,
  `partial_a23`/`partialL_a23` all UNKNOWN at 90 s/180 s; not rerun here). a20 partial is likewise not
  addressed here. Tracked round23's general lower a≥20 is therefore unchanged by this nonpartial-only
  suite. Rigorous combinatorial lower bound a≥15 unchanged.

## Files

Scripts: `common.py`, `structure.py`, `pattern_model.py`, `run_compact_suite.py`, `audit_compact.py`,
`regress_tracked.py`, `aggregate_results.py`, `run_pooled.py` (byte-identical tracked round23 copies),
`finalize_round24.py`, `independent_checks_round24.py`.

Outputs under `output/`:
* `results_summary.json` (top-level task-109 consolidated result), `a23/results_summary.json` (a23 detail).
* `a23/audit_compact.json`, `a23_audit_stdout.log`, `a23_audit_stderr.log` (empty) — fresh a23 audit.
* `regression_tracked_a18_a19.json`, `regress_stdout.log`, `regress_stderr.log` (empty) — tracked regression.
* `a23/cpsat/c120_w1_p16/` — 1650 primary raw JSONs; `a23/cpsat/c120_w1_p16_summary.json` — primary
  summary (1649 INFEASIBLE + 1 UNKNOWN); `a23/pool_c120_w1_p16.log` — full primary pool log.
* `a23/cpsat/c600_w4_p4/D1111_23.json`, `a23/cpsat/c600_w4_p4_summary.json` — w4/600 resolution run;
  `a23/pool_c600_w4_p4.log`; `resolve1_stdout.log`, `resolve1_stderr.log` (empty).
* `a23/probes/smoke_a23_D1111_23.json` — serialization smoke; `smoke_main_stdout.log`,
  `smoke_main_stderr.log` (empty).
* `pilot/a23/cpsat/pilot_smoke/D1111_23.json`, `pilot/a23/cpsat/pilot_smoke_summary.json`,
  `pilot/a23/pool_pilot_smoke.log`, `pilot_smoke_stdout.log`, `pilot_smoke_stderr.log` — 1-case pooled
  encoding smoke, excluded from official suite.
* `independent_checks.json`, `independent_checks_stdout.log`, `independent_checks_stderr.log` (empty).
* `a23/per_case.tsv` (1650 rows: primary status/solve/build/wall/conflicts/branches/pid + resolved_by/
  status/solve/build/conflicts/branches/pid/tag + resolution_attempts), `a23/report_tables.txt`.
* `finalize_stdout.log`, `finalize_stderr.log` (empty), `pool_stdout.log`, `pool_stderr.log` (empty).
* `initial_git_status.txt`, `initial_git_diff_stat.txt`, `final_git_status.txt`, `final_git_diff_stat.txt`
  — pre/post snapshots of unrelated tracked tree state (identical).

## Reproduce

From repo root, PowerShell, `PYTHONDONTWRITEBYTECODE=1`:
```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python -B scratch/a23-trade-round24/audit_compact.py --a 23
python -B scratch/a23-trade-round24/regress_tracked.py
python -B scratch/a23-trade-round24/pattern_model.py --a 23 --pattern D1111 --rep 2,3 --workers 1 --seconds 2 --seed 2026122620 --n2-upper 26 --out scratch/a23-trade-round24/output/a23/probes/smoke_a23_D1111_23.json
python -B scratch/a23-trade-round24/run_pooled.py --a 23 --tag c120_w1_p16 --timeout 120 --workers 1 --parallel 16 --seed 2026122620 --n2-upper 26
python -B scratch/a23-trade-round24/run_pooled.py --a 23 --tag pilot_smoke --timeout 2 --workers 1 --parallel 1 --seed 2026122620 --n2-upper 26 --only-case D1111:2,3 --outdir scratch/a23-trade-round24/output/pilot/a23/cpsat/pilot_smoke
python -B scratch/a23-trade-round24/run_pooled.py --a 23 --tag c600_w4_p4 --timeout 600 --workers 4 --parallel 1 --seed 2026122620 --n2-upper 26 --only-case D1111:2,3
python -B scratch/a23-trade-round24/independent_checks_round24.py
python -B scratch/a23-trade-round24/finalize_round24.py
```
`finalize_round24.py` expects `output/independent_checks.json` (run the independent check first) and
auto-discovers resolution tag directories under `output/a23/cpsat/<tag>/` other than the primary/pilot tags.
See `REPORT.md` for protocol, evidence, limitations and exact conditional statements.
